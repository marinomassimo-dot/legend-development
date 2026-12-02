#!/usr/bin/env python3
"""EVIDENCE PRESENCE — do the bytes a manifest fingerprints actually exist in THIS checkout?

## The defect this exists to remove

`files/` is gitignored for copyright reasons. A branch, a clone or a fresh worktree therefore
transports every **manifest** and **none of the evidence bytes those manifests fingerprint**.
The protocol already names the hazard — *"a PASS obtained before that temporary workspace
disappears is historically true but operationally unverifiable"* — but nothing measured it.

Measured on **2026-09-09**, `scientist-a`, task `AQEILAN-FT-A-001`. The shared checkout's
`files/` tree was **completely empty**: 0 full texts, 0 figure directories, 12K on disk. The
way that was discovered was by running the strict validator on one PMID and reading **22
BLOCKs**, one per missing artifact, in the middle of a reading. Nothing at session start said
*"this checkout holds none of its evidence"*, and the question is cheap to ask.

All 21 artifacts of `PMID 34268881` were then re-acquired and every one re-derived
**byte-identical** to its declared SHA-256 — which is the other half of why this tool is worth
having. Absence is recoverable and usually cheap. A **digest mismatch** is not: it means the
bytes under a fingerprint changed, and every locator verified against them is in question.
Those two states look identical to a human glancing at `ls`, so they are reported separately
and never merged into "a problem".

## What it does, and what it refuses to do

It reads `deepdive_manifests/*.json`, and for every `source_artifacts[]` entry answers exactly
one question per artifact: **present and matching**, **present and mismatched**, or **absent**.

It changes nothing, fetches nothing and gates nothing by default — the discipline
`artifact_index.py` states and this file follows: *discovery reports, it does not judge*. It
exits 0 whether findings exist or not, so it is safe to run anywhere and safe to run first.

🔴 **`--fail-on-mismatch` is the one exception, and it is deliberately narrow.** It raises exit
status for a **digest mismatch only**, never for absence. Absence is the normal, expected state
of a fresh checkout and making it an error would train every session to ignore the tool. A
mismatch is never normal.

🔴 **It does not verify a reading.** An artifact being present with a matching digest says the
bytes are the ones the manifest names. It says nothing about whether anybody read them, which
is the receipt ledger's question and not this one. Conflating the two is exactly the
`outputs`-attests-reading trap the receipt protocol records.

## `--search DIR` and `--restore` — absent is often MISPLACED, and the digest finds it

Measured on **2026-09-28** (`BATCH_20260928_007`). Two commit candidates had been deferred for a
day on *"artefact absent — no file matching that paper exists in `files/`"*, and a batch analyst
reported a third reading as unverifiable for the same reason. All four PDFs were on the disk the
whole time: the operator had uploaded them on 2026-09-27 and they sat in the upload cache under
upload names, never copied to the `files/fulltext/` paths their receipts declare. A search by
**path** cannot find a file stored under another name; a search by **SHA-256** can, and a digest
match is the only thing that makes a found file the *same* evidence rather than a similar one.
The same day, a supplementary zip fetched for one question turned out to hold nine more artefacts
another manifest had declared absent, byte-identical.

`--search DIR` (repeatable) hashes every regular file under each directory and, for each ABSENT
artefact with a declared digest, reports `RECOVERABLE` with the file that matches. It changes
nothing. `--restore` additionally copies each exact match to its declared path. It never
overwrites an existing file, never writes outside the root, and restores only on digest equality,
so the result is exactly the bytes the manifest fingerprinted or nothing. `files/` is gitignored,
so a restore is a local act that commits nothing.
"""

from __future__ import annotations

import argparse
import csv
import functools
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from repo_root import RootError, add_root_argument, resolve_root_argument  # noqa: E402

PRESENT = "PRESENT"
MISMATCH = "DIGEST_MISMATCH"
ABSENT = "ABSENT"
UNDECLARED = "NO_DIGEST_DECLARED"

