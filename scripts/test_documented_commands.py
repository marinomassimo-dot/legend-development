#!/usr/bin/env python3
"""Check that repository-local Python paths documented in Markdown still exist.

This is deliberately independent from the release gate.  It protects a common
losslessness failure mode: prose and examples survive a rewrite while the
executable they promise has disappeared or moved.
"""

from __future__ import annotations

import re
import os
import subprocess
import sys
import unittest
import tempfile
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from public_release_gate import tracked_documents  # noqa: E402


ROOT = Path(__file__).resolve().parents[1]
PYTHON_PATH = re.compile(
    r"(?<![A-Za-z0-9_.-])"
    r"(?P<path>(?:\.\.?/)*(?:[A-Za-z0-9_.-]+/)+[A-Za-z0-9_.-]+\.py)"
)
REPO_PREFIXES = (
    ".claude/",
    "disease-models/",
    "framework/",
    "scripts/",
)
IGNORED_PARTS = frozenset({".git", ".venv", "node_modules", "__pycache__"})
# 2026-11-21 (HE, PLAN/Codex follow-up): a verbatim copy of a delegate's hand-back (the repository's name
# for it is `..._AS_DELIVERED_...`, 75 tracked files) quotes the delegate's own scratch scripts, such as
# `scripts/tx.py` in a producer workspace. That line is evidence of what was delivered, not a promise that
# an executable exists in this repository, and the record is not edited to make a checker pass (see the
# comment on the CLI half below). Only the MISSING-PATH half skips such a copy: every other document still
# fails on a missing script, an existing script named in a copy is still checked by the CLI half, and the
# privacy scans of the publication gate are untouched.
VERBATIM_DELIVERY_MARKER = "_AS_DELIVERED"
# `reviews/` joined this tuple at the 2026-09-07 consolidation: the Mirror review corpus names the
# retired guard scripts it reviewed, and a review record is a dated record like a learning
# record, not a promise that the executable still exists.
ARCHIVAL_DIRECTORIES = ("governance/candidates", "governance/decisions", "learning", "ledger", "reviews")


# 🔴 The population is the DOCUMENTED surface: what a reader of a clone holds.
#
# `ROOT.rglob("*.md")` measured whatever happened to be in the working directory. Same tracked
# tree, three verdicts:
#
#   clean checkout of main                          281 markdown, exit 0
#   + one GITIGNORED file naming a missing script   282 markdown, exit 1
#   + a nested checkout under the tree              562 markdown  — the population DOUBLED
#
# A file that is in no commit, in no clone and explicitly gitignored could turn the release
# battery red; and a second checkout inside the first doubled the scan set, agreeing only
# because the copy happened to be self-consistent.
#
# 🔴 The first repair routed this through `public_release_gate.walk_publishable`, and that was
# the wrong population for the right reason. `walk_publishable` answers "what could leak" — it
# is asked of the DISK and is over-inclusive on purpose, because a missed privacy finding is a
# published breach. This guard answers "what is promised to a reader", and a promise is carried
# by the index. On a clean tree the two sets are identical (281 each, set-equal at `788c357d`),
# which is precisely why reuse looked adequate. They separate under local filesystem state:
#
#   untracked, not ignored NOTES.md   publishable 282 · tracked 281  -> FAILED, for a file in
#                                                                       no commit and no clone
#   tracked document removed by `rm`  publishable 280 · tracked 281  -> a tracked governance
#                                                                       document leaves the
#                                                                       population entirely
#
# `tracked_documents` asks `git ls-files`. Nothing a working tree does to itself — a stray
# `.git` marker, a deletion, a scratch file, a rename — can move this population, which is the
# only property that makes a documentation guard trustworthy.
def markdown_files() -> list[Path]:
    # Index-derived population (plan-repo-surface-determinism), with main's archival pruning
    # re-applied on top: candidates, decisions, learning and ledger records are historical and
    # may legitimately name executables that have since moved or been retired.
    #
    # The relative name is cut from the string: `relative_to` builds every parent of ROOT on each
    # call, and six calls on each of 7,309 documents were most of this function's 15 s (2026-12-07).
    archived = tuple(directory + "/" for directory in ARCHIVAL_DIRECTORIES)
    start = len(str(ROOT / "_")) - 1
    kept = []
    for path in tracked_documents(ROOT):          # already sorted
        name = str(path)[start:].replace(os.sep, "/")
        if IGNORED_PARTS.isdisjoint(name.split("/")) and not name.startswith(archived):
            kept.append(path)
    return kept


