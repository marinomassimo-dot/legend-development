#!/usr/bin/env python3
"""Fail-closed public-release gate for the public LEGEND repository.

The gate is deliberately standard-library only. It checks:
privacy and case linkage, common secrets, provenance coverage, local links,
README/repository consistency, and execution from a clean Git archive. It also lists, as REVIEW only,
the dose and concentration figures in what the Pages publication prints.

Exit codes:
  0 = PASS
  2 = BLOCK_PUBLICATION
  3 = gate/internal error
"""

from __future__ import annotations

import argparse
import bisect
import fnmatch
import functools
import hashlib
import html
import inspect
import importlib.util
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, NamedTuple


TEXT_SUFFIXES = {
    # `.jsonl` sits beside `.json` deliberately: it was absent while `.json` was present,
    # so every line-oriented ledger in the tree — read receipts, approval queue, corpus
    # seed — was outside the gate's reach and could not have raised a finding of any kind.
    ".md", ".txt", ".json", ".jsonl", ".csv", ".tsv", ".yaml", ".yml", ".toml",
    ".py", ".sh", ".rst",
}
# Text-like suffixes the PRIVACY scan also opens (IT9, closing the blind spot measured in IT8:
# 24 tracked files and 184 history-only files were never read). They are NOT added to
# TEXT_SUFFIXES: the link, wikilink and corpus checks keep their old perimeter, and only
# `scan_privacy_and_secrets` reads these. Compressed files (.gz) stay outside on purpose:
# reading them needs decompression limits and carve-outs for substance codes and for a
# public registry's investigator names that are not a small, safe change (see the IT9 P7 record).
PRIVACY_EXTRA_SUFFIXES = {".html", ".js", ".css", ".patch", ".diff", ".cff", ".example"}
# Pages and bundles of these kinds embed data as one line of megabytes; a block-scoped rule over
# such a line degenerates to file scope. They are therefore evaluated in overlapping windows.
EXTRA_WINDOW = 1400
# `backup/` is the BATCH_COMMIT Phase-3 snapshot root: gitignored, never part of a release
# copy, and a byte-identical duplicate of the canonical files. Scanning it made the mandatory
# pre-commit backup itself raise BROKEN_MARKDOWN_LINK on the copies' relative links.
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "backup"}
PLACEHOLDER_TOKENS = {
    "your-email@example.com", "example@example.com", "changeme",
    "replace_me", "placeholder",
    # The project's own git identity: quoted verbatim by review records that cite commit
    # metadata, and publishable by construction (it is the author of every commit).
    "legend-project@users.noreply.github.com",
}
MARKDOWN_LINK_EXAMPLES = {"url", "path", "relative/path.md"}
WIKILINK_EXAMPLES = {
    "file", "file_current", "future_concept_current",
    "nuovo_concetto_da_creare", "DEEP_DIVE",
    # POSIX bracket expressions quoted inside code spans ("[[:space:]]") are not wikilinks.
    ":space:", ":alpha:", ":alnum:", ":digit:", ":upper:", ":lower:", ":punct:",
}
GATE_INTERNAL_FILES = {
    "scripts/public_release_gate.py",
    "scripts/test_public_release_gate.py",
}


@dataclass(order=True)
class Finding:
    severity: str
    code: str
    path: str
    line: int
    message: str


def unpublishable_paths(root: Path) -> frozenset[str]:
    """Paths that are simultaneously untracked *and* gitignored.

    Such a file cannot reach a published clone: it is not in the index, and
    `.gitignore` prevents it from being added by accident. Scanning it produces
    findings about material that is, by construction, private — which is how the
    working-tree scan ended up reporting BLOCKs for the funding dossiers under
    `grants/` and for local scratch directories.

    The condition is deliberately a conjunction, not a directory allowlist. A
    file that is gitignored but has been force-added (`git add -f`) *is* tracked,
    is therefore publishable, and must still be scanned — an allowlist keyed on
    directory names would silently exempt exactly the case that matters. Outside
    a git checkout (an exported release copy) nothing is exempt.
    """
    try:
        completed = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z",
             "--others", "--ignored", "--exclude-standard"],
            check=True, capture_output=True, text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return frozenset()
    return frozenset(entry for entry in completed.stdout.split("\0") if entry)


def is_exempt(relative: str, exempt: frozenset[str]) -> bool:
    """Exact match, or *under* a directory entry that git collapsed.

    🔴 `git ls-files --others --ignored` does not descend into a nested checkout: it
    returns the directory as one entry with a trailing slash. Matching those entries by
    exact string therefore exempts the directory and nothing inside it, so every file of a
    nested checkout is scanned as if it were publishable material of this repository.

    Measured when per-session worktrees were introduced under `.claude/worktrees/`: the
    gate scanned 340 files of a nested checkout and reported 37 BLOCKs, of which every one
    was false — 22 from `test_public_release_gate.py`, whose negative fixtures are
    privacy-violating strings *on purpose*, and 12 from the gate scanning its own source.
    A publication gate that cries wolf 37 times is worse than no gate: the day a real
    marker appears it will be item 38 of a list nobody reads.
    """
    if relative in exempt:
        return True
    # Git supplies an indexed set. Every directory entry that could match must
    # end at a literal slash in this path. Preserve repeated and leading slashes.
    slash = relative.find("/")
    while slash != -1:
        if relative[:slash + 1] in exempt:
            return True
        slash = relative.find("/", slash + 1)
    return False


def tracked_paths(root: Path) -> frozenset[str] | None:
    """Every path this repository tracks, relative to `root` — or `None` if git cannot say.

    🔴 The first draft returned an empty frozenset on every failure, which reads as "this
    repository tracks nothing" and is indistinguishable from it. Every predicate below then
    concludes that no directory holds tracked content, which is the *pruning* answer — so a
    tool that could not run git pruned more, silently, in the direction that loses files.

    🔴 The second draft returned `None` on every failure, and that was the same mistake with
    the sign flipped. Two failures were being merged again, and this time the merge broke two
    controls that were already green:

        test_the_ignore_audit_does_not_walk_into_another_checkout   FAIL
        test_markdown_of_a_nested_checkout_is_not_collected         FAIL

    Both fixtures mount a real nested checkout inside a temp directory that is deliberately
    NOT a repository. There, "the outer index claims nothing inside this subdirectory" is not
    an unanswered question — it is simply true, because there is no outer index at all, and a
    subtree with its own `.git` is unambiguously a different repository's disk. Pruning is
    correct, and refusing to prune made the walker collect another repository's files.

    So the two cases are separated rather than compressed onto one sentinel:

        not inside a work tree      frozenset()   nothing outer is claimed, so nested
                                                  checkouts prune — an archive extraction,
                                                  a plain directory, a test fixture
        inside one, index unread    None          the question was asked and not answered;
                                                  callers must not prune on it

    Absence of an index is not the same as absence of an answer, and only the second one is
    a reason to distrust the result.
    """
    inside = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--is-inside-work-tree"],
        check=False, capture_output=True, text=True,
    )
    if inside.returncode != 0 or inside.stdout.strip() != "true":
        return frozenset()
    try:
        completed = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z"],
            check=True, capture_output=True, text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return frozenset(entry for entry in completed.stdout.split("\0") if entry)


def tracked_documents(root: Path, suffix: str = ".md") -> list[Path]:
    """The DOCUMENTATION population: what a reader of a clone actually holds.

    🔴 This is deliberately NOT `walk_publishable`, and the difference is the whole point.

    The two questions are not the same question:

      PUBLISHABLE   — "what could leak from here?"  Asked of the DISK, and answered
                      over-inclusively on purpose: an untracked file one commit away from
                      shipping must be scanned, because the cost of a miss is a published
                      privacy breach.
      DOCUMENTATION — "what does a reader hold?"  Asked of the INDEX. A promise is made to
                      whoever receives the repository, and what they receive is what git
                      tracks.

    On a clean checkout the two sets are identical — measured at `788c357d`, 281 markdown
    files each, set-equal — which is exactly why one helper looked adequate for both. They
    separate only under local filesystem state, and that is the state the guards must be
    immune to:

        untracked, not ignored `NOTES.md`   publishable 282 · tracked 281
                                            -> the documentation guard turns RED for a file
                                               in no commit and no clone
        tracked document deleted on disk    publishable 280 · tracked 281
                                            -> a tracked governance document leaves the
                                               population because somebody ran `rm`

    Both are answered by asking the index instead of the disk. Nothing a local working tree
    does — a stray marker, a deletion, a scratch file, a rename — can move this population.

    Nested checkouts need no pruning here: their files are not in this repository's index.
    A submodule appears as its own gitlink path and carries no `.md` suffix, so it drops out
    of the filter rather than contributing its contents.

    🔴 An empty answer is refused, not returned. `tracked_paths` says `frozenset()` for "not
    a repository", which is the right answer for a pruning predicate and a catastrophic one
    here: a documentation guard handed an empty population checks nothing and exits 0. That
    is the vacuous pass `test_release_surface` already names in
    `test_an_empty_index_is_a_refusal_not_a_pass`, arriving through a different door.
    """
    tracked = tracked_paths(root)
    if not tracked:
        raise RuntimeError(
            f"tracked_documents({root}): the index is empty or unreadable. The documentation "
            "population is defined by the index, an empty population is a guard that checks "
            "nothing, and there is no disk-based substitute that is not the defect this "
            "function exists to avoid."
        )
    return sorted(
        root / entry for entry in tracked
        if entry.endswith(suffix) and (root / entry).is_file()
    )


# 🔴 2026-12-20. Every directory directly under `.claude/worktrees/` is another checkout by this repository's own convention
# (the path is gitignored and `EnterWorktree` creates them there). One of them, `sci_ap_20261125`, had no `.git` marker (a copy
# left after a worktree was dropped), so the marker test above called it part of this checkout: the whole suite saw a second
# copy of every registry ("resolves to 2 files", 91 source files) in the live root and in no clean clone. That is why the
# landing gate was red only when it ran from the root checkout. The convention is a second route to the same answer, and it
# keeps the guard: a directory under that path that this repository tracks files inside is never pruned.
WORKTREES_DIR = Path(".claude") / "worktrees"


def is_nested_checkout(path: Path, root: Path, tracked: frozenset[str] | None) -> bool:
    """A directory that is a checkout of a DIFFERENT repository than `root`.

    🔴 The predecessor was `(path / ".git").exists()` and nothing else, which is a filesystem
    NAME, not repository metadata. Any untracked one-line file called `.git` — a stray editor
    artefact, a half-finished `git init`, a copied directory, anything — made this return True
    and pruned the whole subtree.

    Measured on a clean checkout of `main`, dropping a bare `.git` file into `governance/`:

        281 publishable markdown  ->  246
        35 TRACKED documents removed, including GOVERNANCE_v3.1.1.md and every annex

    and, with a broken markdown link planted in one of them first:

        without the marker   VERDICT: BLOCK_PUBLICATION   BLOCKS: 1
        with the marker      VERDICT: PASS                BLOCKS: 0

    **A one-line untracked file turned a publication BLOCK into a PASS.** The gate did not
    fail to detect the violation; it removed the file holding it from its own population, and
    then reported that it had found nothing.

    The repair asks the OUTER repository instead of the filesystem: a directory is a nested
    checkout only if it looks like one **and this repository tracks nothing inside it.** A real
    nested worktree holds zero tracked paths of ours, so it still prunes — whether or not an
    ignore rule reaches it; a tracked tree with a stray marker holds tracked paths, so it does
    not. Content of the index decides, not a name on the disk.

    🔴 `root` and `tracked` are REQUIRED. The first repair made them optional and fell back to
    the old name-only answer, so `walk_publishable` was fixed and the two other call sites —
    `test_link_targets.markdown_files` and `test_release_surface.walk_this_checkout` — kept
    the defect, because "existing callers keep working" meant "existing callers keep the
    bypass". Measured on that repair, at the level of the test that owns each guard:

        test_release_surface  ReleaseSurfaceTests.test_no_public_file_is_silently_gitignored
            without marker  FAILED (failures=1)      with marker  OK
        test_link_targets     LinkTargetTests.test_markdown_fragments_resolve_to_headings
            without marker  FAILED (failures=1)      with marker  OK

    A caller that cannot name the repository it means has not decided what it is asking, and a
    `TypeError` says so where a wrong boolean would not.

    `tracked is None` means git could not be asked. That is not a licence to prune: pruning on
    an unanswered question is how the original defect lost 35 documents. Uncertainty resolves
    towards scanning more, which is noisy and visible, and never towards scanning less.
    """
    marker = (path / ".git").exists()
    if not marker and path.parent != root / WORKTREES_DIR:
        return False
    if tracked is None:
        return False
    prefix = path.relative_to(root).as_posix() + "/"
    return not any(entry.startswith(prefix) for entry in tracked)


def walk_publishable(root: Path) -> Iterable[Path]:
    """Every file and directory that could reach a published clone of *this* repository.

    Pruning happens at the directory level rather than per path, so a nested checkout costs
    nothing to skip and cannot leak through a walker that forgot to filter. All three
    walkers in this module route through here: the defect above existed because they did
    not.
    """
    exempt = unpublishable_paths(root)
    tracked = tracked_paths(root)
    for dirpath, dirnames, filenames in os.walk(root):
        here = Path(dirpath)
        dirnames[:] = sorted(
            name for name in dirnames
            if name not in SKIP_DIRS
            and not is_nested_checkout(here / name, root, tracked)
            and not is_exempt((here / name).relative_to(root).as_posix() + "/", exempt)
        )
        if here != root:
            yield here
        for name in sorted(filenames):
            path = here / name
            relative = path.relative_to(root)
            if any(part in SKIP_DIRS for part in relative.parts):
                continue
            if is_exempt(relative.as_posix(), exempt):
                continue
            yield path


# 🔴 PER-FILE PRE-CHECK (ADV-041, 2026-11-18). When set (by `--paths` or `--changed-since`), the two
# content scans that read one file at a time (privacy and case linkage, local links) read ONLY these
# repository-relative paths. It is a way to learn in seconds, before the serialized queue, what the
# gate would say about the files of one commit. It is NOT the gate: the tree-level scans, the
# provenance and README checks and the clean clone are not run, and a clean pre-check says nothing
# about a file that was not named. `None` is the full gate and the default.
ONLY_PATHS: frozenset[str] | None = None

# Opt-in per-file cache of the privacy scan (ADV-057). `None` is today's behaviour and the default: the privacy scan walks every file.
# Set only by `scan_privacy_cached`, for the duration of one call, to the files whose result the cache could not give.
PRIVACY_FILES: Iterable[Path] | None = None
PRIVACY_TEXT: dict[Path, str] = {}      # opt-in cache only: the text of the ONE file being scanned, decoded from the very bytes that were hashed


def in_scope(root: Path, path: Path) -> bool:
    if ONLY_PATHS is None:
        return True
    try:
        return path.relative_to(root).as_posix() in ONLY_PATHS
    except ValueError:
        return False


def iter_files(root: Path) -> Iterable[Path]:
    for path in walk_publishable(root):
        if path.is_file():
            yield path


def scoped_files(root: Path) -> Iterable[Path]:
    """The named files of a pre-check, with the same exemptions the full walk applies; no tree walk."""
    exempt = unpublishable_paths(root)
    for rel in sorted(ONLY_PATHS or ()):
        path = root / rel
        if (not path.is_file() or any(part in SKIP_DIRS for part in Path(rel).parts)
                or is_exempt(rel, exempt)):
            continue
        yield path


def iter_text_files(root: Path) -> Iterable[Path]:
    for path in (iter_files(root) if ONLY_PATHS is None else scoped_files(root)):
        if path.suffix.lower() in TEXT_SUFFIXES or path.name in {
            "LICENSE", ".gitignore",
        }:
            yield path


def iter_privacy_files(root: Path) -> Iterable[Path]:
    """Every file the privacy scan reads: the text suffixes plus PRIVACY_EXTRA_SUFFIXES."""
    if PRIVACY_FILES is not None:        # opt-in cache only: the cache wrapper hands over the files it could not answer
        yield from PRIVACY_FILES
        return
    for path in (iter_files(root) if ONLY_PATHS is None else scoped_files(root)):
        if (
            path.suffix.lower() in TEXT_SUFFIXES
            or path.suffix.lower() in PRIVACY_EXTRA_SUFFIXES
            or path.name in {"LICENSE", ".gitignore"}
        ):
            yield path


def read_text(path: Path) -> str:
    if PRIVACY_TEXT and path in PRIVACY_TEXT:     # cache pass only (empty, hence skipped, in every other run)
        return PRIVACY_TEXT[path]
    return path.read_text(encoding="utf-8", errors="replace")


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def add_matches(
    findings: list[Finding],
    root: Path,
    path: Path,
    text: str,
    code: str,
    pattern: re.Pattern[str],
    message: str,
) -> None:
    for match in pattern.finditer(text):
        findings.append(
            Finding(
                "BLOCK",
                code,
                str(path.relative_to(root)),
                line_number(text, match.start()),
                message,
            )
        )


def semantic_blocks(text: str) -> Iterable[tuple[int, str]]:
    """Yield paragraph/list-record sized blocks with their source offsets."""
    start = 0
    for match in re.finditer(r"\n[ \t]*\n", text):
        block = text[start:match.start()]
        if block.strip():
            yield start, block
        start = match.end()
    block = text[start:]
    if block.strip():
        yield start, block


STUDY_IDENTIFIER = re.compile(
    r"(?i)\bPMID[\s:_-]*\d{6,9}\b|\bPMC\d{5,9}\b|\b10\.\d{4,9}/\S{3,}"
)