#: 🔴 An HTML page wearing a binary name. On 2026-10-23 two files under `files/figures/` named
#: `.jpg` were publisher error pages, 48,716 bytes each and byte-identical; four more sit
#: elsewhere in the corpus. None was declared by any manifest, so no reading rested on one — the
#: trap is the NEXT reader, and twice in two days an agent wrote a figure value from something
#: that was not the figure. `PRESENT` is the wrong answer for these bytes, so they get their own
#: state. It is a fact about this disk, it never gates (`--fail-on-mismatch` is unmoved) and it
#: fires only when the extension PROMISES a binary: a `.html` or `.xml` full text is a
#: legitimate artefact and is untouched.
MASQUERADE = "HTML_UNDER_A_BINARY_NAME"

#: Extensions whose bytes cannot legitimately be an HTML document.
_BINARY_SUFFIXES = frozenset(
    {".pdf", ".jpg", ".jpeg", ".png", ".gif", ".tif", ".tiff", ".webp", ".bmp",
     ".docx", ".xlsx", ".pptx", ".zip"}
)
_HTML_HEADS = (b"<!doctype html", b"<html", b"<?xml-stylesheet", b"<!doctype")

_CHUNK = 1 << 20

#: Why an ABSENT artefact is absent, kept BESIDE the manifests so that no manifest is edited by hand
#: (HE, 2026-11-28). On that day the receipted HTML of PMID 23254685 had been replaced by a PMC XML
#: with a new receipt, and the manifest still named the HTML; four other PMIDs had receipted bytes
#: that a digest search of uploads, `files/`, jobs scratch, /tmp and Downloads could not find. A plain
#: ABSENT says neither. One TSV per disease model, append-only by convention, one row per declared
#: artefact: columns pmid, declared_path, declared_sha256, kind (REPLACED or NOT_HELD),
#: replacement_path, replacement_sha256, receipt_id, noted_on, note. It annotates the report and nothing
#: else: ABSENT stays ABSENT, no total moves and nothing gates.
NOTES_GLOB = "disease-models/*/research/evidence_artifact_notes.tsv"
NOTE_KINDS = ("REPLACED", "NOT_HELD")


@functools.lru_cache(maxsize=8)
def load_notes(root: str) -> dict:
    """(pmid, declared_path) -> note row. A malformed or unknown-kind row is skipped, never an error."""
    notes: dict = {}
    for tsv in sorted(Path(root).glob(NOTES_GLOB)):
        try:
            with tsv.open(encoding="utf-8", newline="") as handle:
                for row in csv.DictReader(handle, delimiter="\t"):
                    if (row.get("kind") or "") in NOTE_KINDS and row.get("pmid") and row.get("declared_path"):
                        notes[(row["pmid"], row["declared_path"])] = row
        except (OSError, csv.Error):
            continue
    return notes


def note_text(note: dict) -> str:
    if note["kind"] == "REPLACED":
        return (f"REPLACED by {note.get('replacement_path') or '?'} "
                f"({note.get('receipt_id') or 'no receipt named'}, {note.get('noted_on') or 'undated'})")
    return f"NOT_HELD ({note.get('noted_on') or 'undated'}): {note.get('note') or 'no note'}"


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(_CHUNK), b""):
            h.update(block)
    return h.hexdigest()


def is_html_under_a_binary_name(path: Path) -> bool:
    """True when the suffix promises a binary and the first bytes are an HTML document.

    Leading whitespace and a UTF-8 BOM are skipped, because a served error page often carries
    both. Anything unreadable is not a masquerade: absence and permission are other states.
    """
    if path.suffix.lower() not in _BINARY_SUFFIXES:
        return False
    try:
        with path.open("rb") as handle:
            head = handle.read(512)
    except OSError:
        return False
    head = head.lstrip(b"\xef\xbb\xbf").lstrip()
    return head[:40].lower().startswith(_HTML_HEADS)