def resolve_reference(document: Path, reference: str) -> Path | None:
    """Return a repository-local target, or None for illustrative/external paths."""
    if "..." in reference or reference.endswith("/X.py"):
        return None
    if reference.startswith(("./", "../")):
        target = (document.parent / reference).resolve()
        try:
            target.relative_to(ROOT)
        except ValueError:
            return None
        return target
    if reference.startswith(REPO_PREFIXES):
        return ROOT / reference
    return None


def missing_documented_commands() -> list[str]:
    missing: list[str] = []
    for document in markdown_files():
        if VERBATIM_DELIVERY_MARKER in document.name:
            continue
        text = document.read_text(encoding="utf-8", errors="replace")
        if ".py" not in text:                     # PYTHON_PATH ends in a literal `.py`
            continue
        for line_number, line in enumerate(text.splitlines(), 1):
            if ".py" not in line:
                continue
            for match in PYTHON_PATH.finditer(line):
                reference = match.group("path")
                target = resolve_reference(document, reference)
                if target is not None and not target.is_file():
                    missing.append(
                        f"{document.relative_to(ROOT)}:{line_number}: {reference} "
                        f"-> {target.relative_to(ROOT)}"
                    )
    return missing


def documented_cli_invocations() -> list[tuple[Path, int, Path, str]]:
    """Return documented local Python commands, joining shell continuations."""
    invocations = []
    command = re.compile(
        r"\bpython3\s+"
        r"(?P<path>(?:\.\.?/)?[A-Za-z0-9_.-]+"
        r"(?:/[A-Za-z0-9_.-]+)*\.py)\b"
        r"(?P<arguments>.*)"
    )
    for document in markdown_files():
        text = document.read_text(encoding="utf-8", errors="replace")
        if "python3" not in text:                 # a continuation join adds a space, so it cannot create the word
            continue
        lines = text.splitlines()
        index = 0
        while index < len(lines):
            line_number = index + 1
            logical_line = lines[index].strip()
            while logical_line.endswith("\\") and index + 1 < len(lines):
                index += 1
                logical_line = (
                    logical_line[:-1] + " " + lines[index].strip()
                )
            match = command.search(logical_line)
            if match:
                reference = match.group("path")
                target = resolve_reference(document, reference)
                if target is not None and target.is_file():
                    # A command written inside a markdown code span ends at the closing
                    # backtick; everything after it is prose. Without this the closing
                    # backtick is captured as part of the first argument and becomes a
                    # bogus sub-command — `fulltext_receipts.py verify` in five session
                    # evaluations of 2026-08-05/06 was reported as "--help exited 2" for
                    # exactly that reason. The records are historical evidence and are not
                    # edited to make a checker pass; the checker is the defect and is fixed
                    # here.
                    arguments = match.group("arguments").split("`", 1)[0]
                    invocations.append(
                        (document, line_number, target, arguments)
                    )
            index += 1
    return invocations


# 2026-12-06 (HE): this suite is selected on 86% of landings and four fifths of its time was 239 `--help` processes started one after another (21.8 s, none over 0.5 s). Each answers
# without the others, so they are asked several at a time; the judgement below still walks the documents in order, so the problems and their order are what they were.
HELP_JOBS = min(4, os.cpu_count() or 1)
# 2026-12-07: on a saturated machine (load 30+, swap full) a `--help` can pass its limit and two landings were refused for it. A call that runs out of time is asked once more, alone,
# with four times the limit; only then is it a problem, and it is named a timeout, never a missing flag.
HELP_TIMEOUT_S = 15


