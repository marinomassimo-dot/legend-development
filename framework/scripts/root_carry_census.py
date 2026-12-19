#!/usr/bin/env python3
"""What the root checkout holds that the branch does not — read before reverting it.

Host commands (`strategic_advisor.py assign`, `deliver`, `evaluate`, …) run in the **root**
checkout, while every repository write lands from a worktree. The standing recipe therefore
carries the new lines out of the root and then reverts it — and anything the carry missed is
destroyed by that revert, silently on both sides: the revert reports nothing missing and the
worktree append reports success.

Measured twice on 2026-12-18, each time only because something else happened to notice:

* sixteen assignment ids (ADV-648..663) reached `main` with a `SENT` row and **no `DRAFTED`
  row anywhere in git history**, although `strategic_advisor.py` refuses to record `SENT`
  without one — so the rows existed in the root and were lost in transit;
* the `P30` evaluation wrote three portfolio rows in the root at 22:22Z and **none** was
  carried; two held figures found nowhere on `main`, and the loss surfaced only because a
  later merge happened to be blocked by the dirty file.

The common cause is that the carry is a per-file habit — the operator of the recipe names the
files they remember — rather than a procedure over the files that actually changed. This tool
makes that population visible, with its denominator, and says so explicitly when the
population is empty rather than printing an empty list and looking like a pass
(`harness_development_principles.md` principle 3a).

Read-only: it never writes, moves or reverts anything. It answers one question — *what would I
destroy if I reverted the root right now, and which of it is not on the branch?*

    python3 framework/scripts/root_carry_census.py                       # census of the root
    python3 framework/scripts/root_carry_census.py --ref development/main
    python3 framework/scripts/root_carry_census.py --path disease-models/wwox/research
"""

from __future__ import annotations

import argparse
from collections import Counter
import csv
import io
import json
import subprocess
import sys
from pathlib import Path

ID_KEYS = ("id", "ID", "Id")


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    return out.stdout


def _changed_paths(root: Path, path_filter: str | None) -> list[tuple[str, str]]:
    """(kind, path) for every modified or untracked path, kind in {MODIFIED, UNTRACKED}."""
    rows: list[tuple[str, str]] = []
    for line in _git(root, "status", "--porcelain", "--untracked-files=all").splitlines():
        if len(line) < 4:
            continue
        code, path = line[:2], line[3:].strip().strip('"')
        if path_filter and not path.startswith(path_filter):
            continue
        rows.append(("UNTRACKED" if code.strip() == "??" else "MODIFIED", path))
    return sorted(rows, key=lambda r: r[1])


def _rows_by_id(text: str, path: str) -> dict[str, str] | None:
    """Map id -> serialised row, for a TSV with an id column or a JSONL with an id key."""
    if path.endswith(".tsv"):
        try:
            reader = csv.DictReader(io.StringIO(text), delimiter="\t")
            key = next((k for k in ID_KEYS if reader.fieldnames and k in reader.fieldnames), None)
            if not key:
                return None
            return {r[key]: json.dumps(r, sort_keys=True) for r in reader if r.get(key)}
        except (csv.Error, UnicodeDecodeError):
            return None
    if path.endswith(".jsonl"):
        out: dict[str, str] = {}
        for i, line in enumerate(text.splitlines()):
            if not line.strip():
                continue
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(d, dict):
                continue
            ident = next((str(d[k]) for k in ID_KEYS if d.get(k) is not None), None)
            # a ledger repeats an id across states; keep each (id, state) distinct
            state = str(d.get("state") or d.get("origin") or i)
            out[f"{ident or i}::{state}"] = json.dumps(d, sort_keys=True)
        return out or None
    return None


def _describe(root: Path, kind: str, path: str, ref: str) -> list[str]:
    """One or more lines describing what this path holds that `ref` does not."""
    disk = (root / path)
    text = disk.read_text(errors="replace") if disk.is_file() else ""
    if kind == "UNTRACKED":
        n = len(text.splitlines()) if text else 0
        return [f"  UNTRACKED  {path}  ({n} line(s); on no branch at all)"]
    on_ref = _git(root, "show", f"{ref}:{path}")
    if not on_ref:
        return [f"  MODIFIED   {path}  (absent from {ref})"]
    ours, theirs = _rows_by_id(text, path), _rows_by_id(on_ref, path)
    if ours is not None and theirs is not None:
        only_here = [k for k in ours if k not in theirs]
        differing = [k for k in ours if k in theirs and ours[k] != theirs[k]]
        only_ref = [k for k in theirs if k not in ours]
        lines = [f"  MODIFIED   {path}  ({len(ours)} row(s) here, {len(theirs)} on {ref})"]
        if only_here:
            lines.append(f"      only in the root, lost by a revert: {', '.join(sorted(only_here)[:12])}")
        if differing:
            lines.append(f"      differing content: {', '.join(sorted(differing)[:12])}")
        if only_ref:
            lines.append(f"      only on {ref} (the root is behind here): {', '.join(sorted(only_ref)[:6])}")
        if not (only_here or differing):
            lines.append("      no row differs — a revert would lose nothing from this file")
        return lines
    # both counts, never their difference: an edit that replaces one line with another is "+0" as a net figure and reads as nothing to carry
    here, there = Counter(text.splitlines()), Counter(on_ref.splitlines())
    return [f"  MODIFIED   {path}  ({sum((here - there).values())} line(s) here and not on {ref}, {sum((there - here).values())} line(s) on {ref} and not here)"]


def census(root: Path, ref: str = "development/main", path_filter: str | None = None) -> tuple[int, list[str]]:
    changed = _changed_paths(root, path_filter)
    scope = f"under {path_filter}" if path_filter else "in the whole checkout"
    if not changed:
        return 0, [
            f"NOTHING EXAMINED: the root checkout at {root} has no modified or untracked path {scope}.",
            "A revert would destroy nothing. This line is printed on purpose: an empty list and a",
            "clean checkout must not look the same (principle 3a).",
        ]
    lines = [f"CARRY REQUIRED: {len(changed)} path(s) {scope} hold content the revert would destroy.",
             f"Examined {len(changed)} changed path(s) against {ref}."]
    for kind, path in changed:
        lines.extend(_describe(root, kind, path, ref))
    lines.append("Carry each line out by id and verify it in the worktree BEFORE reverting the root.")
    return len(changed), lines


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default="/home/desktop/legend-development", help="the root checkout to examine")
    ap.add_argument("--ref", default="development/main", help="the branch the content should already be on")
    ap.add_argument("--path", default=None, help="restrict the census to paths under this prefix")
    args = ap.parse_args(argv)
    root = Path(args.root)
    if not (root / ".git").exists():
        print(f"REFUSED: {root} is not a git checkout", file=sys.stderr)
        return 2
    _, lines = census(root, args.ref, args.path)
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