# One definition of "this text names a maternal side", and one of the paternal side.
#
# 🔴 There used to be three hand-written copies of this vocabulary and they had drifted
# apart, which is a sharper defect than the missing word that exposed it. The detector
# required a possessive in English (`mother'?s`) while accepting the bare noun in Italian
# (`madre`); the negation recogniser — the clause that SUPPRESSES these rules — listed the
# bare English nouns. So the escape hatch recognised more parental language than the net it
# was allowed to open. Nobody chose that; two lists were written at different times from the
# same idea. `PATTERN_ALREADY_SOLVED_GATE`: the failure mode of this repository is uneven
# application, so the fix is one definition every rule composes from, not a fourth list.
#
# Measured before widening, over exactly the surface the gate walks: 20 bare-noun occurrences
# in 3 files. 8 are this file's own patterns (exempt via GATE_INTERNAL_FILES), 11 are in
# `PMID39416860.json`, a manifest the narrow net already flags, and 1 is the heading "The
# mother rule" in a skill — a metaphor, and unpairable because no paternal word follows it.
# So the widening changes no verdict today, which is the only safe moment to install it: the
# corpus is 15 complete reads on its way to hundreds of thousands, and trio papers are the
# normal case in this field, not the exception.
# Speed only (2026-12-07, ADV go): under (?i) the engine tries every alternative at every word start, so a check of the
# first character comes first. The characters are read from the pattern itself; anything not understood leaves the
# pattern as it was (slower, never blind). `test_the_first_character_check_changes_no_match` compares both.
def _first_characters(items) -> tuple[set, bool]:
    """Character-class parts a match of this parsed pattern can start with, and whether it can match nothing."""
    found: set = set()
    for op, value in items:
        name = str(op)
        if name in ("AT", "ASSERT", "ASSERT_NOT"):
            continue
        if name == "LITERAL":
            return found | {re.escape(chr(value))}, False
        if name == "IN":
            for kind, item in value:
                if str(kind) == "LITERAL":
                    found.add(re.escape(chr(item)))
                elif str(kind) == "RANGE":
                    found.add(f"{re.escape(chr(item[0]))}-{re.escape(chr(item[1]))}")
                elif str(kind) == "CATEGORY" and str(item) == "CATEGORY_DIGIT":
                    found.add(r"\d")
                else:
                    raise ValueError(f"class part {kind} {item}")
            return found, False
        if name == "BRANCH":
            parts = [_first_characters(branch) for branch in value[1]]
        elif name == "SUBPATTERN":
            parts = [_first_characters(value[-1])]
        elif name in ("MAX_REPEAT", "MIN_REPEAT"):
            first, empty = _first_characters(value[2])
            parts = [(first, empty or value[0] == 0)]
        else:
            raise ValueError(name)
        for first, _ in parts:
            found |= first
        if not any(empty for _, empty in parts):
            return found, False
    return found, True


def quicker(pattern: re.Pattern) -> re.Pattern:
    """The same search for a pattern that begins with a word boundary and a group, with the first character checked first."""
    source = pattern.pattern
    head = source.find(r"\b(")
    if not 0 <= head <= 6:
        return pattern
    try:
        found, empty = _first_characters(re._parser.parse(source))
        if empty or not found:
            return pattern
        return re.compile(source[:head + 2] + "(?=[" + "".join(sorted(found)) + "])" + source[head + 2:])
    except Exception:                       # an unknown construct, or an interpreter without this parser
        return pattern


MATERNAL_WORDS = r"maternal(?:ly)?|mothers?(?:'s?)?|materno|materna|madre"
PATERNAL_WORDS = r"paternal(?:ly)?|fathers?(?:'s?)?|paterno|paterna|padre"
PARENT_OF_ORIGIN_WORDS = r"parent[- ]of[- ]origin"
MATERNAL_ORIGIN = quicker(re.compile(rf"(?i)\b(?:{MATERNAL_WORDS})\b"))
PATERNAL_ORIGIN = quicker(re.compile(rf"(?i)\b(?:{PATERNAL_WORDS})\b"))
PARENT_ORIGIN = quicker(re.compile(
    rf"(?i)\b(?:{MATERNAL_WORDS}|{PATERNAL_WORDS}|{PARENT_OF_ORIGIN_WORDS})\b"
))


def record_blocks(text: str, rel: str) -> Iterable[tuple[int, str]]:
    """The unit a block-scoped rule is evaluated over.

    🔴 A `.jsonl` file has no blank lines, so `semantic_blocks` yielded it whole and every
    block-scoped rule degenerated to file scope — over 706 unrelated published papers in the
    corpus seed, over 400 unrelated propositions in the Pathograph export. Measured before
    this helper existed: a maternal word in one record and a paternal word in another, 630
    records apart, were reported as one pairing, and the reference-genotype safeguard was
    evaluated over the whole file, so the pairing became a BLOCK on a line that contains no
    variant at all. For a line-oriented ledger the record IS the line, and a rule that
    describes "one record" must be evaluated over exactly that unit (Mirror, 2026-08-26).
    """
    if rel.endswith(".jsonl"):
        offset = 0
        for raw in text.splitlines(keepends=True):
            line = raw.rstrip("\r\n")
            if line.strip():
                yield offset, line
            offset += len(raw)
        return
    if Path(rel).suffix.lower() in PRIVACY_EXTRA_SUFFIXES:
        for offset, block in semantic_blocks(text):
            if len(block) <= EXTRA_WINDOW:
                yield offset, block
                continue
            step = EXTRA_WINDOW // 2
            for start in range(0, len(block), step):
                yield offset + start, block[start:start + EXTRA_WINDOW]
                if start + EXTRA_WINDOW >= len(block):
                    break
        return
    yield from semantic_blocks(text)


GRAPH_SLOT = '<script id="graph-data" type="application/json">'
DISTANCE_RULE = 700          # the span two linked parts may have inside a window cut from a long paragraph


def graph_records(text: str) -> list[tuple[int, int]] | None:
    """Spans (start, end) of every node and edge of a graph embedded as JSON in a generated page, or None.

    2026-12-14 (ADV, B1): a page whose data is one embedded graph has records, and a rule that describes one record is
    judged over that record at any distance, not over a window that moves when anything earlier in the page changes.
    None when the page has no such graph or it does not parse in the expected shape: the caller then keeps the windows."""
    start = text.find(GRAPH_SLOT)
    if start < 0:
        return None
    start += len(GRAPH_SLOT)
    end = text.find("</script>", start)
    if end < 0:
        return None
    decoder, spans = json.JSONDecoder(), []

    def skip(pos: int) -> int:
        while pos < end and text[pos] in " \t\r\n":
            pos += 1
        return pos

    try:
        pos = skip(start)
        if text[pos] != "{":
            return None
        pos = skip(pos + 1)
        while text[pos] != "}":
            key, pos = decoder.raw_decode(text, pos)
            pos = skip(pos)
            if text[pos] != ":":
                return None
            pos = skip(pos + 1)
            opener = text[pos]
            if key in ("nodes", "edges") and opener in "{[":
                closer = "}" if opener == "{" else "]"
                pos = skip(pos + 1)
                while text[pos] != closer:
                    first = pos
                    if opener == "{":
                        _, pos = decoder.raw_decode(text, pos)            # the node id
                        pos = skip(pos)
                        if text[pos] != ":":
                            return None
                        pos = skip(pos + 1)
                    _, pos = decoder.raw_decode(text, pos)
                    spans.append((first, pos))
                    pos = skip(pos)
                    if text[pos] == ",":
                        pos = skip(pos + 1)
                    elif text[pos] != closer:
                        return None
                pos = skip(pos + 1)
            else:
                _, pos = decoder.raw_decode(text, pos)
            pos = skip(pos)
            if text[pos] == ",":
                pos = skip(pos + 1)
            elif text[pos] != "}":
                return None
        if pos >= end or skip(pos + 1) != end:
            return None
    except (ValueError, IndexError):
        return None
    return spans or None


def record_units(text: str, rel: str) -> Iterable[tuple[int, str, int | None]]:
    """`record_blocks` for the rules that pair two parts of a record, with the distance the pair may have.

    The third item is None when the whole unit is one record or one short paragraph (the parts may be anywhere in it),
    and DISTANCE_RULE when the unit is a window cut from a long paragraph of a generated page: there the pair counts
    only when both parts lie within that many characters, wherever the cut falls. Every catch that is certain today
    (a pair within 700 characters is always inside one window; a short paragraph is judged whole) is kept; what goes is
    the catch between 701 and 1400 characters that depended on where the page happened to be cut.
    Records of an embedded graph are units of their own at any length."""
    if rel.endswith(".jsonl") or Path(rel).suffix.lower() not in PRIVACY_EXTRA_SUFFIXES:
        for offset, block in record_blocks(text, rel):
            yield offset, block, None
        return
    for first, last in graph_records(text) or ():
        yield first, text[first:last], None
    for offset, block in semantic_blocks(text):
        if len(block) <= EXTRA_WINDOW:
            yield offset, block, None
            continue
        step = EXTRA_WINDOW // 2
        for start in range(0, len(block), step):
            yield offset + start, block[start:start + EXTRA_WINDOW], DISTANCE_RULE
            if start + EXTRA_WINDOW >= len(block):
                break


def within(limit: int, *groups: list[re.Match]) -> tuple[re.Match, ...] | None:
    """One match from each group, all inside `limit` characters, or None."""
    if not all(groups):
        return None
    for anchor in sorted({m.start() for group in groups for m in group}):
        picked = [next((m for m in group if m.start() >= anchor and m.end() <= anchor + limit), None) for group in groups]
        if all(picked):
            return tuple(picked)
    return None


def attribution_window(text: str, block_offset: int, block: str, rel: str) -> str:
    """The text a block's parental claim may be attributed to.

    🔴 A JSON file has no blank lines, so `semantic_blocks` yields it whole and every
    block-scoped rule silently becomes file-scoped. Measured: `PMID39416860.json` is ONE block
    of 19 680 characters, so "maternal and paternal in the same block" degenerates to "both
    words appear somewhere in this manifest" — guaranteed for any manifest about a trio paper.
    That is not the rule anyone wrote. For a per-paper record the file IS the record, and its
    `pmid` field is the attribution, so the window is the file and the scoping question is
    answered honestly rather than by accident.

    For prose the window reaches back to the enclosing `##` heading, because a queue entry
    names its paper in the heading block and argues about it three paragraphs later. Without
    that reach, attribution would depend on how the author happened to break paragraphs.
    """
    if rel.endswith(".json"):
        return text
    if rel.endswith(".jsonl"):
        # One record per line: the record is its own attribution window, and nothing
        # outside it — a heading search would reach back to offset 0, i.e. the whole file.
        return block
    start = text.rfind("\n## ", 0, block_offset)
    return text[start if start >= 0 else 0: block_offset + len(block)]


def parent_origin_is_explicitly_negated(window: str, sides: str = f"{MATERNAL_WORDS}|{PATERNAL_WORDS}") -> bool:
    """Allow policy statements that explicitly remove/decouple this linkage."""
    # Composed from the same vocabulary the detector uses, so this clause can never again
    # recognise parental language that the rules it suppresses do not.
    subject = rf"(?:{PARENT_OF_ORIGIN_WORDS}|{sides})"
    before = (
        r"(?:no|without|removed|redacted|decoupled|de[- ]identified|"
        r"neutralized|excluded)"
    )
    after = (
        r"(?:has been|have been|was|were|is|are)?\s*"
        r"(?:removed|redacted|decoupled|de[- ]identified|neutralized|"
        r"excluded|not (?:retained|linked|reported|included))"
    )
    return bool(
        re.search(rf"(?i)\b{before}\b.{{0,45}}\b{subject}\b", window)
        or re.search(rf"(?i)\b{subject}\b.{{0,45}}\b{after}\b", window)
    )


def person_context_is_explicitly_negated(window: str, whole_word: bool = True) -> bool:
    """Allow statements that explicitly remove the person.

    `whole_word=False` is the older reading, where a bare "no" also matches inside "genotype", "phenotype", "diagnosis" or
    "known". Since 2026-12-07 only a whole word silences a rule. The clinical and geographic rules still ask the older
    way too, for one thing: a hit that only the older reading would have silenced may be reported as REVIEW instead of
    BLOCK (`surfaced_hit_review_code`). A hit the older reading did not silence blocks as before.

    KNOWN LIMIT (2026-12-07): any whole-word negation within 100 characters of the person word silences the rule, also one
    that is about something else. A PASS is therefore not proof that no such sentence exists."""
    subject = (
        r"(?:person|proband|patient|individual|case|participant|"
        r"clinical regimen|parent[- ]of[- ]origin|institution)"
    )
    negation = (
        r"(?:no|not|without|removed|redacted|decoupled|de[- ]identified|"
        r"never|excluded)"
    )
    if whole_word:
        negation = rf"\b{negation}\b"
    return bool(
        re.search(rf"(?i){negation}.{{0,100}}{subject}", window)
        or re.search(rf"(?i){subject}.{{0,100}}{negation}", window)
    )


# Privacy stage 3 (2026-12-07, ADV decision). Words that name a cell system built from donor material, not a person.
CELL_SYSTEM_WORDS = re.compile(r"(?i)patient-derived|derivat[oaie] da(?:l)? paziente")
_AMINO3 = "Ala|Arg|Asn|Asp|Cys|Gln|Glu|Gly|His|Ile|Leu|Lys|Met|Phe|Pro|Ser|Thr|Trp|Tyr|Val"
# Any way of writing a variant, an allele or a genotype, "mutant" and "carrier" included. Words that only describe an
# engineered model (knockout, null, KO, engineered) are not counted when they stand alone. A false match here keeps a
# finding blocking, so it errs wide.
ANY_VARIANT_NOTATION = re.compile(
    r"(?i)\b[cgmnpr]\.[\(\[]?(?:\*|-)?(?:\d|[A-Z][a-z]{0,2}\d)"
    r"|\b(?-i:[ACDEFGHIKLMNPQRSTVWY]\d{1,4}(?:[ACDEFGHIKLMNPQRSTVWY*X]|fs))\b"
    rf"|\b(?:{_AMINO3})\d{{1,4}}(?:{_AMINO3}|Ter|fs|\*)"
    r"|\b(?:genotyp\w*|genotip\w*|allel\w*|biallel\w*|(?:homo|hetero|hemi)zyg\w*|(?:omo|etero|emi)zigo\w*|missense|"
    r"nonsense|frameshift|splice[- ](?:site|variant)\w*|mutations?|mutants?|mutated|variants?|carriers?|"
    r"mutazion[ei]|mutant[ei]|mutat[oaie]|variant[ei]|portator[ei]|portatric[ei])\b"
    r"|\bexons?\s*\d+(?:\s*(?:-|–|to)\s*\d+)?\s*(?:del|dup)\w*|\b(?:deletion|duplication) of exons?\b"
)
# Age, sex, family, the index person, or a pronoun for one: with any of these the text is about somebody.
ANY_PERSON_DETAIL = re.compile(
    r"(?i)\b(?:aged?\s+\d+|\d+[- ](?:year|month|week|day)s?[- ]old|(?:years?|months?|weeks?|days?) of age|"
    r"at \d+ (?:years?|months?|weeks?)|age (?:of|at)|di età|anni|mesi di vita|"
    r"male|female|boy|girl|man|woman|child|infant|newborn|maschio|femmina|bambin[oaie]|neonat[oaie]|"
    r"family|families|mother|father|parents?|parental|maternal|paternal|siblings?|brother|sister|son|daughter|"
    r"cousin|consanguin\w+|famiglia|madre|padre|genitori|fratell\w+|sorell\w+|"
    r"proband\w*|index (?:case|patient)|he|she|his|her|hers|him|suo|sua|suoi|sue)\b"
)


def surfaced_hit_review_code(person_word: str, window: str, attribution: str, reference: tuple) -> str:
    """For a clinical or geographic hit that only the old substring negation silenced: the REVIEW suffix, or "" to BLOCK.

    `reference` holds the patterns of the reference alleles and genotype; one of them anywhere in the window or in the
    attribution window keeps the hit blocking."""
    if any(pattern.search(window) or pattern.search(attribution) for pattern in reference):
        return ""
    if STUDY_IDENTIFIER.search(attribution):
        return "ATTRIBUTED"
    if (CELL_SYSTEM_WORDS.fullmatch(person_word) and not ANY_VARIANT_NOTATION.search(window)
            and not ANY_PERSON_DETAIL.search(window)):
        return "CELL_SYSTEM"
    return ""


# ---------------------------------------------------------------------------------------------
# Opt-in per-file result cache for the privacy scan (ADV-057). OFF by default; nothing below runs, and
# nothing is written, unless `--cache`, `--cache-verify` or LEGEND_GATE_CACHE=1 is given (`--no-cache` wins).
#
# What it relies on, and tests: the privacy scan is a function of one file's text and its repository-relative
# path and of nothing else (every finding it emits carries that path; the per-file loop reads no other
# file). It is NOT used for the link, README-consistency or provenance scans, which are cross-file and
# always run in full. The cache answers a file only when the key matches exactly:
#   key = sha256(digest of THIS script's bytes, relative path, digest of the file's bytes)
# so editing the script (any detector pattern or digest list, any constant) changes every key, and
# editing a file changes its key. The cache file carries a seal over its content: a missing, unreadable,
# malformed, wrongly-sealed or other-format cache is no cache, and the scan runs in full.
# The cache lives next to the git landing lock (`<git common dir>/legend_gate_cache/`), is rewritten
# atomically and holds only the files of the current run.
CACHE_FORMAT = 1
CACHE_ENV = "LEGEND_GATE_CACHE"
CACHE_FILE_ENV = "LEGEND_GATE_CACHE_FILE"


def gate_digest() -> str:
    """The script's own bytes (every pattern, digest list and constant) and the interpreter's version (its `re` and Unicode tables decide what a pattern matches)."""
    return hashlib.sha256(Path(__file__).read_bytes() + b"\0" + sys.version.encode("utf-8")).hexdigest()