def manifest_paths(root: Path, disease: str | None) -> list[Path]:
    """Every deep-dive manifest, for one disease model or all of them."""
    base = root / "disease-models"
    if not base.is_dir():
        return []
    globs = (
        [base / disease / "research" / "deepdive_manifests"]
        if disease
        else sorted(p for p in base.glob("*/research/deepdive_manifests") if p.is_dir())
    )
    out: list[Path] = []
    for d in globs:
        if d.is_dir():
            out.extend(sorted(d.glob("*.json")))
    return out


def audit_manifest(path: Path, root: Path) -> dict:
    """One manifest -> its artifact verdicts. A manifest that will not parse is a finding."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {"manifest": str(path.relative_to(root)), "error": str(exc), "artifacts": []}

    rows = []
    for index, art in enumerate(data.get("source_artifacts") or []):
        declared = (art or {}).get("sha256")
        rel = (art or {}).get("path")
        if not rel:
            continue
        target = root / rel
        if not target.is_file():
            state, actual = ABSENT, None
        elif not declared:
            actual = sha256_of(target)
            state = MASQUERADE if is_html_under_a_binary_name(target) else UNDECLARED
        else:
            actual = sha256_of(target)
            if actual != declared:
                state = MISMATCH          # changed bytes outrank what the bytes now are
            elif is_html_under_a_binary_name(target):
                state = MASQUERADE        # fingerprinted, and not the artefact it is named
            else:
                state = PRESENT
        row = {
            "index": index,
            "path": rel,
            "kind": (art or {}).get("kind"),
            "state": state,
            "declared_sha256": declared,
            "actual_sha256": actual,
        }
        pmid_of_manifest = str(data.get("pmid") or path.stem.replace("PMID", ""))
        note = load_notes(str(root)).get((pmid_of_manifest, rel)) if state == ABSENT else None
        if note and declared and note.get("declared_sha256") and not declared.startswith(note["declared_sha256"][:16]):
            note = None                      # the manifest now declares other bytes: the note is stale
        if note:
            row["note"] = {k: note.get(k) for k in ("kind", "replacement_path", "replacement_sha256", "receipt_id", "noted_on", "note")}
        rows.append(row)
    return {
        "manifest": str(path.relative_to(root)),
        "pmid": str(data.get("pmid") or path.stem.replace("PMID", "")),
        "artifacts": rows,
    }


# --------------------------------------------------------------------- per-study availability
#
# 🔴 HARNESS-P-20260914 P6. Consumers need ONE per-study state, not the per-artefact rows above,
# and they need it from one definition. Measured before this existed (2026-09-14): of 85
# complete-read PMIDs, 36 had every fingerprinted artefact on disk, 1 had some, 48 had none —
# and `session_self_eval`, LINT and every other consumer except `tool_preflight.py` printed a
# receipt with its bytes and a receipt without them identically.
#
# These states are facts about THIS DISK. None of them is a verdict on a reading, none may gate,
# and an absent artefact never means nobody read the paper — the receipt ledger answers that.
ALL_PRESENT = "ALL_PRESENT"
PARTIAL = "PARTIAL"
NONE_PRESENT = "NONE_PRESENT"
NO_MANIFEST = "NO_MANIFEST"
NO_ARTIFACTS = "NO_ARTIFACTS_DECLARED"
UNREADABLE = "UNREADABLE_MANIFEST"


def availability(root: Path, disease: str, pmids) -> dict[str, dict]:
    """PMID -> {state, present, absent, mismatch, undeclared, total} for each requested PMID.

    A digest mismatch outranks everything: bytes under a fingerprint changed. A declared
    artefact with no digest counts as present-but-unverifiable and does not make a study PARTIAL.
    """
    by_pmid = {path.stem.replace("PMID", ""): path for path in manifest_paths(root, disease)}
    out: dict[str, dict] = {}
    for pmid in sorted({str(p) for p in pmids if p}):
        path = by_pmid.get(pmid)
        if path is None:
            out[pmid] = {"state": NO_MANIFEST, "present": 0, "absent": 0, "mismatch": 0,
                         "undeclared": 0, "total": 0}
            continue
        report = audit_manifest(path, root)
        counts = {PRESENT: 0, ABSENT: 0, MISMATCH: 0, UNDECLARED: 0, MASQUERADE: 0}
        for row in report["artifacts"]:
            counts[row["state"]] += 1
        total = sum(counts.values())
        # A masquerading file is on disk but is not the artefact, so it cannot make a study
        # ALL_PRESENT. It is counted with absence for the per-study state and reported apart.
        missing = counts[ABSENT] + counts[MASQUERADE]
        if report.get("error"):
            state = UNREADABLE
        elif counts[MISMATCH]:
            state = MISMATCH
        elif total == 0:
            state = NO_ARTIFACTS
        elif missing == 0:
            state = ALL_PRESENT
        elif missing == total:
            state = NONE_PRESENT
        else:
            state = PARTIAL
        out[pmid] = {"state": state, "present": counts[PRESENT], "absent": counts[ABSENT],
                     "mismatch": counts[MISMATCH], "undeclared": counts[UNDECLARED],
                     "masquerade": counts[MASQUERADE], "total": total}
    return out


def availability_counts(rows: dict[str, dict]) -> dict[str, list[str]]:
    """State -> sorted PMIDs, every state key present so a consumer can print zeros."""
    grouped: dict[str, list[str]] = {state: [] for state in
                                     (ALL_PRESENT, PARTIAL, NONE_PRESENT, MISMATCH, NO_MANIFEST,
                                      NO_ARTIFACTS, UNREADABLE)}
    for pmid, row in sorted(rows.items()):
        grouped[row["state"]].append(pmid)
    return grouped


def index_by_digest(directories: list[Path]) -> dict[str, Path]:
    """sha256 -> first regular file with that digest, over every file under `directories`."""
    index: dict[str, Path] = {}
    for directory in directories:
        if not directory.is_dir():
            continue
        for candidate in sorted(directory.rglob("*")):
            if candidate.is_file() and not candidate.is_symlink():
                try:
                    index.setdefault(sha256_of(candidate), candidate)
                except OSError:
                    continue
    return index


def recoverable(reports: list[dict], index: dict[str, Path]) -> list[tuple[str, Path]]:
    """(declared relative path, found file) for every ABSENT artefact whose digest is indexed."""
    found = []
    for report in reports:
        for row in report.get("artifacts", []):
            if row["state"] == ABSENT and row["declared_sha256"] in index:
                found.append((row["path"], index[row["declared_sha256"]]))
    return found


def restore(root: Path, pairs: list[tuple[str, Path]]) -> list[str]:
    """Copy each exact match to its declared path. Never overwrites; never leaves the root."""
    import shutil

    written = []
    resolved_root = root.resolve()
    for rel, source in pairs:
        target = (root / rel).resolve()
        if resolved_root not in target.parents or target.exists():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        written.append(rel)
    return written


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=(
            "Report whether the evidence bytes fingerprinted by deep-dive manifests are "
            "present in this checkout, and whether they still match their declared SHA-256."
        )
    )
    add_root_argument(ap)
    ap.add_argument("--disease", help="limit to one disease model (e.g. wwox)")
    ap.add_argument("--pmid", action="append", help="limit to these PMIDs; repeatable")
    ap.add_argument("--json", action="store_true", help="emit one JSON record per manifest")
    ap.add_argument(
        "--fail-on-mismatch",
        action="store_true",
        help="exit non-zero on a DIGEST_MISMATCH only. Absence is never an error here.",
    )
    ap.add_argument(
        "--search",
        action="append",
        metavar="DIR",
        help="look for ABSENT artefacts by SHA-256 under DIR (repeatable); reports only",
    )
    ap.add_argument(
        "--restore",
        action="store_true",
        help="with --search: copy each exact digest match to its declared path (never overwrites)",
    )
    args = ap.parse_args(argv)

    try:
        root = resolve_root_argument(getattr(args, "root", None))
    except RootError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    wanted = set(args.pmid or [])
    reports = []
    for path in manifest_paths(root, args.disease):
        report = audit_manifest(path, root)
        if wanted and report.get("pmid") not in wanted:
            continue
        reports.append(report)

    totals = {PRESENT: 0, MISMATCH: 0, ABSENT: 0, UNDECLARED: 0, MASQUERADE: 0}
    for report in reports:
        for row in report["artifacts"]:
            totals[row["state"]] = totals.get(row["state"], 0) + 1

    if args.json:
        for report in reports:
            print(json.dumps(report, ensure_ascii=False))
    else:
        for report in sorted(reports, key=lambda r: r.get("pmid") or ""):
            if report.get("error"):
                print(f"  [UNREADABLE] {report['manifest']}: {report['error']}")
                continue
            rows = report["artifacts"]
            bad = [r for r in rows if r["state"] != PRESENT]
            if not rows:
                print(f"  [NO ARTEFACT DECLARED] PMID {report['pmid']}: the manifest fingerprints no artefact, so nothing here shows that the bytes of this reading exist")
                continue
            if not bad:
                print(f"  [OK]      PMID {report['pmid']}: {len(rows)}/{len(rows)} present and matching")
                continue
            print(f"  [PARTIAL] PMID {report['pmid']}: {len(rows) - len(bad)}/{len(rows)} present and matching")
            for row in bad:
                marker = "MISMATCH" if row["state"] == MISMATCH else row["state"]
                print(f"            {marker}: {row['path']}")
                if row.get("note"):
                    print(f"              note: {note_text(row['note'])}")

    if args.search:
        pairs = recoverable(reports, index_by_digest([Path(d) for d in args.search]))
        for rel, source in pairs:
            print(f"  [RECOVERABLE] {rel}  <-  {source}")
        if args.restore:
            written = restore(root, pairs)
            for rel in written:
                print(f"  [RESTORED]    {rel}")
            print(f"restored: {len(written)} of {len(pairs)} recoverable (digest-equal copies only)")
        else:
            print(f"recoverable: {len(pairs)} (add --restore to copy them into place)")

    total_artifacts = sum(totals.values())
    print(
        f"manifests: {len(reports)} | artifacts: {total_artifacts} | "
        f"present: {totals[PRESENT]} | absent: {totals[ABSENT]} | "
        f"digest_mismatch: {totals[MISMATCH]} | no_digest: {totals[UNDECLARED]} | "
        f"html_under_a_binary_name: {totals[MASQUERADE]}"
    )

    if totals[MASQUERADE]:
        print(
            f"NOTE: {totals[MASQUERADE]} declared artefact(s) are an HTML document under a binary "
            "name — a served error page, not the figure or PDF. Do not read a value from one; "
            "re-acquire. This never fails the run."
        )

    if totals[MISMATCH]:
        print(
            "VERDICT: DIGEST MISMATCH — bytes under a declared fingerprint have changed. "
            "Every locator verified against them is in question until re-derived."
        )
        return 1 if args.fail_on_mismatch else 0
    unusable = totals[ABSENT] + totals[MASQUERADE]
    if unusable and not totals[PRESENT]:
        print(
            "VERDICT: NO LOCAL EVIDENCE — this checkout carries manifests and none of the bytes "
            "they fingerprint. Expected in a fresh checkout; re-acquire before verifying a reading."
        )
        return 0
    if unusable:
        print("VERDICT: PARTIAL — some declared evidence is absent from this checkout "
              "or is not the artefact its name promises.")
        return 0
    if total_artifacts == 0:
        # 2026-11-19 (declaration is not attestation): a manifest that declares nothing used to print COMPLETE, a vacuous pass read as presence (PMID 35716775, a complete receipt whose
        # text had to be re-acquired). A pass needs something declared.
        print("VERDICT: NO ARTEFACT DECLARED — " + ("no manifest matches" if not reports else "the manifest(s) fingerprint no artefact")
              + "; this is not presence. A complete receipt over such a manifest has no fingerprinted bytes to check.")
        return 0
    print("VERDICT: COMPLETE — every declared artifact is present and matches its digest.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