def stale_cli_contracts(jobs: int = HELP_JOBS, limit: float = HELP_TIMEOUT_S) -> list[str]:
    environment = os.environ.copy()
    environment["PYTHONDONTWRITEBYTECODE"] = "1"

    # Sub-command aware. Top-level `--help` never lists a sub-command's own flags, so
    # a checker that only asks for it silently stops protecting every tool built with
    # `add_subparsers` — `fulltext_receipts.py record --receipt` and
    # `growth_anchors.py record --batch` among them. Found on 2026-08-07 when the
    # second of those was documented and reported as three missing flags that all
    # exist. The key is (target, sub-command) so each sub-command is asked once.
    def key_of(target: Path, arguments: str) -> tuple[Path, str | None]:
        words = arguments.split()
        return target, words[0] if words and not words[0].startswith("-") else None

    def ask(key: tuple[Path, str | None], seconds: float = limit) -> subprocess.CompletedProcess | None:
        target, subcommand = key
        command = [sys.executable, str(target)]
        if subcommand:
            command.append(subcommand)
        command.append("--help")
        try:
            return subprocess.run(
                command,
                cwd=ROOT,
                env=environment,
                check=False,
                capture_output=True,
                text=True,
                timeout=seconds,
            )
        except subprocess.TimeoutExpired:
            return None

    invocations = documented_cli_invocations()
    wanted = list(dict.fromkeys(key_of(target, arguments) for _, _, target, arguments in invocations))
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        answers = dict(zip(wanted, pool.map(ask, wanted)))
    for key in wanted:
        if answers[key] is None:
            answers[key] = ask(key, 4 * limit)
    help_by_target = {}
    problems = []
    for document, line_number, target, arguments in invocations:
        key = key_of(target, arguments)
        completed = answers[key]
        if completed is None:                    # no help text, so nothing can be said about the flags: one line for the command, and the test fails
            if key not in help_by_target:
                help_by_target[key] = ""
                problems.append(f"{target.relative_to(ROOT)}{' ' + key[1] if key[1] else ''}: --help timeout after {4 * limit:g}s (not a missing flag)")
            continue
        if key not in help_by_target:
            help_by_target[key] = completed.stdout + completed.stderr
            if completed.returncode:
                subcommand = key[1]
                problems.append(
                    f"{target.relative_to(ROOT)}"
                    f"{' ' + subcommand if subcommand else ''}: --help exited "
                    f"{completed.returncode}"
                )
        for flag in re.findall(
            r"(?<![\w-])--[A-Za-z][A-Za-z0-9-]*", arguments
        ):
            if flag not in help_by_target[key]:
                problems.append(
                    f"{document.relative_to(ROOT)}:{line_number}: "
                    f"{target.relative_to(ROOT)} does not expose {flag}"
                )
    return problems