def cache_file(root: Path) -> Path | None:
    override = os.environ.get(CACHE_FILE_ENV)
    if override:
        return Path(override)
    try:
        out = subprocess.run(["git", "-C", str(root), "rev-parse", "--git-common-dir"],
                             check=True, capture_output=True, text=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None
    common = Path(out)
    common = common if common.is_absolute() else root / common
    return common / "legend_gate_cache" / f"privacy_v{CACHE_FORMAT}.json"


def cache_seal(gate: str, entries: dict) -> str:
    body = json.dumps({"format": CACHE_FORMAT, "gate_sha256": gate, "entries": entries},
                      sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(body.encode("ascii")).hexdigest()


def cache_load(path: Path | None, gate: str) -> dict | None:
    """The stored entries, or None when there is nothing trustworthy (absent, unreadable, malformed, other gate, bad seal)."""
    if path is None:
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        entries = data["entries"]
        if (data["format"] != CACHE_FORMAT or data["gate_sha256"] != gate or not isinstance(entries, dict)
                or data["seal"] != cache_seal(gate, entries)):
            return None
        for key, items in entries.items():
            if not isinstance(key, str) or not isinstance(items, list):
                return None
            for item in items:
                if (not isinstance(item, list) or len(item) != 5 or not all(isinstance(x, str) for x in (item[0], item[1], item[2], item[4]))
                        or not isinstance(item[3], int)):
                    return None
        return entries
    except (OSError, ValueError, KeyError, TypeError):
        return None


def cache_store(path: Path | None, gate: str, entries: dict) -> bool:
    if path is None:
        return False
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + f".{os.getpid()}.tmp")
        tmp.write_text(json.dumps({"format": CACHE_FORMAT, "gate_sha256": gate, "entries": entries,
                                   "seal": cache_seal(gate, entries)}, sort_keys=True),
                       encoding="utf-8")
        os.replace(tmp, path)
        return True
    except (OSError, ValueError, TypeError):
        return False


def cache_key(gate: str, rel: str, raw: bytes) -> str:
    return hashlib.sha256(gate.encode("ascii") + b"\0" + rel.encode("utf-8", "surrogateescape") + b"\0" + hashlib.sha256(raw).hexdigest().encode("ascii")).hexdigest()


def decode_like_read_text(raw: bytes) -> str:
    """The text `Path.read_text(encoding="utf-8", errors="replace")` returns for these bytes (decoding, then universal-newline translation)."""
    return raw.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n")


def scan_privacy_cached(root: Path, findings: list[Finding], verify: bool = False) -> dict:
    """The privacy scan with a per-file cache. Returns counts; `mismatch` lists files whose cached findings differ from a fresh scan (verify mode only).
    Findings are the same set, to the field, as `scan_privacy_and_secrets(root, findings)` gives; `deduplicate` orders them afterwards, as today."""
    global PRIVACY_FILES
    assert PRIVACY_FILES is None, "scan_privacy_cached is not re-entrant"
    gate = gate_digest()
    path = cache_file(root)
    stored = None if verify else cache_load(path, gate)
    old = cache_load(path, gate) if verify else None
    files = list(iter_privacy_files(root))
    answered: dict[str, list] = {}
    answered_entries: dict[str, list] = {}
    misses: list[Path] = []
    for file in files:
        rel = str(file.relative_to(root))
        try:
            raw = file.read_bytes()
        except OSError:
            misses.append(file)         # unreadable: the scan below meets it exactly as it does today
            continue
        key = cache_key(gate, rel, raw)
        if stored is not None and key in stored:
            answered[rel] = stored[key]
            answered_entries[key] = stored[key]
        else:
            misses.append(file)
    # The files the cache could not answer are read AGAIN, one at a time, and that second read is the one that is both hashed and
    # scanned (the loop's read_text hands back the text decoded from those very bytes), so a file that changes, or changes and changes back,
    # between the first pass and the scan can never be stored under the hash of other bytes than the ones that were judged.
    final_keys: dict[str, str | None] = {}

    def lazily(paths: list[Path]) -> Iterable[Path]:
        for file in paths:
            rel = str(file.relative_to(root))
            PRIVACY_TEXT.clear()
            try:
                raw = file.read_bytes()
            except OSError:
                final_keys[rel] = None
                yield file
                continue
            final_keys[rel] = cache_key(gate, rel, raw)
            PRIVACY_TEXT[file] = decode_like_read_text(raw)
            yield file
        PRIVACY_TEXT.clear()

    fresh: list[Finding] = []
    PRIVACY_FILES = lazily(misses)
    try:
        scan_privacy_and_secrets(root, fresh)
    finally:
        PRIVACY_FILES = None
        PRIVACY_TEXT.clear()
    missed = {str(file.relative_to(root)) for file in misses}
    per_file: dict[str, list] = {rel: [] for rel in missed}
    cacheable = True
    for finding in fresh:
        if finding.path in per_file:
            per_file[finding.path].append([finding.severity, finding.code, finding.path, finding.line, finding.message])
        else:
            cacheable = False           # a finding not tied to a scanned file: nothing is stored from this run
    for items in answered.values():
        findings.extend(Finding(*item) for item in items)
    findings.extend(fresh)
    mismatch = []
    if verify and old is not None:
        for rel, items in per_file.items():
            if final_keys.get(rel) in old and old[final_keys[rel]] != items:
                mismatch.append(rel)
    stored_now = False
    if cacheable:
        entries = {final_keys[rel]: items for rel, items in per_file.items() if final_keys.get(rel)}
        entries.update(answered_entries)
        stored_now = cache_store(path, gate, entries)
    return {"files": len(files), "hits": len(answered), "misses": len(misses), "stored": stored_now, "mismatch": mismatch}


# ---------------------------------------------------------------------------------------------
# The words of the linkage rules. `OLDER` is what the scan read before 2026-12-07 and is judged as it always was.
# `WIDENED` adds the forms below (plurals, variants, Italian forms, two colloquial parental words; ADV approval
# 2026-12-07). A finding that exists only in the widened pass goes through `new_form_finding`: REVIEW when the record
# names a study and no reference allele is near, else BLOCK. The older pass runs alone first, so an added word can
# neither remove nor soften anything that blocked before, not even through the negation clause.
#
# 2026-12-07, accepted by ADV: for an added form, the phrase "reference genotype" disqualifies the REVIEW only when it is
# near the sentence (a reference allele still counts over the whole record), and on a generated page or script both the
# study and the allele are asked of the local window. Reason: nothing that blocked before is weaker, and the public
# atlas build needs it. 'mom' added the same day by the same authority. `WIDENED.parent` is also what the atlas pages
# use to drop a note, a label or a detail.
PERSON_WORDS = (
    r"the\s+proband|proband|index patient|patient-specific|"
    r"patient-derived|individual patient|"
    r"index case|case subject|affected child|affected individual|"
    r"study participant|probando|(?:paziente|caso|soggetto) indice|bambin[oa] affett[oa]|(?:individuo|soggetto|paziente) affett[oa]|"
    r"(?:specifico|specifica) del paziente|derivat[oaie] da(?:l)? paziente|singolo paziente|partecipante allo studio"
)
NEW_PERSON_FORMS = (
    r"probands|index patients|individual patients|index cases|case subjects|affected children|affected individuals|"
    r"study participants|probandi|(?:pazienti|casi|soggetti) indice|bambin[ie] affett[ie]|(?:individui|soggetti|pazienti) affett[ie]|"
    r"partecipanti allo studio|(?:nostr[oa]|piccol[oa]) (?:paziente|bambin[oa])"
)
CLINICAL_WORDS = (
    r"folinate|folinato|lamotrigine|levetiracetam|mg/kg|"
    r"ketogenic diet|AED titration|clinical record|clinical regimen|"
    r"patient cells?|cellule (?:del|di|the) proband"
)
NEW_CLINICAL_FORMS = (
    r"folinic acid|acido folinico|lamotrigina|dieta chetogenica|ketogenic diets|anti-?seizure titration|titolazione|"
    r"medical records?|clinical records|cartella clinica|regime clinico|patient's cells?|(?:cellule|fibroblasti) del paziente|mg per kg"
)
GEOGRAPHY_WORDS = r"Italy|Italia|Italian"
NEW_GEOGRAPHY_FORMS = r"Italians|italiano|italiana|italiani|italiane"
NEW_MATERNAL_FORMS = r"materni|materne|madri|mamma|mums?(?:'s)?|moms?(?:'s)?"
NEW_PATERNAL_FORMS = r"paterni|paterne|padri|papà|dads?(?:'s)?"
LINKAGE_WORDS = (
    r"compound[- ]het(?:erozyg(?:ous|osity)?)?|"
    r"biallelic(?: genotype)?|"
    r"compound[- ]eterozigot[eo]|eterozigosi composta|"
    r"genotipo biallelico|biallelic[oa]|"
    r"in trans|paired alleles?|allelic combination|compound genotype|"
    r"same (?:case|individual|patient|person)|co[- ]?occurr(?:ing|ed|ence)|"
    r"carr(?:y|ies|ied) both|two[- ]variant genotype|"
    r"(?:stess[oa]|medesim[oa]) (?:caso|individuo|paziente|persona|soggetto|bambin[oa])|eterozigot[eiao] compost[oaie]|"
    r"biallelic(?:i|he)|(?:porta|portano|portatore di|portatrice di) entramb[ei]|combinazione allelica|genotipo composto|"
    r"alleli (?:appaiati|accoppiati)|genotipo a due varianti|co[- ]?occorr(?:ono|enza|enti?)"
)
NEW_LINKAGE_FORMS = (
    r"same (?:cases|individuals|patients|persons)|compound[- ]heterozygotes?|both variants|co[- ]?occurs?|carrying both|"
    r"double heterozyg\w*|(?:stessi|stesse|medesimi|medesime) (?:casi|individui|pazienti|persone|soggetti|bambin[ie])|"
    r"doppia eterozigosi|entrambe le varianti|coesist\w+|portando entramb[ei]"
)
# Privacy stage 4.2 (2026-12-07, ADV go from ADV-594): Spanish, German and French forms of the same groups. Each row is
# (group, strings of which every match holds one, "|"-separated, pattern): the search guards are built from the second column, so a
# form cannot be added without its guard. They count as added word forms (REVIEW with a study and no reference allele).
# Negations are NOT translated: in these languages a rule is silenced less, never more. Written without a native
# speaker; a PASS is not proof that no such sentence exists.
OTHER_LANGUAGES = (
    ('maternal', 'madres', r"madres"),
    ('maternal', 'maternos|maternas|maternel', r"maternos|maternas|maternel(?:le)?s?"),
    ('maternal', 'mamá', r"mamás?"),
    ('maternal', 'mutter', r"mutter"),
    ('maternal', 'mütter', r"mütter(?:n|lich(?:e[mnrs]?|erseits)?)?"),
    ('maternal', 'maman', r"mamans?"),
    ('maternal', 'mère', r"mères?"),
    ('paternal', 'padres', r"padres"),
    ('paternal', 'paternos|paternas|paternel', r"paternos|paternas|paternel(?:le)?s?"),
    ('paternal', 'papá', r"papás?"),
    ('paternal', 'papa', r"papa"),
    ('paternal', 'vater', r"vaters?"),
    ('paternal', 'väter', r"väter(?:n|lich(?:e[mnrs]?|erseits)?)?"),
    ('paternal', 'père', r"pères?"),
    ('origin', 'origen parental', r"origen parental"),
    ('origin', 'origine parentale', r"origine parentale"),
    ('origin', 'elterlich', r"elterliche[rn]? (?:herkunft|ursprungs?)"),
    ('person', 'probandos', r"probandos"),
    ('person', 'probanda', r"probandas?"),
    ('person', 'probanden', r"probanden"),
    ('person', 'probandin', r"probandin(?:nen)?"),
    ('person', 'índice', r"(?:paciente|caso)s? índices?"),
    ('person', 'afectad', r"(?:niñ[oa]|individuo|paciente|sujeto)s? afectad[oa]s?"),
    ('person', 'nuestr', r"nuestr[oa]s? (?:paciente|niñ[oa])s?"),
    ('person', 'participante', r"participantes? (?:del|en el) estudio"),
    ('person', 'derivad|específic|un solo|paciente individual', r"derivad[oa]s? del? paciente|(?:específic[oa]s? del|un solo) paciente|paciente individual"),
    ('person', 'indexpatient|indexf', r"indexpatient(?:in)?(?:en|innen)?|indexf(?:all|älle)"),
    ('person', 'betroffen', r"betroffene[nrs]? (?:kind(?:es|er|ern)?|patient(?:in|en)?|person|individuum)"),
    ('person', 'unser', r"unser(?:e[mnrs]?)? (?:patient(?:in|en)?|kind(?:es)?)"),
    ('person', 'studienteilnehm', r"studienteilnehmer(?:in|n|innen)?"),
    ('person', 'patienteneigen|patientenspezifisch', r"patienten(?:eigen|spezifisch)\w*"),
    ('person', 'cas index', r"cas index"),
    ('person', 'patient index|patiente index', r"patiente? index"),
    ('person', 'propositus', r"propositus"),
    ('person', 'proposant', r"(?:le|la) proposante?"),
    ('person', 'atteint', r"(?:enfant|patiente?|sujet|individu)s? atteinte?s?"),
    ('person', 'notre ', r"notre (?:patiente?|enfant)"),
    ('person', 'étude', r"participante?s? à l['’]étude"),
    ('person', 'érivé', r"dérivée?s? d[ue] patient(?:e)?"),
    ('clinical', 'folínico', r"ácido folínico"),
    ('clinical', 'cetog', r"dieta cetog[ée]nica"),
    ('clinical', 'historia', r"historias? clínicas?"),
    ('clinical', 'gimen cl', r"r[ée]gimen clínico"),
    ('clinical', 'del paciente', r"(?:células|fibroblastos) del paciente"),
    ('clinical', 'mg por kg', r"mg por kg"),
    ('clinical', 'folins', r"folinsäure"),
    ('clinical', 'ketogene di|ketogenen di|ketogener di', r"ketogene[nr]? diät"),
    ('clinical', 'lamotrigin', r"lamotrigin"),
    ('clinical', 'krankenakte|patientenakte', r"(?:kranken|patienten)akten?"),
    ('clinical', 'patientenzellen|des patienten', r"patientenzellen|(?:zellen|fibroblasten) des patienten"),
    ('clinical', 'mg pro kg', r"mg pro kg"),
    ('clinical', 'folinique', r"acide folinique"),
    ('clinical', 'gime c', r"r[ée]gime cétogène"),
    ('clinical', 'dossier médical|dossier clinique', r"dossier (?:médical|clinique)"),
    ('clinical', 'du patient', r"(?:cellules|fibroblastes) du patient"),
    ('clinical', 'mg par kg', r"mg par kg"),
    ('geography', 'italien', r"italien(?:ne)?s?|italienisch\w*|italiener(?:in|n|innen)?"),
    ('geography', 'italie', r"italie"),
    ('linkage', 'heterocig', r"heterocigot[oa]s? compuest[oa]s?|heterocigosis compuesta|doble heterocig\w+"),
    ('linkage', 'lélic|bialelic', r"bial[ée]lic[oa]s?"),
    ('linkage', 'en trans', r"en trans"),
    ('linkage', 'alélica', r"combinación alélica"),
    ('linkage', 'genotipo compuesto', r"genotipo compuesto"),
    ('linkage', 'mismo |misma |mismos |mismas ', r"mism[oa]s? (?:caso|individuo|paciente|persona|sujeto|niñ[oa])s?"),
    ('linkage', 'ambas', r"ambas variantes|(?:porta|portan|portador(?:a)? de) ambas"),
    ('linkage', 'coexisten', r"coexist(?:en|encia)"),
    ('linkage', 'kombiniert|doppelt|heterozygoten|heterozygotem|heterozygoter|compound heterozygot|compound-heterozygot', r"(?:kombiniert|doppelt)[- ]heterozygot\w*|compound[- ]heterozygot(?:e[mnrs]?)?"),
    ('linkage', 'biallelisch', r"biallelisch\w*"),
    ('linkage', 'beide', r"beiden? varianten|trägt beide"),
    ('linkage', 'selbe', r"(?:der|die|das)selben? (?:patient\w*|person|fall|individuum|kind)"),
    ('linkage', 'allelkombination', r"allelkombination"),
    ('linkage', 'hétérozyg', r"hétérozygot(?:e|ie)s? composites?|double hétérozyg\w+"),
    ('linkage', 'allélique', r"bialléliques?|combinaison allélique"),
    ('linkage', 'génotype composite', r"génotype composite"),
    ('linkage', 'les deux', r"les deux variante?s?|porte(?:nt)? les deux"),
    ('linkage', 'même', r"(?:le|la) même (?:cas|individu|patiente?|personne|sujet|enfant)"),
    ('linkage', 'des deux', r"porteu(?:r|se) des deux"),
)


def _also(group: str, forms: str = "") -> str:
    return "|".join(([forms] if forms else []) + [pattern for name, _, pattern in OTHER_LANGUAGES if name == group])


def _literals(*groups: str) -> tuple:
    return tuple(dict.fromkeys(literal for name, literals, _ in OTHER_LANGUAGES if name in groups for literal in literals.split("|")))


REPORT_SEPARATOR = r"\s+(?:id\s*)?"
NEW_REPORT_SEPARATOR = r"\s*(?:(?:id|n\.|no\.|nr\.?|n\.?[°º]|numero|number)\s*)?[:#]?\s*"
REPORT_WORDS = r"referto|report"
NEW_REPORT_WORDS = r"informe|befund|bericht|rapport|compte[- ]rendu"
REPORT_GUARDS = ("report", "referto", "informe", "befund", "bericht", "rapport", "compte")


class Words(NamedTuple):
    report_id: re.Pattern
    person: re.Pattern
    clinical: re.Pattern
    geography: re.Pattern
    linkage: re.Pattern
    maternal: re.Pattern
    paternal: re.Pattern
    parent: re.Pattern
    sides: str                  # the parental alternation, for the negation clause of the same pass
    guards: dict                # literals one of which any match of that group contains (speed only, see GUARDS_WRITTEN_FOR)


GUARDS = {
    "maternal": ("materna", "materno", "mother", "madre"),
    "paternal": ("paterna", "paterno", "father", "padre"),
    "person": ("proband", "patient", "index case", "case subject", "affected ", "study participant", "indice", "affett", "paziente", "partecipante"),
    "beside": ("folinat", "lamotrigine", "levetiracetam", "mg/kg", "ketogenic", "titration", "clinical r", "patient cell", "cellule", "italy", "italia"),
}
WIDENED_GUARDS = {
    "maternal": GUARDS["maternal"] + ("materni", "materne", "madri", "mamma", "mum", "mom") + _literals("maternal"),
    "paternal": GUARDS["paternal"] + ("paterni", "paterne", "padri", "papà", "dad") + _literals("paternal"),
    "origin": _literals("origin"),
    "person": GUARDS["person"] + ("partecipanti", "individual", "bambin") + _literals("person"),
    "beside": GUARDS["beside"] + ("folinic", "folinico", "lamotrigina", "chetogenica", "titolazione", "medical record", "cartella clinica",
                                  "regime clinico", "patient's cell", "del paziente", "mg per kg", "italian") + _literals("clinical", "geography"),
}
# one of these is part of every added form; the search around it decides ("mum" is also inside "maximum")
NEW_FORM_LITERALS = (
    "probands", "probandi", "index patients", "individual patients", "index cases", "case subjects", "affected children",
    "affected individuals", "study participants", " indice", " affett", "partecipanti allo studio", "nostro ", "nostra ", "piccolo ",
    "piccola ", "folinic acid", "acido folinico", "lamotrigina", "chetogenica", "ketogenic diets", "seizure titration", "titolazione",
    "medical record", "clinical records", "cartella clinica", "regime clinico", "patient's cell", "del paziente", "mg per kg",
    "italians", "italiano", "italiana", "italiani", "italiane", "materni", "materne", "madri", "mamma", "mum", "mom", "paterni", "paterne",
    "padri", "papà", "dad", "same cases", "same individuals", "same patients", "same persons", "heterozygote", "both variants",
    "co-occur", "cooccur", "co occur", "carrying both", "double heterozyg", "stessi ", "stesse ", "medesimi ", "medesime ", "doppia eterozigosi",
    "entrambe le varianti", "coesist", "portando entramb",
) + _literals(*dict.fromkeys(name for name, _, _ in OTHER_LANGUAGES))


def _words(*alternatives: str) -> re.Pattern:
    return quicker(re.compile(rf"(?i)\b(?:{'|'.join(alternatives)})\b"))


def _report(separator: str, report_words: str = REPORT_WORDS) -> re.Pattern:
    return quicker(re.compile(rf"(?i)\b(?:{report_words}){separator}(?<![A-Za-z0-9])((?-i:NG)[-\d]{{5,}})\b"))


OLDER = Words(_report(REPORT_SEPARATOR), _words(PERSON_WORDS), _words(CLINICAL_WORDS), _words(GEOGRAPHY_WORDS), _words(LINKAGE_WORDS),
              MATERNAL_ORIGIN, PATERNAL_ORIGIN, PARENT_ORIGIN, f"{MATERNAL_WORDS}|{PATERNAL_WORDS}", GUARDS)
WIDENED = Words(
    _report(NEW_REPORT_SEPARATOR, f"{REPORT_WORDS}|{NEW_REPORT_WORDS}"),
    _words(_also("person", NEW_PERSON_FORMS), PERSON_WORDS), _words(_also("clinical", NEW_CLINICAL_FORMS), CLINICAL_WORDS),
    _words(_also("geography", NEW_GEOGRAPHY_FORMS), GEOGRAPHY_WORDS),
    _words(_also("linkage", NEW_LINKAGE_FORMS), LINKAGE_WORDS),
    _words(_also("maternal", NEW_MATERNAL_FORMS), MATERNAL_WORDS), _words(_also("paternal", NEW_PATERNAL_FORMS), PATERNAL_WORDS),
    _words(_also("maternal", NEW_MATERNAL_FORMS), _also("paternal", NEW_PATERNAL_FORMS), _also("origin"), MATERNAL_WORDS,
           PATERNAL_WORDS, PARENT_OF_ORIGIN_WORDS),
    f"{_also('maternal', NEW_MATERNAL_FORMS)}|{_also('paternal', NEW_PATERNAL_FORMS)}|{_also('origin')}|{MATERNAL_WORDS}|{PATERNAL_WORDS}",
    WIDENED_GUARDS,
)
# a file with none of these (and no report identifier written the new way) reads the same under both vocabularies
ANY_NEW_FORM = _words(NEW_PERSON_FORMS, NEW_CLINICAL_FORMS, NEW_GEOGRAPHY_FORMS, NEW_MATERNAL_FORMS, NEW_PATERNAL_FORMS, NEW_LINKAGE_FORMS,
                      *(pattern for _, _, pattern in OTHER_LANGUAGES))

# Privacy stage 5.1 (2026-12-07, ADV decision after ADV-596): the cDNA name of the same missense allele was read by no
# rule. `VARIANT_A_DIGITS`: every match holds one of them, for the searches that skip a text without the allele.
VARIANT_A_DIGITS = ("230", "689")
VARIANT_A = re.compile(
    r"(?i)(?:\bQ\s*230\s*P\b|\bp\.\s*\(?Gln\s*230\s*Pro\)?\b|"
    r"\bGln\s*230\s*Pro\b|\bc\.\s*689\s*A\s*>\s*C\b)"
)
VARIANT_B = re.compile(
    r"(?i)\bc\.\s*1057\s*[-\N{MINUS SIGN}\N{EN DASH}]\s*2\s*A\s*>\s*G\b"
)
CROSS_PARAGRAPH_PAIRING = quicker(re.compile(
    r"(?is)\b(?:"
    r"(?:these|the)\s+two\s+(?:variants?|alleles?)|"
    r"together.{0,120}(?:variants?|alleles?)|"
    r"(?:variants?|alleles?).{0,120}together|"
    r"combin(?:e|es|ed|ing).{0,120}(?:variants?|alleles?)|"
    r"(?:queste|le)\s+due\s+(?:varianti|alleli)|insieme.{0,120}(?:varianti|alleli)|(?:varianti|alleli).{0,120}insieme|"
    r"(?:estas|las)\s+dos\s+(?:variantes|alelos)|junt[oa]s.{0,120}(?:variantes|alelos)|(?:variantes|alelos).{0,120}junt[oa]s|"
    r"(?:diese|die)\s+beiden\s+(?:varianten|allele)|zusammen.{0,120}(?:varianten|allele[n]?)|(?:varianten|allele).{0,120}zusammen|"
    r"(?:ces|les)\s+deux\s+(?:variants?|variantes|allèles)|ensemble.{0,120}(?:variants?|allèles)|(?:variants?|allèles).{0,120}ensemble|"
    r"combin(?:a|ano|ando|ate|ati).{0,120}(?:varianti|alleli)"
    r")\b"
))
REFERENCE_GENOTYPE = quicker(re.compile(
    r"(?i)\b(?:reference genotype|genotipo di riferimento|genotipo de referencia|referenzgenotyps?|g[ée]notype de r[ée]f[ée]rence|"
    r"worked[- ]example alleles?)\b"
))
REFERENCE_PATTERNS = (VARIANT_A, VARIANT_B, REFERENCE_GENOTYPE)


def holds_a_new_form(text: str, lowered: str, search_all: bool) -> bool:
    """Whether any added word form is in the file; without one, both vocabularies read it the same."""
    if search_all:
        return bool(ANY_NEW_FORM.search(text))
    for literal in NEW_FORM_LITERALS:
        at = lowered.find(literal)
        while at >= 0:
            inside = literal in ("mum", "mom", "dad", "en trans", "papa") and at and lowered[at - 1].isalpha()   # "maximum", "been transcribed"
            if not inside and ANY_NEW_FORM.search(text, max(0, at - 24), at + len(literal) + 24):
                return True
            at = lowered.find(literal, at + 1)
    return False


# Privacy stage 4.1 (2026-12-07, ADV go from the independent test ADV-594). A page built with `html.escape` writes the
# splice allele with an entity, embedded JSON writes `\u003e` and `\n`, and prose wraps a phrase over two lines or uses a
# non-breaking hyphen: the rules read none of that. So the linkage rules are asked a SECOND time of a plain copy of the
# text. Additive only: the reading of the text as written is unchanged and its findings stand whatever the copy says.
# The copy keeps blank lines and markdown headings (paragraph and attribution limits) and every line of a data file
# (`LINE_RECORDS`). What ONLY the copy shows is judged like an added word form (`new_form_finding`): BLOCK, or REVIEW
# when a study is named and no reference allele is near.
# NOT covered by the copy: the identifier, address and secret searches, markup inside a phrase, percent-encoding.
# A line break in these separates records or lies between values, never inside one: their lines are kept.
LINE_RECORDS = {".json", ".jsonl", ".tsv", ".csv"}
SAME_LENGTH = {
    **{code: " " for code in (0xA0, 0x1680, *range(0x2000, 0x200B), 0x202F, 0x205F, 0x3000)},
    **{code: "-" for code in (*range(0x2010, 0x2016), 0x2212, 0xFE58, 0xFE63, 0xFF0D)},
    0xFF1E: ">",
}
INVISIBLE = "\u00ad\u200b\u200c\u200d\u200e\u200f\u2060\ufeff"
PLAIN_CHARACTERS = {**SAME_LENGTH, 9: " ", 10: " ", 13: " ", **{ord(char): None for char in INVISIBLE}}
LINE_WRAP = re.compile(r"\n(?<![ \r\n]\n)(?![ \r\n>]|#{1,6} )")          # a bare wrap inside a paragraph
# Each search starts with a literal or a small class, so that it skips through the text (one combined pattern was 15
# times slower). Same-length changes are made first, in one sweep each; these are the ones that change the length.
INDENTED_WRAP = re.compile(r"\n(?![ \r]*\n)(?![ ]*#{1,6} )[ ]*(?:>[ ]*)*")      # a wrap with spaces or a quote mark
SPACE_RUN = re.compile(r"  +")
ESCAPE = re.compile(r"\\(?:u[0-9a-fA-F]{4}|[ntr>-]|(?=&(?:gt|#62|#x3[eE]);))")     # the last: `\>` escaped again
ENTITY = re.compile(r"&(?:#[0-9]{1,7}|#[xX][0-9a-fA-F]{1,6}|[A-Za-z][A-Za-z0-9]{1,31});")
INVISIBLE_CHARACTER = re.compile(f"[{INVISIBLE}]")
PLAIN_SEARCHES = (LINE_WRAP, INDENTED_WRAP, SPACE_RUN, ESCAPE, ENTITY, INVISIBLE_CHARACTER)


def plain_copy(text: str, rel: str) -> tuple[str, list[int], list[int]]:
    """`text` with its encodings undone, and where each stretch of the copy starts in the copy and in the text."""
    suffix = Path(rel).suffix.lower()
    keep_lines = suffix in LINE_RECORDS
    base = text if suffix in (".tsv", ".csv") else text.replace("\t", " ")       # a tab there separates cells
    if not base.isascii():
        for code, new in SAME_LENGTH.items():
            if chr(code) in base:
                base = base.replace(chr(code), new)
    if not keep_lines:
        base = LINE_WRAP.sub(" ", base)

    changes: list[tuple[int, int, str]] = []                                      # (start, minus end, replacement)
    if not keep_lines:
        for match in INDENTED_WRAP.finditer(base):
            begin = match.start()
            while begin and base[begin - 1] in " \r":
                begin -= 1
            if begin and base[begin - 1] != "\n":                                 # else the line above is blank
                changes.append((begin, -match.end(), " "))
        changes += [(match.start(), -match.end(), " ") for match in SPACE_RUN.finditer(base)]
    for match in ESCAPE.finditer(base) if "\\" in base else ():
        body = match.group()[1:]
        if not body:
            new = ""
        elif body[0] == "u":
            code = int(body[1:], 16)
            new = match.group() if 0xD800 <= code <= 0xDFFF else chr(code).translate(PLAIN_CHARACTERS)
        else:
            new = " " if body in "ntr" else body
        changes.append((match.start(), -match.end(), new))
    if "&" in base:
        changes += [(match.start(), -match.end(), html.unescape(match.group()).translate(PLAIN_CHARACTERS))
                    for match in ENTITY.finditer(base)]
    if any(char in base for char in INVISIBLE):
        changes += [(match.start(), -match.end(), "") for match in INVISIBLE_CHARACTER.finditer(base)]

    pieces: list[str] = []
    here, there = [0], [0]
    end = size = 0
    spaced = False                                                                # the copy so far ends with a space
    for begin, minus_end, new in sorted(changes):
        stop = -minus_end
        if begin < end:
            continue
        if begin > end:
            spaced = base[begin - 1] == " "
        if new == " " and (spaced or base[stop:stop + 1] == " "):
            new = ""
        if new == base[begin:stop]:
            continue
        size += begin - end
        pieces += (base[end:begin], new)
        here.append(size)
        there.append(begin)
        size += len(new)
        spaced = new.endswith(" ") or (not new and spaced)
        end = stop
        here.append(size)
        there.append(end)
    pieces.append(base[end:])
    return "".join(pieces), here, there


def both_vocabularies(text: str, rel: str, may, has, search_all: bool, line_of) -> list[tuple[int, Finding]]:
    """The linkage rules over one text: the older words, then whatever only an added word form finds. Each finding comes
    with the offset it was looked at."""
    older = linkage_findings(text, rel, OLDER, may, has, search_all, line_of)
    found = [(key[1], finding) for key, finding in older]
    lowered = text.lower()
    if holds_a_new_form(text, lowered, search_all) or (has("NG") and may(*REPORT_GUARDS) and WIDENED.report_id.search(text)):
        seen = {key for key, _ in older}
        found.extend((key[1], new_form_finding(text, rel, key[1], finding))
                     for key, finding in linkage_findings(text, rel, WIDENED, may, has, search_all, line_of)
                     if key not in seen)
    return found


# Privacy stage 4.3 (2026-12-07, ADV go from ADV-594). A described individual beside a reference allele is listed for a
# human to read. It NEVER blocks: published case readings must pass. The words are those that point at one person or at
# named relatives (a child or sibling word, an age, a personal pronoun). BY DESIGN it says nothing about: a person far
# from any reference allele, one more than 350 characters from it (the distance the parental rule uses), groups
# ("children", "patients"), sex or family words alone, and animal ages.
_AGE_NUMBER = r"(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)"
# Privacy stage 5.3 (2026-12-07, ADV after ADV-596): ages written as words, and person nouns, in four more languages.
_NUMBER_IT = (r"(?:\d+|uno?|una|due|tre|quattro|cinque|sei|sette|otto|nove|dieci|undici|dodici|tredici|quattordici|quindici|"
              r"sedici|diciassette|diciotto|diciannove|venti|ventiquattro|trenta|trentasei)")
_NUMBER_ES = (r"(?:\d+|uno?|una|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|trece|catorce|quince|dieciséis|"
              r"diecisiete|dieciocho|diecinueve|veinte|veinticuatro|treinta)")
_NUMBER_DE = (r"(?:\d+|eine?[mn]?|zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|elf|zwölf|dreizehn|vierzehn|fünfzehn|"
              r"sechzehn|siebzehn|achtzehn|neunzehn|zwanzig|vierundzwanzig|dreißig)")
_NUMBER_FR = (r"(?:\d+|une?|deux|trois|quatre|cinq|six|sept|huit|neuf|dix|onze|douze|treize|quatorze|quinze|seize|dix-sept|"
              r"dix-huit|dix-neuf|vingt|vingt-quatre|trente)")
DESCRIBED_INDIVIDUAL = quicker(re.compile(
    r"(?i)\b(?:son|daughter|brothers?|sisters?|siblings?|twins?|boy|girl|baby|toddler|infant|newborn|child|kid|"
    r"figli[oa]|fratell[oi]|sorell[ae]|gemell[oiae]|bambin[oa]|neonat[oa]|hij[oa]|herman[oa]s?|niñ[oa]|bebé|"
    r"(?-i:Sohn|SOHN|Tochter|TOCHTER|Bruder|BRUDER|Brüder|Schwester[n]?|SCHWESTER|Geschwister|GESCHWISTER|Zwilling[e]?|Kind|KIND|"
    r"Säugling|Mädchen|MÄDCHEN|Junge|JUNGE|Kleinkind(?:es)?|KLEINKIND|Schulkind|SCHULKIND|Schüler(?:in)?|SCHÜLER(?:IN)?|"
    r"Knabe|KNABE|Jugendliche[rn]?|JUGENDLICHE[RN]?|Neugeborene[rns]?)|"
    r"ragazz(?:in)?[oaie]|bimb[oaie]|(?:il|la|nostr[oa]|mi[oa]) piccol[oa](?=\s*[,:;.(])|chic[oa]s?|muchach[oa]s?|"
    r"(?:el|la) pequeñ[oa](?=\s*[,:;.(])|tout[- ]petite?|écoli(?:er|ère)|gamine?|fils|fille|fillette|frères?|sœurs?|soeurs?|jumeaux|jumelles|enfant|nourrisson|garçon|bébé|"
    r"(?-i:[Hh]e|[Ss]he|him|his|hers|[Hh]er|SHE|HIS|HER)|"
    rf"(?:{_AGE_NUMBER}[- ](?:year|month|week|day)s?[- ]old|(?:years?|months?|weeks?) old|aged \d+)"
    r"(?![- ](?:mice|mouse|rats?|animals?|larvae|zebrafish|flies|cultures?|cells?|organoids?))|"
    r"di \d+ (?:anni|mesi)|(?:anni|mesi) di (?:età|vita)|de \d+ (?:años|meses)|\d+[- ]?(?:jährig|monatig)\w*|âgée? de \d+|"
    rf"(?:di|ha) {_NUMBER_IT} (?:ann[oi]|mes[ei])|(?:de|tiene) {_NUMBER_ES} (?:años?|mes(?:es)?)|"
    rf"{_NUMBER_DE} (?:Jahre?|Monate?|Wochen?) alt|{_NUMBER_DE}[- ]?(?:jährig|monatig)\w*|(?:de|a) {_NUMBER_FR} (?:ans?|mois))\b"
))
DESCRIBED_REACH = 350


# Privacy stage 5.4 (2026-12-07, ADV decision after ADV-596): both reference alleles beside a described individual
# block, with no linking phrase. A word that names no person stays a REVIEW: a duration ("de 2 años", "zweijährig"), or a
# family or age word that qualifies cells or animals ("sister clones", "newborn mice").
_NOT_A_PERSON_FORM = re.compile(r"(?i)(?:di|de|a) |.*(?:jährig|monatig)")
_NOT_A_PERSON_NEXT = re.compile(
    r"(?i)[- ](?:mice|mouse|rats?|pups?|animals?|hamster|zebrafish|larvae|cells?|clones?|chromatids?|lines?|cultures?|"
    r"colony|colonies|strains?|mäuse|maus|ratten?|tiere?|welpen|zellen?|klonen?|zelllinien?|linien?|kulturen?)\b")
# Stage 6.1 (2026-12-07, ADV after ADV-597): Italian, Spanish and French put the cell or animal noun BEFORE the family or
# age word. Only these words are excused that way, and only when the noun stands directly before them.
_FOLLOWS_ITS_NOUN = re.compile(
    r"(?i)fratell[io]|sorell[ae]|figli[aeo]?|gemell[aeio]|neonat[aeio]|herman[oa]s?|hij[oa]s?|s(?:œ|oe)urs?|frères?|filles?|"
    r"fils|jumeaux|jumelles")
_CELL_OR_ANIMAL_BEFORE = re.compile(
    r"(?i)\b(?:cloni|clone|linee|linea|cellule|cellula|colture|coltura|colonie|colonia|ceppi|ceppo|cromatidi|topi|topo|ratti|"
    r"ratto|animali|clones?|clon|líneas?|células?|cultivos?|colonias?|cepas?|cromátidas?|ratones|ratón|ratas?|animales|"
    r"lignées?|cellules?|colonies|souches?|chromatides?|souris|rats?|animaux)\s+$")


# Same day, defect found: "son" is also Spanish "are", French "his/its" and a gene symbol, and "he" Spanish "I have".
# For a BLOCK "son" must read as the English noun, and "he" must not stand before a Spanish participle.
_SON_AFTER = re.compile(r"(?i)(?:\b(?:the|their|his|her|our|my|your|one|first|second|third|youngest|eldest|oldest|older|"
                        r"younger|affected|only)|['’]s)\s+$")
_SON_AFTER_ARTICLE = re.compile(r"(?i)\ban?\s+$")
_SON_ENDS_A_PHRASE = re.compile(r"(?i)\s*(?:[,.;:()]|$)|\s+(?:with|who|was|is|of|has|had|and|aged|born|carries|carried)\b")
_SON_THE_GENE = re.compile(r"(?i)\s+(?:protein|gene|mrna|knockdown|splicing)\b")
_SPANISH_PARTICIPLE = re.compile(r"(?i)\s+\w+(?:ado|ido|isto|echo|uesto)\b")


def names_a_person(text: str, word: re.Match) -> bool:
    """Whether a described-individual match is firm enough to block."""
    form = word.group()
    if _NOT_A_PERSON_FORM.match(form) or _NOT_A_PERSON_NEXT.match(text, word.end()):
        return False
    if _FOLLOWS_ITS_NOUN.fullmatch(form) and _CELL_OR_ANIMAL_BEFORE.search(text[max(0, word.start() - 24):word.start()]):
        return False
    if form.lower() == "he":
        return not _SPANISH_PARTICIPLE.match(text, word.end())
    if form.lower() == "son":
        before = text[max(0, word.start() - 16):word.start()]
        if _SON_THE_GENE.match(text, word.end()):
            return False
        return bool(_SON_AFTER.search(before)
                    or (_SON_AFTER_ARTICLE.search(before) and _SON_ENDS_A_PHRASE.match(text, word.end())))
    return True


def alleles_beside(text: str, words: dict, one_line_records: bool, line_of) -> int | None:
    """The first line of a person word that has both reference alleles within reach, or None."""
    spans = [[m.span() for m in allele.finditer(text)] for allele in (VARIANT_A, VARIANT_B)]
    if not all(spans):
        return None
    for start, word in sorted(words.items()):
        if not names_a_person(text, word):
            continue
        if all(any(low - word.end() <= DESCRIBED_REACH and start - high <= DESCRIBED_REACH
                   and not (one_line_records and "\n" in text[min(low, start):max(high, word.end())])
                   for low, high in allele) for allele in spans):
            return line_of(start)
    return None


def described_individuals(text: str, rel: str, line_of) -> list[Finding]:
    """One REVIEW per file and code, at its first allele line: with or without a published study named within 700 characters.
    The message names every other line that holds the allele or the word, so that a landing can tell what is new."""
    lines: dict[str, dict[int, None]] = {}
    people: dict[int, re.Match] = {}
    one_line_records = Path(rel).suffix.lower() in (".jsonl", ".tsv", ".csv")
    for match in sorted((m for allele in (VARIANT_A, VARIANT_B) for m in allele.finditer(text)), key=re.Match.start):
        low, high = max(0, match.start() - DESCRIBED_REACH), match.end() + DESCRIBED_REACH
        if one_line_records:
            low = max(low, text.rfind("\n", 0, match.start()) + 1)
            stop = text.find("\n", match.end())
            high = min(high, len(text) if stop < 0 else stop)
        words = list(DESCRIBED_INDIVIDUAL.finditer(text, low, high))
        if not words:
            continue
        people.update((word.start(), word) for word in words)
        attributed = STUDY_IDENTIFIER.search(text, max(0, match.start() - 700), match.end() + 700)
        code = "DESCRIBED_INDIVIDUAL_ATTRIBUTED" if attributed else "DESCRIBED_INDIVIDUAL_NEAR_ALLELE"
        named = lines.setdefault(code, {})
        named[line_of(match.start())] = None
        named.update(dict.fromkeys(line_of(word.start()) for word in words))
    found = []
    pair_line = alleles_beside(text, people, one_line_records, line_of)
    if pair_line is not None:
        found.append(Finding("BLOCK", "ALLELE_PAIR_BESIDE_DESCRIBED_INDIVIDUAL", rel, pair_line,
                             "Both reference alleles stand beside a described individual."))
    for code, numbers in lines.items():
        first, *others = numbers
        more = f" Also line(s) {', '.join(map(str, others))}." if others else ""
        found.append(Finding("REVIEW", code, rel, first,
                             "A described individual stands beside a reference allele. Not blocked; read it before publishing." + more))
    return found


# Privacy stage 6.2 to 6.4 (2026-12-07, ADV after ADV-597). These searches can only list: the words are too open or too
# often innocent to stop a publication.
LISTED_ONLY = (
    ("SINGLE_PATIENT_NEAR_ALLELE", "A single patient is mentioned beside a reference allele.", quicker(re.compile(
        r"(?i)\b(?:an?|one|this|that|the|our|il|la|un|una|une|el|le|ein|eine|der|die|diese[rs]?|questo|questa|este|esta|"
        r"cette|unsere?|nostr[oa]|nuestr[oa]|notre)\s+(?:(?:young|male|female|affected|index)\s+)?"
        r"(?:patient(?:in|e)?|paziente|paciente)\b(?![- ](?:\d|derived|specific|based|alleles?|genotypes?|level|class|count|"
        r"cells?|fibroblasts?|organoids?|ipscs?|samples?|lines?|material|tissue|data|registr|cohort|series|group|"
        r"organi[sz]ation|advoca|population))"))),
    # 6.3: the ages that carry a preposition are already read as a described individual, and none of these blocks: a
    # duration reads the same (measured on ADV-597: four false blocks, no linked sentence gained).
    ("AGE_NEAR_ALLELE", "A number of months or years stands beside a reference allele.", quicker(re.compile(
        rf"(?i)\b(?:{_NUMBER_IT} (?:anni|mesi)|{_NUMBER_ES} (?:años|meses)|{_NUMBER_FR} (?:ans|mois)|"
        rf"{_NUMBER_DE} (?:Jahren?|Monaten?))\b(?!\s+(?:später|lang|zuvor|fa|dopo|más tarde|después|plus tard|après))"))),
    # 6.4: nouns and chart abbreviations met unlisted. The list is open-ended and ambiguous, so it only lists.
    ("PERSON_WORD_NEAR_ALLELE", "A word that may name one person stands beside a reference allele.", quicker(re.compile(
        r"(?i)\b(?:little one|gosses?|demoiselle|bout de chou|chavale?|chiquit[oa]|(?:le petit|la petite)(?=\s*[,:;.(])|"
        r"(?-i:(?:[Dd]er|[Dd]ie|[Dd]as) Kleine(?=\s*[,:;.(])|Bube[n]?|Jungen|Mama|(?:Pt|Paz|Pac|Pat)\.(?=\s*\d)))"))),
)


def listed_only(text: str, rel: str, line_of) -> list[Finding]:
    """One REVIEW per file and kind of mention within reach of a reference allele; every line is named."""
    one_line_records = Path(rel).suffix.lower() in (".jsonl", ".tsv", ".csv")
    windows = []
    for match in sorted((m for allele in (VARIANT_A, VARIANT_B) for m in allele.finditer(text)), key=re.Match.start):
        low, high = max(0, match.start() - DESCRIBED_REACH), match.end() + DESCRIBED_REACH
        if one_line_records:
            low = max(low, text.rfind("\n", 0, match.start()) + 1)
            stop = text.find("\n", match.end())
            high = min(high, len(text) if stop < 0 else stop)
        windows.append((low, high))
    found = []
    for code, message, pattern in LISTED_ONLY:
        numbers = dict.fromkeys(line_of(word.start()) for low, high in windows for word in pattern.finditer(text, low, high))
        if numbers:
            first, *others = numbers
            more = f" Also line(s) {', '.join(map(str, others))}." if others else ""
            found.append(Finding("REVIEW", code, rel, first, f"{message} Not blocked; read it before publishing.{more}"))
    return found


def attribution_at(text: str, rel: str, offset: int) -> str:
    """The attribution window of the record that holds `offset`."""
    holder = None
    for block_offset, block in record_blocks(text, rel):
        if block_offset > offset:
            break
        holder = (block_offset, block)
    # asked once: on a page with no heading each call reaches back to the start of the file
    return attribution_window(text, *holder, rel) if holder else ""


NEW_WORD = "by a word form added 2026-12-07"


def new_form_finding(text: str, rel: str, offset: int, finding: Finding, how: str = NEW_WORD) -> Finding:
    """Judge a finding that only an added word form produced: REVIEW when a study is named and no reference allele is
    near, else BLOCK. A finding that pairs a variant or the reference genotype stays BLOCK as it came.

    "Near" for a reference allele is the local window AND the whole attribution window (as wide as the study that can
    suspend the block). The phrase "reference genotype" is no allele and counts in the local window only: in a per-paper
    JSON record the attribution window is the file, and the phrase alone there says nothing about the sentence.

    A generated page or script (`PRIVACY_EXTRA_SUFFIXES`) has no records to attribute to: its attribution window would
    be everything above the sentence, so there both the study and the allele are asked of the local window."""
    families = {"CLINICAL_CASE": "CLINICAL_CASE_LINKAGE", "GEOGRAPHIC_CASE": "GEOGRAPHIC_CASE_LINKAGE",
                "PARENT_OF_ORIGIN_PAIR": "PARENT_OF_ORIGIN_PAIRING", "REPORT_IDENTIFIER": "REPORT_IDENTIFIER"}
    paired = finding.code in ("PARENT_OF_ORIGIN_PAIRING", "PARENT_OF_ORIGIN_ATTRIBUTED")
    family = "PARENT_OF_ORIGIN_PAIR" if paired else next(
        (name for name in families if finding.code == name or finding.code.startswith(name + "_")), None)
    if family is None:
        return finding
    window = text[max(0, offset - 700):offset + 700]
    message = finding.message.replace(" Not blocked; read it before publishing.", "")
    attribution = window if Path(rel).suffix.lower() in PRIVACY_EXTRA_SUFFIXES else attribution_at(text, rel, offset)
    near = REFERENCE_GENOTYPE.search(window) or any(
        allele.search(window) or allele.search(attribution) for allele in (VARIANT_A, VARIANT_B))
    if STUDY_IDENTIFIER.search(attribution) and not near:
        code = ("PARENT_OF_ORIGIN" if paired else family) + "_ATTRIBUTED"
        return Finding("REVIEW", code, finding.path, finding.line,
                       message + f" Found only {how}; not blocked; read it before publishing.")
    return Finding("BLOCK", families[family], finding.path, finding.line, message)


# 2026-12-07 (ADV): the block stands, and says how to get past it without asking anyone.
REWORD_THE_PAIR = (" To fix: describe the model or group at class level (for example 'patient-derived cell models of the "
                   "genotype class') and take the two allele names away from it.")


def linkage_findings(text: str, rel: str, words: Words, may, has, search_all: bool, line_of) -> list[tuple[tuple, Finding]]:
    """The rules that link words to each other, over one file. Each finding comes with a key that names its rule and the
    place it was looked at, so that the widened pass can be compared with the older one."""
    found: list[tuple[tuple, Finding]] = []
    has_a, has_b = has(*VARIANT_A_DIGITS), has("1057")          # VARIANT_A, VARIANT_B
    has_maternal = may(*words.guards["maternal"])
    has_paternal = may(*words.guards["paternal"])
    has_parent = has_maternal or has_paternal or may("parent", *words.guards.get("origin", ()))
    if has("NG") and may(*REPORT_GUARDS):
        for match in words.report_id.finditer(text):
            found.append((("report", match.start(1)), Finding(
                "BLOCK", "REPORT_IDENTIFIER", rel, line_of(match.start()),
                "A case/report identifier remains in public material.")))

    # A linked two-variant genotype can re-identify even when words such as
    # "proband" have been removed. A generic disease-level genotype rule
    # beside independent worked examples must remain allowed.
    # both findings of a record need the two variants, or the two parental sides, inside it
    variants_here, sides_here = has_a and has_b, has_maternal and has_paternal
    for block_offset, block, limit in record_units(text, rel) if variants_here or sides_here else ():
        relationship = (words.linkage.search(block)
                        if search_all or (variants_here and "1057" in block and any(digits in block for digits in VARIANT_A_DIGITS)) else None)
        if relationship and limit is not None:           # a window of a long paragraph: the three parts must lie close together
            close = within(limit, list(words.linkage.finditer(block)), list(VARIANT_A.finditer(block)), list(VARIANT_B.finditer(block)))
            relationship = close[0] if close else None
        if (
            relationship
            and VARIANT_A.search(block)
            and VARIANT_B.search(block)
        ):
            found.append((("combination", block_offset), Finding(
                "BLOCK", "REIDENTIFYING_VARIANT_COMBINATION", rel,
                line_of(block_offset + relationship.start()),
                "An exact two-variant combination is linked as one genotype/case." + REWORD_THE_PAIR)))
        maternal = words.maternal.search(block) if sides_here else None
        paternal = words.paternal.search(block) if maternal else None
        if maternal and paternal and limit is not None:
            close = within(limit, list(words.maternal.finditer(block)), list(words.paternal.finditer(block)))
            maternal, paternal = close if close else (None, None)
        if (
            maternal
            and paternal
            and not parent_origin_is_explicitly_negated(block, words.sides)
        ):
            # 🔴 ATTRIBUTION, added 2026-08-10 after this rule blocked a published case
            # report and the two sharp rules stayed silent — correctly, because the
            # variants involved are not the reference genotype's.
            #
            # This is the broad net of the three: a maternal word and a paternal word in
            # one block, no variant, no person noun, no reference genotype. Its POPULATION
            # is "every paragraph naming both parents"; its TARGET is "paragraphs about the
            # private individual". A repository built on trio literature lives in the
            # complement, and the corpus had only avoided it by accident — no earlier paper
            # happened to mention both parents in one paragraph.
            #
            # What the line actually is, measured against what already passes: this state
            # carries published individual-level readings throughout — a single-patient case
            # report with age, sex and a ClinVar accession; a thirteen-patient cohort with
            # per-patient variants. All on `main`, all through this gate. So the boundary
            # the repository enforces is not "no individual data", it is "not the private
            # overlay's individual", which is exactly what `CLAUDE.md` says the layering is.
            #
            # So the net now asks whose parents these are, by the only mechanical proxy
            # that separates the two: is this record ATTRIBUTED to a published study. The
            # reference genotype is never suppressed — its variants below force the BLOCK
            # whatever the attribution says, and the two sharp rules fire independently.
            #
            # And a suppression is REPORTED, not silent. A privacy exemption nobody can see
            # in the output is the one that stops being reviewed.
            window = attribution_window(text, block_offset, block, rel)
            # 🔴 THE SAME WINDOW FOR BOTH QUESTIONS, and the first version got this wrong
            # in the dangerous direction: attribution was evaluated on the wide window and
            # the safeguard on the narrow block. A heading naming `Q230P` then WIDENED the
            # attribution without widening the protection, so the reference genotype
            # stopped being unsuppressable exactly when its variant sat in a section title
            # instead of a paragraph — which is the realistic shape, a queue entry titled
            # with its paper and arguing three paragraphs below.
            #
            # A safeguard must be at least as wide as whatever can suspend it. Widening it
            # is conservative in one direction only: it can produce more BLOCKs, never
            # fewer. Found by a reader who tried the neighbouring case instead of the one
            # the test declared.
            reference_present = bool(
                VARIANT_A.search(window)
                or VARIANT_B.search(window)
                or REFERENCE_GENOTYPE.search(window)
            )
            attributed = bool(STUDY_IDENTIFIER.search(window))
            line = line_of(block_offset + min(maternal.start(), paternal.start()))
            if attributed and not reference_present:
                found.append((("pairing", block_offset), Finding(
                        "REVIEW",
                        "PARENT_OF_ORIGIN_ATTRIBUTED",
                        rel,
                        line,
                        "Maternal and paternal sides are paired, and the record is "
                        "attributed to a published study whose variants are not the "
                        "reference genotype's. Not blocked; read it before publishing.")))
            else:
                found.append((("pairing", block_offset), Finding(
                        "BLOCK",
                        "PARENT_OF_ORIGIN_PAIRING",
                        rel,
                        line,
                        "Maternal and paternal disease-model sides are paired in one "
                        "record, with no published study to attribute them to.")))
    # Catch a concluding cross-paragraph reassembly only when it uses
    # explicit pairing language such as "these two variants" or "together".
    for pairing in CROSS_PARAGRAPH_PAIRING.finditer(text) if has_a and has_b else ():
        start = max(0, pairing.start() - 2200)
        end = min(len(text), pairing.end() + 500)
        window = text[start:end]
        relationship = words.linkage.search(window)
        if (
            relationship
            and VARIANT_A.search(window)
            and VARIANT_B.search(window)
        ):
            found.append((("reassembly", pairing.start()), Finding(
                "BLOCK", "REIDENTIFYING_VARIANT_COMBINATION", rel, line_of(pairing.start()),
                "Separated worked examples are explicitly reassembled as one genotype." + REWORD_THE_PAIR)))

    # Parent-of-origin plus an exact variant is itself identifying linkage;
    # it does not require an explicit person noun. Explicit statements that
    # the relationship was removed or decoupled are allowed.
    # both findings need a parental word and, near it, a variant or the reference genotype
    near = has_a or has_b or may("reference genotype", "genotipo di riferimento", "genotipo de referencia", "referenzgenotyp",
                                      "notype de r", "example allele")
    for marker in words.parent.finditer(text) if has_parent and near else ():
        start = max(0, marker.start() - 350)
        end = min(len(text), marker.end() + 350)
        if rel.endswith(".jsonl"):
            # One record per line: a parental word in one record and a variant in the
            # next are two records, and this window must not reach across them.
            start = max(start, text.rfind("\n", 0, marker.start()) + 1)
            line_end = text.find("\n", marker.end())
            end = min(end, len(text) if line_end < 0 else line_end)
        window = text[start:end]
        if (
            (VARIANT_A.search(window) or VARIANT_B.search(window))
            and not parent_origin_is_explicitly_negated(window, words.sides)
        ):
            found.append((("PARENT_OF_ORIGIN_VARIANT_LINKAGE", marker.start()), Finding(
                "BLOCK", "PARENT_OF_ORIGIN_VARIANT_LINKAGE", rel, line_of(marker.start()),
                "Parent-of-origin is linked to an exact variant.")))
        if (
            REFERENCE_GENOTYPE.search(window)
            and not parent_origin_is_explicitly_negated(window, words.sides)
        ):
            found.append((("PARENT_OF_ORIGIN_REFERENCE_GENOTYPE", marker.start()), Finding(
                "BLOCK", "PARENT_OF_ORIGIN_REFERENCE_GENOTYPE", rel, line_of(marker.start()),
                "Parent-of-origin is linked to the persistent reference genotype.")))

    # Semantic/case-linkage checks use local windows, not isolated keywords.
    # a person noun is a finding only beside: both variants; a parental word and one variant; a clinical term; a country
    person_possible = may(*words.guards["person"]) and (
        (has_a and has_b) or (has_parent and (has_a or has_b)) or may(*words.guards["beside"]))
    for marker in words.person.finditer(text) if person_possible else ():
        local_context = text[
            max(0, marker.start() - 120):min(len(text), marker.end() + 120)
        ]
        if person_context_is_explicitly_negated(local_context):
            continue
        start = max(0, marker.start() - 700)
        end = min(len(text), marker.end() + 700)
        # Deliberately NOT clipped to one record on `.jsonl`: clipping it removed
        # cross-record BLOCKs (a person noun in one record, the two variants in the
        # next two) that the file-wide window raised. Uncertainty resolves towards
        # scanning more, never less; the parental-word window above is the one record
        # rule, because a parental word and a variant in different records are not a
        # transmission claim. Blind review R-1, 2026-09-08.
        window = text[start:end]
        if VARIANT_A.search(window) and VARIANT_B.search(window):
            found.append((("person_combination", marker.start()), Finding(
                "BLOCK", "REIDENTIFYING_VARIANT_COMBINATION", rel, line_of(marker.start()),
                "A person/proband is linked to the exact two-variant combination." + REWORD_THE_PAIR)))
        if words.parent.search(window) and (
            VARIANT_A.search(window) or VARIANT_B.search(window)
        ):
            found.append((("person_parent", marker.start()), Finding(
                "BLOCK", "PARENT_OF_ORIGIN_LINKAGE", rel, line_of(marker.start()),
                "Parent-of-origin is linked to a person and a specific variant.")))
        # only the old substring negation would have silenced this one: see the function's docstring
        surfaced = person_context_is_explicitly_negated(local_context, whole_word=False)
        # 2026-12-19 (ADV-695): the message names the PERSON word the rule matched (a word of the gate's own list), never the clinical or place term it was paired with: that
        # one can be a dose or a country taken from a real sentence and would be copied into a public CI log. Three blocked search word lists in one day had to guess which noun.
        person_word = re.sub(r"\s+", " ", marker.group(0)).strip()[:40]
        for rule, kind, message in (
            (words.clinical, "CLINICAL_CASE", f"Clinical regimen/sample detail is linked to a person/proband. Person word: {person_word!r}."),
            (words.geography, "GEOGRAPHIC_CASE", f"Geography is linked to a person/proband context. Person word: {person_word!r}."),
        ):
            if not rule.search(window):
                continue
            review = ""
            if surfaced:
                review = surfaced_hit_review_code(marker.group(0), window, attribution_at(text, rel, marker.start()),
                                                  REFERENCE_PATTERNS)
            found.append(((kind, marker.start()), Finding(
                "REVIEW" if review else "BLOCK", f"{kind}_{review or 'LINKAGE'}", rel,
                line_of(marker.start()),
                message + (" Not blocked; read it before publishing." if review else ""))))
    return found


# The search guards inside `scan_privacy_and_secrets` skip a search for a file that cannot match it. They were written
# for ONE version of the scan: this is its digest. Any other version is searched in full (slower, never blind).
GUARDS_WRITTEN_FOR = "0028757437edb19b35905c5877986ea1a0cd29ccf12522ca9c17770cba174ce5"   # 2026-12-19 ADV-695: guards re-read; the only change is message text (the CLINICAL_CASE and GEOGRAPHIC_CASE messages append the matched PERSON word); no pre-check, pattern, window or finding key moved; planted cases: test_a_case_linkage_block_names_the_person_word_and_never_the_term_it_was_paired_with. Before it: 2026-12-14 B1+B2: guards re-read; the pre-checks (has_a, has_b, has_maternal, has_paternal) are unchanged and the new windows only narrow what a guarded match may pair


def scan_source_digest() -> str:
    """Digest of everything that decides what the privacy scan can match; "" when the source cannot be read."""
    try:
        parts = [inspect.getsource(part) for part in SCAN_PARTS]
    except (OSError, TypeError):
        return ""
    parts += [part.pattern for words in (OLDER, WIDENED) for part in words if isinstance(part, re.Pattern)]
    parts += [repr(GUARDS), repr(WIDENED_GUARDS), repr(NEW_FORM_LITERALS), repr(REPORT_GUARDS), *(pattern.pattern for pattern in PLAIN_SEARCHES), repr(PLAIN_CHARACTERS), repr(sorted(LINE_RECORDS)), DESCRIBED_INDIVIDUAL.pattern, repr(DESCRIBED_REACH), repr(VARIANT_A_DIGITS), _NOT_A_PERSON_FORM.pattern, _NOT_A_PERSON_NEXT.pattern, _SON_AFTER.pattern, _SON_AFTER_ARTICLE.pattern, _SON_ENDS_A_PHRASE.pattern, _SON_THE_GENE.pattern, _SPANISH_PARTICIPLE.pattern, _FOLLOWS_ITS_NOUN.pattern, _CELL_OR_ANIMAL_BEFORE.pattern, QUOTED_PARENT_WORD.pattern, WORD_FOR_WORD.pattern, *(pattern.pattern for _, _, pattern in LISTED_ONLY)]
    parts += [pattern.pattern for pattern in (ANY_NEW_FORM, CROSS_PARAGRAPH_PAIRING, *REFERENCE_PATTERNS)]
    return hashlib.sha256("\0".join(parts).encode("utf-8")).hexdigest()


# Stage 6.1: a child's word quoted from a word list ("mum" in a table of first words) is a word, not a parent. Only a
# parent word that stands alone inside double quotes, with a word for "word" nearby, is set aside, and it is listed.
_QUOTE = r'(?:["«»“”„]|&quot;)'
QUOTED_PARENT_WORD = re.compile(
    rf"(?i){_QUOTE}\s?(mamma|mamá|maman|mama|mum|mom|mummy|mommy|papà|papá|papa|dad|daddy|babbo|mami|papi|mutti|vati)\s?{_QUOTE}")
WORD_FOR_WORD = re.compile(
    r"(?i)\b(?:words?|parol[ae]|palabras?|mots?|wort(?:es)?|wörtern?|worten?|vocabulary|vocabolario|vocabulario|vocabulaire|"
    r"wortschatz)\b")


def set_aside_quoted_words(text: str) -> tuple[str, list[int]]:
    """The text with each quoted word-list parent word blanked at the same length, and where those words were."""
    at = [m.start(1) for m in QUOTED_PARENT_WORD.finditer(text)
          if WORD_FOR_WORD.search(text, max(0, m.start() - 100), m.end() + 100)]
    if not at:
        return text, at
    pieces = list(text)
    for start in at:
        match = QUOTED_PARENT_WORD.search(text, max(0, start - 10))
        pieces[match.start(1):match.end(1)] = "x" * len(match.group(1))
    return "".join(pieces), at


def scan_privacy_and_secrets(root: Path, findings: list[Finding]) -> None:
    private_identifier_digests = frozenset({
        "56a9baaa78e21fd28508d820a750a3bdab648145046ae5d2e91ef2480fcb240b",
        "1075bbd8b99ffc4f7392d08031e6d50389395a43a7d4cf7c5a992c2df5ade9fe",
        "91a1dafb023759ab2b7668304bb56db4a166c343b17ea4809c0536bf1dd4e4b8",
        "f4100df23c7a789e35087608882def10fccba81b106a8b9af573032ec94d1419",
        "edb1270b1e407a89a46c02743cbe544e788e511d418dd83f8580985c525e2f41",
    })
    # These identifiers are sensitive in every capitalization, including
    # uppercase segments inside compound mode/file names.  Keep only digests
    # in the publishable detector source.
    casefold_identifier_digests = frozenset({
        "b6e1557a1ed3900d7be8e28bb5f137d91812f31e59a90ceddac0276bc532d18e",
        "07356e8a472bca7eeb7a79dc0fe9a27df6d1d19ad82caee2bebc122463a1d42c",
        "84b3b06a9ad46e0cbde25d76822932275bdd7c523095911095a930c68b4dc3f3",
    })
    identifier_token = re.compile(r"(?<![A-Za-z])[A-Za-z]{3,24}(?![A-Za-z])")
    # A cryptographic digest is not prose, and the letters inside one are not a name.
    # A long digest can contain a three-letter sensitive token by chance — the longer the
    # repository carries content-addressed seals, the more often. Matches that fall inside
    # a long hexadecimal run are therefore skipped, so that re-sealing a baseline cannot
    # trip the privacy gate at random. This narrows only the digest interior: an identifier
    # in ordinary text is unaffected.
    hex_run = re.compile(r"(?<![0-9A-Fa-f])[0-9A-Fa-f]{32,}(?![0-9A-Fa-f])")
    # The same argument at content-address FRAGMENT length. Candidate identifiers in this
    # repository are `RPC-` + 12 hex characters, and a three-letter private token occurred by
    # chance inside three of them (`pathograph_export.jsonl`, measured 2026-09-07: 3 BLOCKs,
    # all false). Twelve hex characters carrying at least one digit are a content address,
    # not a word; the digit is what separates them from letters, and only the digest
    # interior is narrowed — a token bounded by non-letters outside such a run is unaffected.
    hex_fragment = re.compile(
        r"(?<![0-9A-Za-z])(?=[0-9A-Fa-f]*[0-9])[0-9A-Fa-f]{12,}(?![0-9A-Za-z])"
    )
    # 🔴 THE THRESHOLD IS NOT LOWERED, AND THIS IS WHERE THAT DECISION IS RECORDED.
    # An 8-hex abbreviation of a digest (`abcd1234…`) is SHORTER than the carve-out above, so an
    # alphabetic run inside it reads as a candidate identifier and the gate blocks. That happened
    # to two agents on 2026-09-28; both wrote the full 64-hex digest instead, which is this
    # repository's convention and exempt by construction, and shipped. Considered and rejected:
    #   - lowering the carve-out to 8: at 8 characters the "it is an address, not a word" argument
    #     stops holding. A three-letter name needs only five hex neighbours to disappear, and the
    #     gate is a privacy control: a weakening that buys convenience is the wrong trade, and one
    #     nobody would notice, because a false NEGATIVE prints nothing. MEASURED on this
    #     repository, 2026-09-28: over 1614 scanned text files, 1013 alphabetic candidate tokens
    #     sit inside an 8-11 hex run and are examined today; a carve-out at 8 would stop examining
    #     all 1013. That is the cost, and it buys the author nothing a full digest does not.
    #   - exempting a truncated digest next to a digest-ish context word: that makes the exemption
    #     depend on prose the author controls, i.e. an author who writes "sha256" gets a carve-out
    #     an author who does not write it never sees. A privacy carve-out steered by an adjacent
    #     word is a carve-out anybody can request by typing the word.
    # So detection is UNCHANGED and the inconvenience is answered where it is met: a block whose
    # token sits inside a short hex run carries the convention in its message (see below).
    # The pattern is used for the HINT ONLY and never to skip a finding.
    short_hex_fragment = re.compile(
        r"(?<![0-9A-Za-z])(?=[0-9A-Fa-f]*[0-9])[0-9A-Fa-f]{8,11}(?![0-9A-Za-z])"
    )
    uuid_identifier = re.compile(
        r"(?<![0-9A-Za-z])[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}"
        r"-[0-9A-Fa-f]{12}(?![0-9A-Za-z])"
    )
    TRUNCATED_DIGEST_HINT = (
        " If this is a truncated digest or short commit SHA, write the full 64-hex digest: "
        "the repository's convention, exempt by construction (a 12+ hex run is read as a "
        "content address). The threshold is deliberately not lowered for abbreviations."
    )
    # A fourth token is exact-only in the private set above, and deliberately so: it is also
    # an ordinary Italian word, and `test_common_lowercase_homonym_does_not_block` pins that.
    # Inside a FILESYSTEM PATH it cannot be that word, so its casefolded digest is consulted
    # there and nowhere else. The path rule is root-anchored (Mirror v2 § 1.6, 2026-08-26),
    # not separator-anchored: the first shipped predicate — "preceded by a slash, followed by
    # a terminator" — blocked the Italian superlative pair `minimo/<token>` (F-1) and, in
    # this whole-file scanner, missed a path that ends a LINE (F-2). Both close structurally
    # once the rule starts from a closed set of path roots and reads the run that follows:
    # a slash-pair has no root, so no special case is written for it. The run ends at
    # whitespace, a quote, or list punctuation (`,` `;` `|` and brackets) — the characters
    # that separate CELLS and never sit inside a segment of a machine path — so a table row
    # or a CSV field holding a path and then the homonym is two runs, not one. A sentence
    # period, markdown bold or a colon stays INSIDE the run and is harmless: only alphabetic
    # sub-runs are hashed, and the token precedes the punctuation.
    path_casefold_identifier_digests = frozenset({
        "f805bcb3efc982ec60744b3cc23f11ed1a4a0c4b783f345c1dc64ebab616da91",
    })
    path_digests = casefold_identifier_digests | path_casefold_identifier_digests
    path_root = re.compile(
        r"(?<![A-Za-z0-9_.~-])(?:/Users/|/home/|/var/folders/|~/)"
        r"|(?<![A-Za-z0-9])[A-Za-z]:\\Users\\"
    )
    path_run = re.compile(r"[^\s\"'`,;|()\[\]<>]+")
    path_word = re.compile(r"[A-Za-z]{3,}")
    # Harvested bibliographic metadata: a published author may share a given name with a
    # private identifier, and a digest scanner cannot tell them apart. The one structural
    # context that says "this is a PubMed author, not the private individual" is the
    # `fore_name` / `last_name` field of a record in a harvested corpus seed. There the match
    # is REPORTED — as REVIEW, never silently — under its own code, so a reader sees it and
    # the file is not blocked for carrying public bibliography. Option C of the Mirror
    # decision packet (names and institutions permitted, contact fields restricted) is what
    # the operator chose on 2026-09-07, when affiliation e-mails were redacted from the seed.
    corpus_seed = re.compile(r"(?:^|/)registries/corpus_seed_pubmed_[0-9]{8}\.jsonl$")
    bibliographic_name_field = re.compile(r"\"(?:fore_name|last_name)\": \"$")
    email_address = re.compile(
        r"(?i)(?<![A-Z0-9._%+-])"
        r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}"
        r"(?![A-Z0-9_%+-])"
    )
    private_key = re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")
    token_patterns = [
        ("OPENAI_KEY", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
        ("GITHUB_TOKEN", re.compile(r"\b(?:ghp|github_pat)_[A-Za-z0-9_]{20,}\b")),
        ("AWS_KEY", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
        (
            "PASSWORD_ASSIGNMENT",
            re.compile(r"(?i)\b(?:password|passwd|pwd)\s*[:=]\s*[\"']?[^ \n\"']{8,}"),
        ),
    ]

    public_taint = re.compile(
        r"(?im)^\s*(?:source_scope|provenance)\s*:\s*(?:PRIVATE|MIXED)\b"
    )

    # The digest membership test runs FIRST and is cached per distinct word. Both tests below
    # only ever skip a word, so their order cannot change a finding — but the digest-interior
    # test is a scan over every hex span in the file, and running it for each of ~4M words
    # before asking whether the word is sensitive at all cost ~45 s of a ~70 s gate
    # (measured 2026-09-24). Almost no word is sensitive, so the span scan now runs only for
    # the rare word that would otherwise become a finding.
    @functools.lru_cache(maxsize=None)
    def is_sensitive(word: str) -> bool:
        return (
            hashlib.sha256(word.encode()).hexdigest() in private_identifier_digests
            or hashlib.sha256(word.casefold().encode()).hexdigest()
            in casefold_identifier_digests
        )

    # 🔴 SPEED ONLY (HE, 2026-11-25): a search is skipped for a file that cannot match it. Every guard below names, for
    # EVERY alternative of the pattern it guards, a literal that any match must contain. The guards are in force only
    # while this function and its patterns are the ones they were written for (`GUARDS_WRITTEN_FOR`): after ANY change
    # everything is searched in full until the guards have been re-read and the digest updated, which
    # `test_search_guards_are_in_force` asks for. `test_every_alternative_behind_a_search_guard_is_still_reached`
    # plants one positive per alternative. The guards read the lowercased text, which says the same as `(?i)` for ASCII
    # letters except for three non-ASCII characters (İ ı ſ): a file holding any of them is searched in full. (The
    # fourth such character, the Kelvin sign, lowercases to k and needs nothing.)
    guarding = scan_source_digest() == GUARDS_WRITTEN_FOR
    unusual_case = ("\u0130", "\u0131", "\u017f")
    letter_runs = re.compile(r"[A-Za-z]{3,}")
    harmless: set[str] = set()             # words already hashed and found not sensitive

    for path in iter_privacy_files(root):
        if not in_scope(root, path):
            continue
        text = read_text(path)
        rel = str(path.relative_to(root))
        if rel in GATE_INTERNAL_FILES:
            continue
        lowered = text.lower()
        search_all = not guarding or any(char in text for char in unusual_case)

        def may(*literals: str) -> bool:               # for a case-insensitive pattern
            return search_all or any(literal in lowered for literal in literals)

        def has(*literals: str) -> bool:               # for a case-sensitive one
            return search_all or any(literal in text for literal in literals)

        # an identifier is a whole run of 3 to 24 letters: with none of them sensitive, the loop below finds nothing
        new_words = set(letter_runs.findall(text)) - harmless
        sensitive = {word for word in new_words if len(word) <= 24 and is_sensitive(word)}
        harmless.update(new_words - sensitive)
        if sensitive or not guarding:
            digest_spans = [m.span() for m in hex_run.finditer(text)]
            digest_spans += [m.span() for m in hex_fragment.finditer(text)]
            # Not added to `digest_spans`: these spans change no verdict, only a message.
            short_spans = [m.span() for m in short_hex_fragment.finditer(text)]
            identifiers = identifier_token.finditer(text)
        else:
            digest_spans, short_spans, identifiers = [], [], ()
        uuid_spans: list[tuple[int, int]] | None = None
        for match in identifiers:
            if not is_sensitive(match.group(0)):
                continue
            if any(start <= match.start() and match.end() <= end
                   for start, end in digest_spans):
                continue
            # A canonical UUID (8-4-4-4-12 hex, at least one digit) is a record identifier, not
            # prose. Its 8- and 4-hex groups are below the 12-hex carve-out, so the one private
            # token made only of hex letters read as a name inside DailyMed set-ids and
            # Signature Commons entity ids (measured on history, IT8: 15 findings, 6 blobs,
            # every one inside a UUID). Only a match CONTAINED in the UUID is skipped: a token
            # beside a UUID (space, hyphen, comma) or glued to it is outside the span and
            # still blocks. Computed lazily, once per file, only for a sensitive word.
            if uuid_spans is None:
                uuid_spans = [m.span() for m in uuid_identifier.finditer(text)
                              if any(ch.isdigit() for ch in m.group(0))]
            if any(start <= match.start() and match.end() <= end
                   for start, end in uuid_spans):
                continue
            if (
                corpus_seed.search(rel)
                and text[match.end():match.end() + 1] == '"'
                and bibliographic_name_field.search(text[max(0, match.start() - 14):match.start()])
            ):
                findings.append(
                    Finding(
                        "REVIEW",
                        "PUBLIC_BIBLIOGRAPHIC_AUTHOR",
                        rel,
                        line_number(text, match.start()),
                        "A published author's name field in a harvested corpus seed matches "
                        "a private identifier digest. Not blocked; confirm it is the author.",
                    )
                )
                continue
            hint = (TRUNCATED_DIGEST_HINT
                    if any(start <= match.start() and match.end() <= end
                           for start, end in short_spans) else "")
            findings.append(
                Finding(
                    "BLOCK",
                    "DIRECT_IDENTIFIER",
                    rel,
                    line_number(text, match.start()),
                    "Legacy personal identifier remains in public material." + hint,
                )
            )
        for root_match in path_root.finditer(text) if has("Users", "/home/", "/var/folders/", "~/") else ():
            run = path_run.match(text, root_match.start())
            if run is None:
                continue
            for word in path_word.finditer(run.group(0)):
                folded = hashlib.sha256(word.group(0).casefold().encode()).hexdigest()
                if folded not in path_digests:
                    continue
                findings.append(
                    Finding(
                        "BLOCK",
                        "DIRECT_IDENTIFIER",
                        rel,
                        line_number(text, run.start() + word.start()),
                        "Personal identifier inside a machine-local path in public material.",
                    )
                )
        for match in email_address.finditer(text) if has("@") else ():
            address = match.group(0).lower()
            if (
                address in PLACEHOLDER_TOKENS
                or address.endswith("@example.invalid")
                or address.endswith("@example.test")
            ):
                continue
            findings.append(
                Finding(
                    "BLOCK",
                    "EMAIL_ADDRESS",
                    rel,
                    line_number(text, match.start()),
                    "A non-placeholder email address remains in public material.",
                )
            )
        heard, quoted = set_aside_quoted_words(text)        # the same length, so every offset still holds
        as_written = both_vocabularies(heard, rel, may, has, search_all, functools.partial(line_number, text))
        findings.extend(finding for _, finding in as_written)
        near = [start for start in quoted
                if any(allele.search(text, max(0, start - DESCRIBED_REACH), start + DESCRIBED_REACH) for allele in (VARIANT_A, VARIANT_B))]
        if near:
            findings.append(Finding("REVIEW", "QUOTED_PARENT_WORD_NEAR_ALLELE", rel, line_number(text, near[0]),
                                    "A quoted word-list parent word stands beside a reference allele. Not blocked."))
        plain, here, there = plain_copy(heard, rel)
        if plain != heard:
            plain_lowered = plain.lower()
            plain_all = not guarding or any(char in plain for char in unusual_case)

            def line_in_file(offset: int) -> int:
                at = bisect.bisect_right(here, offset) - 1
                return line_number(text, there[at] + offset - here[at])

            seen = {(finding.code, finding.line) for _, finding in as_written}
            for offset, item in both_vocabularies(
                    plain, rel,
                    lambda *literals: plain_all or any(literal in plain_lowered for literal in literals),
                    lambda *literals: plain_all or any(literal in plain for literal in literals),
                    plain_all, line_in_file):
                if (item.code, item.line) in seen:
                    continue
                # what only the copy shows is judged like an added word form: REVIEW with a study and no reference allele
                if item.severity == "BLOCK":
                    item = new_form_finding(plain, rel, offset, item, "with the encodings undone")
                findings.append(item)
        if has(*VARIANT_A_DIGITS, "1057"):
            if plain == heard:
                read, line_there = text, functools.partial(line_number, text)
            else:
                read, line_there = plain, line_in_file
            findings.extend(described_individuals(read, rel, line_there))
            findings.extend(listed_only(read, rel, line_there))
        if has("PRIVATE KEY-----"):
            add_matches(
                findings, root, path, text, "PRIVATE_KEY",
                private_key, "Private key material detected.",
            )
        if may("source_scope", "provenance"):
            add_matches(
                findings, root, path, text, "NON_PUBLIC_PROVENANCE",
                public_taint, "Explicit PRIVATE/MIXED provenance is not publishable.",
            )

        is_placeholder_file = any(token in lowered for token in PLACEHOLDER_TOKENS)
        token_possible = {
            "OPENAI_KEY": has("sk-"),
            "GITHUB_TOKEN": has("ghp_", "github_pat_"),
            "AWS_KEY": has("AKIA"),
            "PASSWORD_ASSIGNMENT": may("passw", "pwd"),
        }
        for code, pattern in token_patterns:
            for match in pattern.finditer(text) if token_possible.get(code, True) else ():
                matched = match.group(0).lower()
                if is_placeholder_file and any(
                    token in matched for token in PLACEHOLDER_TOKENS
                ):
                    continue
                findings.append(
                    Finding(
                        "BLOCK", code, rel, line_number(text, match.start()),
                        "Potential secret or credential detected.",
                    )
                )



# bound here, not by name at call time: a test that wraps the scan must not read as a changed scan
SCAN_PARTS = (scan_privacy_and_secrets, linkage_findings, new_form_finding, holds_a_new_form, record_blocks, semantic_blocks,
              both_vocabularies, plain_copy, described_individuals, alleles_beside, names_a_person, set_aside_quoted_words, listed_only)


def scan_links(root: Path, findings: list[Finding]) -> None:
    markdown_link = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    wikilink = re.compile(r"\[\[([^\]#|]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
    by_name: dict[str, list[Path]] = {}

    def fill_names() -> None:
        for file_path in iter_files(root):
            by_name.setdefault(file_path.name, []).append(file_path)
            by_name.setdefault(file_path.stem, []).append(file_path)
        for directory in walk_publishable(root):
            if directory.is_dir():
                by_name.setdefault(directory.name, []).append(directory)

    if ONLY_PATHS is None:
        fill_names()            # the full gate builds the name index up front, as before
    names_filled = ONLY_PATHS is None

    for path in iter_text_files(root):
        if path.suffix.lower() != ".md" or not in_scope(root, path):
            continue
        text = read_text(path)
        rel = str(path.relative_to(root))
        for match in markdown_link.finditer(text):
            target = match.group(1).strip()
            if (
                not target
                or target.startswith(("#", "http://", "https://", "mailto:"))
                or "://" in target
            ):
                continue
            clean = target.split("#", 1)[0].split("?", 1)[0]
            if clean in MARKDOWN_LINK_EXAMPLES:
                continue
            resolved = (path.parent / clean).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                findings.append(
                    Finding(
                        "BLOCK", "LINK_ESCAPES_REPO", rel,
                        line_number(text, match.start()),
                        f"Relative link escapes repository: {target}",
                    )
                )
                continue
            if not resolved.exists():
                findings.append(
                    Finding(
                        "BLOCK", "BROKEN_MARKDOWN_LINK", rel,
                        line_number(text, match.start()),
                        f"Missing relative-link target: {target}",
                    )
                )

        for match in wikilink.finditer(text):
            target = match.group(1).strip()
            if target in WIKILINK_EXAMPLES:
                continue
            name = Path(target).name
            candidates = {name, f"{name}.md"}
            if not names_filled:    # a pre-check builds the whole-tree name index only when a wikilink needs it
                fill_names()
                names_filled = True
            if not any(candidate in by_name for candidate in candidates):
                findings.append(
                    Finding(
                        "BLOCK", "BROKEN_WIKILINK", rel,
                        line_number(text, match.start()),
                        f"Missing wikilink target: {target}",
                    )
                )


def declared_data_patterns(data_sources_text: str) -> list[str]:
    patterns: list[str] = []
    for match in re.finditer(r"`((?:analysis/data|eval/data)/[^`]+)`", data_sources_text):
        patterns.append(match.group(1))
    return patterns


def provenance_scopes(relative: str) -> list[str]:
    """Return DATA_SOURCES-style paths for a repository-relative asset."""
    path = Path(relative)
    candidates = [relative]
    parts = path.parts
    if len(parts) >= 4 and parts[0] == "disease-models":
        candidates.append(Path(*parts[2:]).as_posix())
    if len(parts) >= 3 and parts[0] == "framework":
        candidates.append(Path(*parts[1:]).as_posix())
    return candidates


def scan_provenance(root: Path, findings: list[Finding]) -> None:
    required = [
        root / "DATA_SOURCES.md",
        root / "THIRD_PARTY_NOTICES.md",
        root / "_external_repos" / "MANIFEST.md",
    ]
    for path in required:
        if not path.exists():
            findings.append(
                Finding(
                    "BLOCK", "MISSING_PROVENANCE_FILE",
                    str(path.relative_to(root)), 1,
                    "Required provenance/licensing manifest is missing.",
                )
            )

    data_sources = root / "DATA_SOURCES.md"
    if not data_sources.exists():
        return
    text = read_text(data_sources)
    for marker in ("TBD", "VERIFY BEFORE RELEASE", "UNKNOWN LICENSE"):
        for match in re.finditer(re.escape(marker), text, flags=re.IGNORECASE):
            findings.append(
                Finding(
                    "BLOCK", "UNRESOLVED_PROVENANCE", "DATA_SOURCES.md",
                    line_number(text, match.start()),
                    f"Unresolved provenance marker: {marker}",
                )
            )

    patterns = declared_data_patterns(text)
    for path in iter_files(root):
        rel = str(path.relative_to(root))
        scopes = provenance_scopes(rel)
        if not any(
            scope.startswith(("analysis/data/", "eval/data/"))
            for scope in scopes
        ):
            continue
        if not any(
            fnmatch.fnmatch(scope, pattern)
            for scope in scopes
            for pattern in patterns
        ):
            findings.append(
                Finding(
                    "BLOCK", "UNDECLARED_DATA_ASSET", rel, 1,
                    "Data asset is not covered by DATA_SOURCES.md.",
                )
            )


NO_PATIENT_CLAIM = re.compile(
    r"(?i)(?:no (?:real )?patient (?:is )?referenced|"
    r"contains no patient(?:'s)? clinical record)"
)
PATIENT_MARKERS = re.compile(
    r"(?i)(?:(?<![A-Za-z0-9])(?-i:NG)[-\d]{5,}(?![-\dA-Za-z])|allele materno|allele paterno|"
    r"maternal\s+c\.1057-2A>G|paternal\s+(?:Q230P|p\.Gln230Pro)|"
    r"the proband.{0,200}(?:folinato|folinate|mg/kg|patient cells))",
    flags=re.DOTALL,
)
# What each alternative of PATIENT_MARKERS begins with (the first one, `NG`, is case-sensitive). None of these four holds an
# i, k or s, the only ASCII letters that `(?i)` also matches outside ASCII, so `lower()` finds every place the pattern can start.
MARKER_STARTS = ("allele ", "maternal", "paternal", "the proband")
MARKER_SEAM = 1000      # characters of the previous files kept in front of the next one: a match may cross a file boundary


def has_patient_marker(text: str, start: int = 0) -> bool:
    """Whether `PATIENT_MARKERS.search(text, start)` finds anything, tried only where an alternative can begin.

    One search over every text of the repository joined took 120 s of the 151 s of the README check, which was the
    longest path of the whole gate (2026-12-07).
    """
    lowered = text.lower()
    if len(lowered) != len(text):          # U+0130 lowers to two characters: positions would shift
        return PATIENT_MARKERS.search(text, start) is not None
    for needle, haystack in (("NG", text), *((word, lowered) for word in MARKER_STARTS)):
        at = haystack.find(needle, start)
        while at >= 0:
            if PATIENT_MARKERS.match(text, at):
                return True
            at = haystack.find(needle, at + 1)
    return False


def claim_and_markers(texts: Iterable[str]) -> bool:
    """True when the texts, read as one joined by newlines, hold both a no-patient claim and a case-linkage marker."""
    claimed = marked = False
    seam = None
    for text in texts:
        claimed = claimed or NO_PATIENT_CLAIM.search(text) is not None     # literal spaces only: it cannot cross a boundary
        if not marked:
            window = text if seam is None else f"{seam}\n{text}"
            # a cut seam keeps one extra character that is only looked behind, never started from
            marked = has_patient_marker(window, 1 if seam is not None and len(seam) > MARKER_SEAM else 0)
            seam = window[-(MARKER_SEAM + 1):]
        if claimed and marked:
            return True
    return False


def scan_readme_consistency(root: Path, findings: list[Finding]) -> None:
    readme = root / "README.md"
    if not readme.exists():
        findings.append(
            Finding("BLOCK", "MISSING_README", "README.md", 1, "README.md is missing.")
        )
        return
    text = read_text(readme)
    lower = text.lower()
    # Through the shared walker: a nested checkout would otherwise double this count and
    # make an overclaim check pass on code that is not part of this repository at all.
    python_files = [path for path in iter_files(root) if path.suffix == ".py"]

    if "full machine" in lower and len(python_files) <= 1:
        findings.append(
            Finding(
                "BLOCK", "README_CAPABILITY_OVERCLAIM", "README.md",
                line_number(lower, lower.index("full machine")),
                "README claims a full machine but ships no operational implementation.",
            )
        )
    if "sponsored by" in lower and not (root / "SPONSORSHIP.md").exists():
        findings.append(
            Finding(
                "BLOCK", "UNVERIFIED_SPONSORSHIP", "README.md",
                line_number(lower, lower.index("sponsored by")),
                "Sponsorship claim requires a committed SPONSORSHIP.md attestation.",
            )
        )

    # One text at a time: joined, they were a string of 331 million characters.
    internal = {str(root / name) for name in GATE_INTERNAL_FILES}
    if claim_and_markers(read_text(path) for path in iter_text_files(root) if str(path) not in internal):
        findings.append(
            Finding(
                "BLOCK", "README_PRIVACY_CONTRADICTION", "README.md", 1,
                "Repository claims no patient is referenced, but case-linkage markers remain.",
            )
        )

    required_ci = root / ".github" / "workflows" / "public-release-gate.yml"
    if not required_ci.exists():
        findings.append(
            Finding(
                "BLOCK", "MISSING_RELEASE_CI",
                ".github/workflows/public-release-gate.yml", 1,
                "Release-gate CI workflow is missing.",
            )
        )


def run_clean_clone(root: Path, findings: list[Finding], report_json: str | None) -> None:
    git_dir = root / ".git"
    if not git_dir.exists():
        findings.append(
            Finding(
                "BLOCK", "NOT_A_GIT_CLONE", ".", 1,
                "Clean-clone execution requires a Git repository.",
            )
        )
        return
    status = subprocess.run(
        ["git", "-C", str(root), "status", "--porcelain"],
        check=False, capture_output=True, text=True,
    )
    if status.returncode != 0:
        findings.append(
            Finding("BLOCK", "GIT_STATUS_FAILED", ".", 1, status.stderr.strip())
        )
        return
    if status.stdout.strip():
        findings.append(
            Finding(
                "BLOCK", "DIRTY_RELEASE_TREE", ".", 1,
                "Final release review must run from a clean committed tree.",
            )
        )
        return

    with tempfile.TemporaryDirectory(prefix="legend-public-gate-") as temp_dir:
        archive = Path(temp_dir) / "repo.tar"
        clone = Path(temp_dir) / "clone"
        clone.mkdir()
        with archive.open("wb") as handle:
            proc = subprocess.run(
                ["git", "-C", str(root), "archive", "HEAD"],
                check=False, stdout=handle, stderr=subprocess.PIPE,
            )
        if proc.returncode != 0:
            findings.append(
                Finding(
                    "BLOCK", "GIT_ARCHIVE_FAILED", ".", 1,
                    proc.stderr.decode("utf-8", errors="replace").strip(),
                )
            )
            return
        with tarfile.open(archive) as tar:
            # git archive contains repository-relative members only. Validate
            # again for compatibility with Python versions predating filter=.
            for member in tar.getmembers():
                destination = (clone / member.name).resolve()
                try:
                    destination.relative_to(clone.resolve())
                except ValueError as exc:
                    raise RuntimeError(
                        f"Unsafe path in git archive: {member.name}"
                    ) from exc
            tar.extractall(clone)
        gate = clone / "scripts" / "public_release_gate.py"
        command = [
            sys.executable, str(gate), "--root", str(clone),
            "--mode", "clone", "--skip-clean-clone",
        ]
        if report_json:
            command.extend(["--report-json", str(Path(temp_dir) / "clone-report.json")])
        proc = subprocess.run(command, check=False, capture_output=True, text=True)
        if proc.returncode != 0:
            findings.append(
                Finding(
                    "BLOCK", "CLEAN_CLONE_GATE_FAILED", ".", 1,
                    "Gate failed in clean archive:\n" + proc.stdout[-3000:],
                )
            )


# ---------------------------------------------------------------------------------------------
# No dose or drug concentration figure in what the Pages publication prints (ADV decision 2026-12-06, ADV-568 and
# ADV-570). REVIEW only, never BLOCK: ADV decides after a week of counts. Endogenous levels were kept on purpose and are
# listed too. A molar word without a figure is allowed by the same decision, so `CONCENTRATION_WORD` is not reported
# here; the one-off scans of ADV-568 use both patterns.
_AMOUNT = r"\b\d[\d.,]*(?:\s?[–-]\s?\d[\d.,]*)?"
_COUNTED = r"(?i:one|two|three|four|five|six|seven|eight|nine|ten|twenty|thirty|fifty|hundred|due|tre|quattro|cinque|sei|sette|otto|nove|dieci|venti|trenta|cinquanta|cento)"
_SYMBOL_UNIT = (r"(?:(?:µ|μ|u|n|m|p)?M|(?:µ|μ|u|n|m|p|f)mol(?:/(?:[lL]|kg))?|mol/(?:[lL]|kg)|"
                r"(?:µ|μ|u|n|m|p|mc)?g/(?:m[lL]|d[lL]|[lL]|kg|chilo)|(?:m|µ|μ|mc)g)\b")
_WORD_UNIT = r"(?i:(?:micro|nano|milli|pico)?(?:molar[ei]?|moles?|grams?|gramm[oi]))\b"
CONCENTRATION_FIGURE = re.compile(
    rf"{_AMOUNT}\s?(?:{_SYMBOL_UNIT}|{_WORD_UNIT})"
    rf"|\b{_COUNTED}[\s-](?:{_SYMBOL_UNIT}|{_WORD_UNIT})"
    rf"|{_AMOUNT}\s?(?:%|(?i:percent\b|per cent\b|per cento\b))\s?"
    r"(?i:\(?[wv]/[wv]\)?|(?:solutions?|soluzione|DMSO|saline|emulsion|ointment|cream|gel)\b)"
)
CONCENTRATION_WORD = re.compile(
    r"(?i:\b(?:(?:low|sub|high)-?)?(?:micro|nano|milli|pico)molar[ei]?\b|µM-type|\bpIC\s?50\b|\bpEC\s?50\b|\bpKi\b)"
)
# 2026-12-17 (ADV, after IT's DRUG-EXPOSURE-FIGURES cleanup): the generated view pages carry research prose that can state a dose,
# a regimen or a drug plasma/serum/brain level. CONCENTRATION_FIGURE above counts every figure and so reads 200 in-vitro potencies;
# this class names only the two things the repository rule forbids and leaves out in-vitro potency, assay conditions, endogenous
# values and typographically quoted source text. REVIEW only, like the class above.
_FIGURE = r"\d[\d.,]*(?:\s?(?:–|-|to)\s?\d[\d.,]*)?"
_MASS = r"(?:µ|μ|u|m|n|mc)?g"
_LEVEL_UNIT = (r"(?:(?:µ|μ|u|n|m|p)M\b|(?:µ|μ|u|n|m|p|mc)?g/(?:m[lL]|d[lL]|[lL])\b|mEq/[lL]\b|(?:µ|μ|u|n|m|p)?mol(?:/[lL])?\b|"
               r"(?i:micromolar|nanomolar|millimolar))")
DRUG_DOSE = re.compile(
    rf"(?i:{_FIGURE}\s?{_MASS}\s?/\s?kg\b|{_FIGURE}\s?{_MASS}\s?(?:/|per\s)\s?(?:day|dose)\b|{_FIGURE}\s?{_MASS}\s?(?:once |twice )?daily\b|"
    rf"{_FIGURE}\s?{_MASS}\s+(?:i\.v\.|i\.p\.|p\.o\.|s\.c\.|intravenous(?:ly)?|intraperitoneal(?:ly)?|orally))")
DRUG_LEVEL = re.compile(
    rf"(?i:\b(?:plasma|serum|cmax|total brain|free brain|brain concentration|csf|blood level|trough)\b)[^.;\n]{{0,70}}?{_FIGURE}\s?{_LEVEL_UNIT}")
_NOT_A_LEVEL = re.compile(r"(?i)IC\s?50|EC\s?50|AC50|\bKi\b|potenc|in[- ]vitro|assay|applied|lactate|homocysteine|methylglyoxal|acetoacetate|endogenous")
_QUOTED = re.compile(r"“[^”\n]{0,600}”|«[^»\n]{0,600}»")


def drug_exposure_hits(text: str) -> list[tuple[int, str]]:
    """(offset, matched text) of a dose or regimen figure, or a drug plasma/serum/brain level figure, outside typographic quotes."""
    quoted = [match.span() for match in _QUOTED.finditer(text)]
    hits = []
    for rx, guarded in ((DRUG_DOSE, False), (DRUG_LEVEL, True)):
        for match in rx.finditer(text):
            if any(low <= match.start() < high for low, high in quoted):
                continue
            if guarded and _NOT_A_LEVEL.search(match.group(0)):
                continue
            hits.append((match.start(), match.group(0)))
    return sorted(hits)


PUBLIC_DATA_DIR = "disease-models/wwox/research/drug_repurposing"
ANALYSES_RENDERER = "framework/scripts/repurposing_compound_analyses.py"


def visible_text(markup: str) -> str:
    """The text of a page without its tags, line numbers kept (drawing data in attributes is not text)."""
    return re.sub(r"<[^>]*>", lambda tag: "\n" * tag.group(0).count("\n") or " ", markup)


def scan_public_concentrations(root: Path, findings: list[Finding]) -> None:
    """The committed Pages package, the sources of its report PDFs and the Compound Analyses section as it is built.

    A surface that cannot be read is said so as REVIEW: this check never blocks and never passes in silence."""
    data = root / PUBLIC_DATA_DIR

    def report(rel: str, line: int, text: str, where: str = "") -> None:
        count = len(CONCENTRATION_FIGURE.findall(text))
        if count:
            findings.append(Finding(
                "REVIEW", "CONCENTRATION_FIGURE", rel, line,
                f"{count} dose or concentration figure(s) in published text{where}. Not blocked; keep only an endogenous level."))

    def incomplete(rel: str, exc: Exception) -> None:
        findings.append(Finding("REVIEW", "CONCENTRATION_CHECK_INCOMPLETE", rel, 0,
                                f"This published surface was not checked for concentration figures ({type(exc).__name__})."))

    files = [path for path in sorted((data / "view/shareable_package").rglob("*"))
             if path.is_file() and path.suffix.lower() in {".html", ".md", ".json", ".txt"}]
    files += sorted((data / "view/research_reports").glob("*.json"))
    for path in files:
        if not in_scope(root, path):
            continue
        rel = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            incomplete(rel, exc)
            continue
        if path.suffix.lower() == ".html":
            text = visible_text(text)
        for number, line in enumerate(text.split("\n"), 1):
            report(rel, number, line)

    for path in sorted((data / "view").glob("index*.html")):
        if not in_scope(root, path):
            continue
        rel = path.relative_to(root).as_posix()
        try:
            text = visible_text(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError) as exc:
            incomplete(rel, exc)
            continue
        hits = drug_exposure_hits(text)
        if hits:
            lines = list(dict.fromkeys(text.count("\n", 0, start) + 1 for start, _ in hits))
            more = f" Also line(s) {', '.join(map(str, lines[1:]))}." if len(lines) > 1 else ""
            findings.append(Finding(
                "REVIEW", "DRUG_DOSE_OR_LEVEL_FIGURE", rel, lines[0],
                f"{len(hits)} dose, regimen or drug plasma/brain-level figure(s) in a generated page, first: {hits[0][1]!r}. "
                "Not blocked; use qualitative wording (in-vitro potency, endogenous values and quoted source text are not counted)." + more))

    register = data / "continuous_compounds/README.md"
    renderer = root / ANALYSES_RENDERER
    if not (register.is_file() and renderer.is_file() and in_scope(root, register)):
        return
    rel = register.relative_to(root).as_posix()
    try:                        # compiled from source: a check leaves no bytecode in the tree it checks
        module: dict = {"__name__": "gate_compound_analyses", "__file__": str(renderer)}
        exec(compile(renderer.read_text(encoding="utf-8"), str(renderer), "exec"), module)
        section = module["render"](data, set())
    except Exception as exc:    # a renderer that fails is said, not hidden, and does not block
        incomplete(rel, exc)
        return
    card = re.compile(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', re.S)
    for match in card.finditer(section):
        report(rel, 0, visible_text(match.group(0)), f" on the card {match.group(1)}")
    report(rel, 0, visible_text(card.sub(" ", section)), " outside the cards of the Compound Analyses section")


def deduplicate(findings: list[Finding]) -> list[Finding]:
    unique: dict[tuple[str, str, str, int, str], Finding] = {}
    for finding in findings:
        key = (
            finding.severity, finding.code, finding.path,
            finding.line, finding.message,
        )
        unique[key] = finding
    return sorted(unique.values(), key=lambda f: (f.path, f.line, f.code))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Repository root")
    parser.add_argument(
        "--mode", choices=("staging", "release", "clone"), default="staging"
    )
    parser.add_argument("--report-json", help="Write machine-readable report")
    parser.add_argument("--skip-clean-clone", action="store_true")
    parser.add_argument(
        "--paths", nargs="+", metavar="FILE",
        help=("PRE-CHECK, not the gate: run only the per-file content scans (privacy and case "
              "linkage, secrets, local markdown links) on these repository-relative files"))
    parser.add_argument(
        "--cache", action="store_true",
        help=("OPT-IN, off by default: reuse the stored result of the per-file privacy scan for files whose bytes and the "
              "gate script are unchanged (also LEGEND_GATE_CACHE=1). The link, README and provenance scans always run in full."))
    parser.add_argument(
        "--no-cache", action="store_true",
        help="Never read or write the privacy cache, whatever LEGEND_GATE_CACHE says: exactly today's behaviour")
    parser.add_argument(
        "--cache-verify", action="store_true",
        help=("Audit: scan every file in full, compare with the stored result, exit 3 (CACHE_MISMATCH) on any difference, "
              "then rewrite the cache from the fresh scan"))
    parser.add_argument(
        "--changed-since", metavar="REF",
        help=("PRE-CHECK, not the gate: the same per-file scans on the files changed since REF "
              "(git diff REF, plus untracked files not ignored)"))
    return parser.parse_args()


def documented_commands_precheck(root: Path) -> tuple[str, list[str]]:
    """ADV-060, pre-check only: the cheap half of `scripts/test_documented_commands.py` (do the Python paths that documents name exist), over the
    whole documented surface, about five seconds. Its slow half (running `--help` of every documented command) is not run. The gate does not call this."""
    path = root / "scripts" / "test_documented_commands.py"
    if not path.is_file():
        return "not run (scripts/test_documented_commands.py is absent in this root)", []
    try:
        spec = importlib.util.spec_from_file_location("documented_commands_precheck", path)
        module = importlib.util.module_from_spec(spec)
        sys.modules["documented_commands_precheck"] = module
        spec.loader.exec_module(module)
        missing = module.missing_documented_commands()
    except Exception as exc:   # a scan that could not run is said so; it is never read as a pass
        return f"not run ({type(exc).__name__}: {str(exc)[:160]})", []
    return ("PASS" if not missing else f"FAIL: {len(missing)} documented Python path(s) do not exist"), list(missing)


def changed_since(root: Path, ref: str) -> list[str]:
    """Repository-relative paths changed since `ref` in the working tree, plus untracked files."""
    def git(*cmd: str) -> list[str]:
        done = subprocess.run(["git", "-C", str(root), *cmd], capture_output=True, text=True)
        if done.returncode != 0:
            raise RuntimeError(f"git {' '.join(cmd)}: {done.stderr.strip()[:200]}")
        return [line for line in done.stdout.splitlines() if line.strip()]
    return sorted(set(git("diff", "--name-only", "--diff-filter=ACMR", ref))
                  | set(git("ls-files", "--others", "--exclude-standard")))


SERIAL_SIDE_SCANS_ENV = "LEGEND_GATE_SERIAL"


def _die_with_parent(parent: int) -> None:
    """Linux: the second scan process is killed if the gate is (safe_push kills the gate alone on a refusal). Elsewhere it ends by itself."""
    try:
        import ctypes
        ctypes.CDLL(None).prctl(1, 9)      # PR_SET_PDEATHSIG, SIGKILL
    except (ImportError, OSError, AttributeError):
        pass
    if os.getppid() != parent:
        os._exit(1)


class SideScans:
    """The cross-file scans in a forked process, beside the privacy scan.

    Fail closed: every way the process can end without a complete result raises in the gate (exit 3). The scans run in
    this process only when asked (LEGEND_GATE_SERIAL=1) or when no second process can be started at all, and the line
    on stderr says which: that serial result is then the one reported.
    """

    def __init__(self, root: Path, scans, tag: str = "GATE_SIDE_SCANS",
                 running: str = f"second process (links, provenance, README, concentrations); {SERIAL_SIDE_SCANS_ENV}=1 runs them in one"):
        self.root, self.scans, self.pid, self.source, self.tag = root, scans, None, None, tag
        if os.environ.get(SERIAL_SIDE_SCANS_ENV) == "1":
            self._say(f"serial ({SERIAL_SIDE_SCANS_ENV}=1)")
            return
        if not hasattr(os, "fork"):
            self._say("serial, FALLBACK (this platform has no fork)")
            return
        sys.stdout.flush()
        sys.stderr.flush()
        read_end, write_end = os.pipe()
        parent = os.getpid()
        try:
            pid = os.fork()
        except OSError as exc:
            os.close(read_end)
            os.close(write_end)
            self._say(f"serial, FALLBACK (no second process: {exc})")
            return
        if pid == 0:
            status = 1
            try:
                os.close(read_end)
                _die_with_parent(parent)
                found: list[Finding] = []
                try:
                    for scan in scans:
                        scan(root, found)
                    payload, status = ["done", [asdict(finding) for finding in found]], 0
                except BaseException as exc:
                    payload = ["error", f"{type(exc).__name__}: {exc}"]
                with os.fdopen(write_end, "wb") as out:
                    out.write(json.dumps(payload).encode("ascii"))
                sys.stdout.flush()
                sys.stderr.flush()
            finally:
                os._exit(status)
        os.close(write_end)
        self.pid, self.source = pid, os.fdopen(read_end, "rb")
        self._say(running)

    def _say(self, words: str) -> None:
        print(f"{self.tag}: {words}", file=sys.stderr, flush=True)    # stderr: the report on stdout is unchanged

    def result(self) -> list[Finding]:
        if self.pid is None:
            found: list[Finding] = []
            for scan in self.scans:
                scan(self.root, found)
            return found
        data = self.source.read()           # to end of file BEFORE waiting: a large result cannot deadlock
        status = os.waitpid(self.pid, 0)[1]
        self.pid = None
        self.source.close()
        if not data:
            raise RuntimeError(f"the second scan process ended (wait status {status}) without a result")
        kind, value = json.loads(data)
        if kind == "error":
            raise RuntimeError(value)
        if kind != "done" or status != 0:
            raise RuntimeError(f"the second scan process ended with wait status {status}")
        return [Finding(**item) for item in value]

    def close(self) -> None:
        """Kill and reap a process whose result was never collected."""
        if self.pid is not None:
            try:
                os.kill(self.pid, 9)
                os.waitpid(self.pid, 0)
            finally:
                self.pid = None
                self.source.close()


# The privacy scan is one loop over independent files (about 20,900 on 2026-12-06, 65 to 106 s on one core, the critical path of every landing), so it is split over processes.
# Its body is not touched: each process runs it over its own share of the file list. Findings are the same set; `deduplicate` orders them by path, line and code, and every tie is within one file, hence one share.
PRIVACY_PROCESSES_MAX = 3


def privacy_processes() -> int:
    if os.environ.get(SERIAL_SIDE_SCANS_ENV) == "1" or not hasattr(os, "fork"):
        return 1
    return max(1, min(PRIVACY_PROCESSES_MAX, (os.cpu_count() or 1) - 1))


def _privacy_share(files: list[Path]):
    def scan(root: Path, found: list[Finding]) -> None:
        global PRIVACY_FILES
        PRIVACY_FILES = files
        try:
            scan_privacy_and_secrets(root, found)
        finally:
            PRIVACY_FILES = None
    return scan


def privacy_shares(files: list[Path], processes: int) -> list[list[Path]]:
    """The files in `processes` shares of about the same bytes: the largest first, each to the lightest share."""
    shares: list[list[Path]] = [[] for _ in range(processes)]
    load = [0] * processes
    for size, path in sorted(((path.stat().st_size, path) for path in files), reverse=True):
        lightest = load.index(min(load))
        shares[lightest].append(path)
        load[lightest] += size + 3000                 # a file costs something however small
    return shares


def scan_privacy_split(root: Path, findings: list[Finding], processes: int) -> None:
    """The privacy scan over `processes` shares: the first here, each other in a forked process that fails closed like the side scans."""
    if processes <= 1:
        scan_privacy_and_secrets(root, findings)
        return
    shares = privacy_shares(list(iter_privacy_files(root)), processes)
    others: list[SideScans] = []
    try:
        for number in range(1, processes):
            others.append(SideScans(root, (_privacy_share(shares[number]),), tag="GATE_PRIVACY_SHARES",
                                    running=f"process {number + 1} of {processes} for the privacy scan; {SERIAL_SIDE_SCANS_ENV}=1 runs it in one"))
        _privacy_share(shares[0])(root, findings)
        for other in others:
            findings.extend(other.result())
    finally:
        for other in others:
            other.close()


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"GATE_ERROR: root is not a directory: {root}", file=sys.stderr)
        return 3

    global ONLY_PATHS
    precheck = bool(args.paths or args.changed_since)
    if precheck:
        try:
            named = list(args.paths or []) + (changed_since(root, args.changed_since) if args.changed_since else [])
        except (RuntimeError, OSError) as exc:
            print(f"GATE_ERROR: {exc}", file=sys.stderr)
            return 3
        ONLY_PATHS = frozenset(Path(p).as_posix().lstrip("./") if not Path(p).is_absolute()
                               else Path(p).resolve().relative_to(root).as_posix() for p in named)

    findings: list[Finding] = []
    side = None
    try:
        if not precheck:
            side = SideScans(root, (scan_links, scan_provenance, scan_readme_consistency, scan_public_concentrations))
        use_cache = not args.no_cache and not precheck and (
            args.cache or args.cache_verify or os.environ.get(CACHE_ENV) == "1")
        if use_cache:
            stats = scan_privacy_cached(root, findings, verify=args.cache_verify)
            print(f"GATE_CACHE: files={stats['files']} hits={stats['hits']} misses={stats['misses']} stored={stats['stored']}",
                  file=sys.stderr)
            if stats["mismatch"]:
                print("GATE_ERROR: CACHE_MISMATCH: the stored privacy result differs from a fresh scan for: "
                      + ", ".join(stats["mismatch"][:20]), file=sys.stderr)
                return 3
        elif precheck:
            scan_privacy_and_secrets(root, findings)
        else:
            scan_privacy_split(root, findings, privacy_processes())
        if precheck:    # tree-level scans and the clean clone belong to the gate, not to the pre-check
            scan_links(root, findings)
            scan_readme_consistency(root, findings)
            scan_public_concentrations(root, findings)
        else:           # same order of findings as one process: privacy, links, provenance, README, concentrations
            findings.extend(side.result())
        if args.mode in {"release", "clone"} and not args.skip_clean_clone:
            run_clean_clone(root, findings, args.report_json)
    except Exception as exc:  # fail closed
        print(f"GATE_ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 3
    finally:
        if side is not None:
            side.close()

    if precheck:
        # tree-level findings that the privacy function also emits (a missing CI workflow, for one) are the gate's business: keep the ones about the named files
        findings = [finding for finding in findings if finding.path in (ONLY_PATHS or ())]
    findings = deduplicate(findings)
    blocks = [finding for finding in findings if finding.severity == "BLOCK"]
    result = {
        "verdict": "BLOCK_PUBLICATION" if blocks else "PASS",
        "mode": args.mode,
        "root": str(root),
        "block_count": len(blocks),
        "findings": [asdict(finding) for finding in findings],
    }
    if args.report_json:
        report_path = Path(args.report_json)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(
            json.dumps(result, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    if precheck:
        result["mode"] = "precheck"
        print(f"PRECHECK_VERDICT: {'BLOCK' if blocks else 'PASS'} (per-file scans only; this is NOT a gate verdict)")
        print(f"FILES NAMED: {len(ONLY_PATHS or ())}; BLOCKS: {len(blocks)}")
        print("NOT CHECKED: provenance coverage, README and repository consistency, the clean clone, "
              "and every file that was not named. Only the full gate (`safe_push.py`) may publish.")
    else:
        print(f"VERDICT: {result['verdict']}")
        print(f"BLOCKS: {len(blocks)}")
    documented_failed = False
    if precheck:
        status, missing = documented_commands_precheck(root)
        print(f"DOCUMENTED_COMMANDS_PRECHECK: {status} (the path half of scripts/test_documented_commands.py over every documented Markdown file; "
              "its --help half is not run)")
        for line in missing[:30]:
            print(f"[BLOCK] DOCUMENTED_COMMAND_MISSING {line}")
        documented_failed = status.startswith("FAIL")
        # ADV-057/HE: a reminder only (no scan, no verdict, no effect on the exit status): a generated surface that a change makes stale is
        # refused later, at the exact tree, by the freshness check; naming it here moves that discovery before the queue.
        print("REMINDER (not run here, no verdict): derived surfaces are not checked by this pre-check; before the queue run "
              "`python3 framework/scripts/candidate_tree_freshness.py --paths <the files you changed>`.")
        if any(str(rel).endswith("fulltext_read_receipts.jsonl") for rel in (ONLY_PATHS or ())):
            # 2026-11-19 (ADV, twice in a day): a receipts landing leaves coverage_report.md and reading_state.md behind the ledger, and CI fails test_coverage_report and test_reading_state.
            print("REMINDER (receipts ledger in this change): coverage_report.md, reading_state.md and batch_queue.md are derived from it; regenerate both on the tip before the queue "
                  "(the freshness command above prints the exact lines), or land with `safe_push.py ... --serialize --regenerate-derived`, which regenerates what is stale under the landing lock; then run `python3 framework/scripts/test_coverage_report.py` and `python3 framework/scripts/test_reading_state.py`.")
    for finding in findings:
        print(
            f"[{finding.severity}] {finding.code} "
            f"{finding.path}:{finding.line} — {finding.message}"
        )
    return 2 if blocks or documented_failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