class DocumentedCommandIntegrityTests(unittest.TestCase):
    def test_help_exits_before_importing_downloaders_or_generators(self) -> None:
        base = ROOT / "disease-models/wwox/research/drug_repurposing"
        cases = [
            ("inhibition_return/get_mosaic.py", "--synaptic", ["cache"]),
            ("generation_it40_20261109/conditional_proposals.py", "--no-link", []),
        ]
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            # Only the entry point is present, without the data or helper modules.
            entry = root / "entry.py"
            for path, flag, positional in cases:
                entry.write_bytes((base / path).read_bytes())
                for args in (["--help"], [*positional, flag, "--help"], [*positional, "-h"]):
                    with self.subTest(path=path, args=args):
                        result = subprocess.run([sys.executable, "-IB", str(entry), *args], cwd=root,
                                                text=True, capture_output=True, timeout=15)
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertIn(flag, result.stdout)
                        self.assertEqual(list(root.iterdir()), [entry])

    def test_recovery_help_does_not_start_a_replay(self) -> None:
        base = ROOT / "disease-models/wwox/research/protection_activation_recovery"
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            entry = root / "entry.py"
            for name in ("joint341.py", "conditional342.py", "panel370.py"):
                entry.write_bytes((base / name).read_bytes())
                for args in (["--help"], ["CACHE", "--help"], ["CACHE", "OUT", "-h"], ["CACHE"]):
                    with self.subTest(name=name, args=args):
                        result = subprocess.run([sys.executable, "-IBS", str(entry), *args], cwd=root,
                                                text=True, capture_output=True, timeout=15)
                        self.assertEqual(result.returncode == 0, args != ["CACHE"], result.stderr)
                        self.assertIn("CACHE OUT", result.stderr if result.returncode else result.stdout)
                        self.assertEqual(list(root.iterdir()), [entry])

    def test_markdown_scan_prunes_peer_worktrees_but_keeps_local_documents(self) -> None:
        # The population is index-derived, so the fixture must be a real repository: a bare
        # temporary directory has no index and `tracked_documents` fails closed on it by design.
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid"]
            subprocess.run(git + ["init", "-q", str(root)], check=True)
            local = root / "README.md"
            local.write_text("local")
            subprocess.run(git + ["-C", str(root), "add", "README.md"], check=True)
            subprocess.run(git + ["-C", str(root), "commit", "-q", "-m", "local"], check=True)
            peer = root / "nested-peer"
            peer.mkdir()
            (peer / ".git").write_text("gitdir: elsewhere")
            (peer / "README.md").write_text("peer")
            with patch.dict(markdown_files.__globals__, ROOT=root):
                self.assertEqual([local], markdown_files())

    def test_a_verbatim_delivery_copy_may_name_a_scratch_script_and_nothing_else_may(self) -> None:
        """The boundary of the exemption, in both directions, on a real throw-away repository: the same line naming a
        missing script FAILS in an ordinary document (positive control) and passes in a `_AS_DELIVERED` copy; a
        document that only looks like one (the marker not in the file name) still fails; an existing script named in a
        copy is still seen by the CLI half."""
        line = "The producer ran scripts/tx.py on its scratch table.\n"
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid"]
            subprocess.run(git + ["init", "-q", str(root)], check=True)
            (root / "scripts").mkdir()
            (root / "scripts" / "real.py").write_text("print('x')\n")
            files = {
                "NOTES.md": line,                                                    # ordinary document: must fail
                "REPORT_AS_DELIVERED_X.md": line,                                    # verbatim copy: must pass
                "AS_DELIVERED_NOTES.md": line,                                       # marker without the leading underscore: must fail
                "COPY_AS_DELIVERED_Y.md": "Run python3 scripts/real.py --flag\n",   # existing script in a copy: CLI half still sees it
            }
            for name, text in files.items():
                (root / name).write_text(text)
            subprocess.run(git + ["-C", str(root), "add", "."], check=True)
            subprocess.run(git + ["-C", str(root), "commit", "-q", "-m", "fixture"], check=True)
            with patch.dict(markdown_files.__globals__, ROOT=root):
                missing = missing_documented_commands()
                invocations = documented_cli_invocations()
        flagged = sorted({entry.split(":")[0] for entry in missing})
        self.assertEqual(["AS_DELIVERED_NOTES.md", "NOTES.md"], flagged)
        self.assertEqual(["COPY_AS_DELIVERED_Y.md"], sorted(document.name for document, *_ in invocations))

    def test_continued_commands_and_archived_documents_are_still_judged_as_before(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid"]
            subprocess.run(git + ["init", "-q", str(root)], check=True)
            files = {
                "scripts/real.py": "print('x')\n",
                "docs/a.md": "python3 scripts/real.py \\\n  --flag\nsee scripts/gone.py\n",
                "ledger/old.md": "python3 scripts/real.py\nscripts/gone.py\n",
                "learning.md": "nothing to run here\n",
                "learning-notes/b.md": "scripts/gone.py\n",
            }
            for name, text in files.items():
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text(text)
            subprocess.run(git + ["-C", str(root), "add", "."], check=True)
            with patch.dict(markdown_files.__globals__, ROOT=root):
                seen = [p.relative_to(root).as_posix() for p in markdown_files()]
                missing = missing_documented_commands()
                invocations = documented_cli_invocations()
        self.assertEqual(["docs/a.md", "learning-notes/b.md", "learning.md"], seen)
        self.assertEqual(["docs/a.md:3", "learning-notes/b.md:1"], [":".join(m.split(":")[:2]) for m in missing])
        self.assertEqual([("a.md", 1, "--flag")], [(d.name, n, a.strip()) for d, n, _, a in invocations])

    def test_repository_local_python_commands_exist(self) -> None:
        missing = missing_documented_commands()
        self.assertEqual(
            [],
            missing,
            "Documented repository-local Python targets are missing:\n"
            + "\n".join(missing),
        )

    def test_documented_cli_flags_exist(self) -> None:
        problems = stale_cli_contracts()
        self.assertFalse(
            problems,
            "Documented CLI contracts are stale:\n" + "\n".join(problems),
        )

    def test_a_stale_flag_and_a_broken_help_are_reported_the_same_one_at_a_time_and_several_at_a_time(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid"]
            subprocess.run(git + ["init", "-q", str(root)], check=True)
            (root / "scripts").mkdir()
            (root / "scripts" / "good.py").write_text("print('usage: good.py [--kept]')\n")
            (root / "scripts" / "broken.py").write_text("raise SystemExit(7)\n")
            (root / "NOTES.md").write_text("python3 scripts/good.py --kept\npython3 scripts/broken.py\npython3 scripts/good.py --gone\n")
            subprocess.run(git + ["-C", str(root), "add", "."], check=True)
            subprocess.run(git + ["-C", str(root), "commit", "-q", "-m", "fixture"], check=True)
            with patch.dict(markdown_files.__globals__, ROOT=root):
                one, several = stale_cli_contracts(jobs=1), stale_cli_contracts()
        self.assertEqual(["scripts/broken.py: --help exited 7", "NOTES.md:3: scripts/good.py does not expose --gone"], one)
        self.assertEqual(one, several)


class HelpTimeouts(unittest.TestCase):
    def problems(self, script: str) -> list[str]:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid"]
            subprocess.run(git + ["init", "-q", str(root)], check=True)
            (root / "scripts").mkdir()
            (root / "scripts" / "slow.py").write_text(script)
            (root / "NOTES.md").write_text("python3 scripts/slow.py --kept\npython3 scripts/slow.py --gone\n")
            subprocess.run(git + ["-C", str(root), "add", "NOTES.md", "scripts"], check=True)
            subprocess.run(git + ["-C", str(root), "commit", "-q", "-m", "fixture"], check=True)
            with patch.dict(markdown_files.__globals__, ROOT=root):
                return stale_cli_contracts(limit=3)

    def test_a_help_that_is_slow_only_once_is_asked_again_and_judged_on_its_flags(self) -> None:
        once = ("import pathlib, time\n"
                "seen = pathlib.Path(__file__).with_suffix('.seen')\n"
                "if not seen.exists():\n    seen.write_text('x')\n    time.sleep(60)\n"
                "print('usage: slow.py [--kept]')\n")
        self.assertEqual(["NOTES.md:2: scripts/slow.py does not expose --gone"], self.problems(once))

    def test_a_help_that_stays_slow_is_reported_once_as_a_timeout_and_never_as_a_missing_flag(self) -> None:
        self.assertEqual(["scripts/slow.py: --help timeout after 12s (not a missing flag)"], self.problems("import time\ntime.sleep(60)\n"))


if __name__ == "__main__":
    result = unittest.main(verbosity=2, exit=False)
    sys.exit(not result.result.wasSuccessful())
