#!/usr/bin/env python3
"""Carry what the primary checkout holds to a worktree and revert the primary only for what arrived: one verified step (ADV-667, 2026-12-19).

Why. Host commands (`strategic_advisor.py assign`, `deliver`, `evaluate`, `meeting`, ...) must run in the primary checkout, because a linked worktree would be a second campaign
(`primary_refusal`); every repository write lands from a worktree. So the lines a host command writes in the primary have to be moved out, and the primary then returned to the branch. Done by hand
that is a recipe over the files the actor remembers, and on 2026-12-18 it lost three times in one evening: sixteen `DRAFTED` rows (ADV-648..663), three portfolio rows, one meeting close of 73 lines. Each
time the revert destroyed what the carry had missed and nothing on either side said so. `root_carry_census.py` shows what a revert would destroy; this tool does the carry over exactly that population and
reverts a path only after checking that what the primary held is in the worktree.

    python3 framework/scripts/root_carry.py plan --to <worktree>      # read only: each path, what it holds, what would be done
    python3 framework/scripts/root_carry.py run  --to <worktree>      # carry, verify, then revert the primary for the verified paths only

What `run` does, per path the primary shows as modified or untracked (the whole checkout unless `--path` narrows it):
  * untracked: copied to the worktree when absent there; already identical there counts as carried; a different file there is a CONFLICT and nothing is touched;
  * modified by additions only (the shape of every ledger and table the host appends to): the added lines the worktree lacks are appended, in order; a line already there is not added twice;
  * modified in any other way (an edit or a deletion): the primary's diff is applied to the worktree with `git apply --3way`; a refusal leaves the path alone and names it;
  * VERIFY: every line the primary holds that its own HEAD does not (or the whole file when untracked) is present in the worktree file. Only then is the primary reverted for that path
    (`git checkout HEAD -- <path>`, or removing the one untracked file). Never `reset --hard`, never `clean`, never a path outside the plan.
It does not commit, push or touch the worktree's index: landing stays with `safe_push.py`. A path that did not verify stays in the primary, is named, and the exit code is 1.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def git(root: Path, *args: str, check: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, errors="replace", check=check)


def primary_root() -> Path:
    here = Path(__file__).resolve().parent
    common = git(here, "rev-parse", "--path-format=absolute", "--git-common-dir").stdout.strip()
    return Path(common).parent if common else here.parents[1]


def changed(root: Path, only: str | None) -> list[tuple[str, str]]:
    """(kind, path): MODIFIED or UNTRACKED, every path `git status` shows in the primary."""
    out = []
    for line in git(root, "status", "--porcelain", "--untracked-files=all").stdout.splitlines():
        if len(line) < 4:
            continue
        code, path = line[:2], line[3:].strip().strip('"')
        if only and not path.startswith(only):
            continue
        if "D" in code:                                   # a deletion in the primary is not a carry: left for a human
            out.append(("DELETED", path))
        else:
            out.append(("UNTRACKED" if code.strip() == "??" else "MODIFIED", path))
    return sorted(out, key=lambda r: r[1])


def added_lines(root: Path, kind: str, path: str) -> tuple[list[str], bool]:
    """(lines the primary holds that its HEAD does not, whether the change is additions only)."""
    text = (root / path).read_text(encoding="utf-8", errors="replace") if (root / path).is_file() else ""
    if kind == "UNTRACKED":
        return text.splitlines(), True
    diff = git(root, "diff", "HEAD", "--unified=0", "--", path).stdout.splitlines()
    plus = [line[1:] for line in diff if line.startswith("+") and not line.startswith("+++")]
    minus = [line for line in diff if line.startswith("-") and not line.startswith("---")]
    return plus, not minus


def present(worktree: Path, path: str, lines: list[str]) -> list[str]:
    """The lines (not blank) of `lines` that the worktree file does not hold."""
    have = set((worktree / path).read_text(encoding="utf-8", errors="replace").splitlines()) if (worktree / path).is_file() else set()
    return [line for line in lines if line.strip() and line not in have]


def carry_one(root: Path, worktree: Path, kind: str, path: str) -> tuple[str, str]:
    """(outcome, detail): CARRIED, ALREADY or LEFT with the reason. Writes only inside the worktree."""
    plus, additions_only = added_lines(root, kind, path)
    src, dst = root / path, worktree / path
    if kind == "DELETED":
        return "LEFT", "deleted in the primary: not carried automatically"
    if kind == "UNTRACKED":
        if dst.is_file():
            return ("ALREADY", "identical in the worktree") if dst.read_bytes() == src.read_bytes() else ("LEFT", "CONFLICT: a different file is already in the worktree")
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(src.read_bytes())
        return "CARRIED", f"copied ({len(plus)} line(s))"
    missing = present(worktree, path, plus)
    if not missing:
        return "ALREADY", f"the {len(plus)} added line(s) are in the worktree"
    if additions_only:
        body = dst.read_text(encoding="utf-8", errors="replace") if dst.is_file() else ""
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(body + ("" if not body or body.endswith("\n") else "\n") + "\n".join(missing) + "\n", encoding="utf-8")
        return "CARRIED", f"{len(missing)} line(s) appended"
    patch = git(root, "diff", "HEAD", "--", path).stdout
    done = subprocess.run(["git", "-C", str(worktree), "apply", "--3way", "--whitespace=nowarn", "-"], input=patch, capture_output=True, text=True)
    return ("CARRIED", "diff applied with --3way") if done.returncode == 0 else ("LEFT", "diff refused: " + (done.stderr.strip().splitlines() or ["?"])[0][:120])


def plan(root: Path, worktree: Path, only: str | None) -> list[str]:
    rows = changed(root, only)
    if not rows:
        return [f"NOTHING EXAMINED: the primary at {root} has no modified or untracked path" + (f" under {only}" if only else "") + ". A revert would destroy nothing, and nothing needs carrying."]
    out = [f"{len(rows)} path(s) in the primary differ from its HEAD ({sum(k == 'UNTRACKED' for k, _ in rows)} untracked, {sum(k == 'MODIFIED' for k, _ in rows)} modified, {sum(k == 'DELETED' for k, _ in rows)} deleted)"]
    for kind, path in rows:
        plus, additions_only = added_lines(root, kind, path)
        missing = present(worktree, path, plus)
        what = "deletion: not carried" if kind == "DELETED" else (f"{len(plus)} line(s), {len(missing)} not yet in the worktree" + ("" if additions_only else "; edits or deletions: diff applied with --3way"))
        out.append(f"  {kind:<9} {path}  ({what})")
    return out


def run(root: Path, worktree: Path, only: str | None) -> tuple[int, list[str]]:
    rows = changed(root, only)
    if not rows:
        return 0, plan(root, worktree, only)
    report, left = [], 0
    carried = reverted = 0
    for kind, path in rows:
        outcome, detail = carry_one(root, worktree, kind, path)
        if outcome in ("CARRIED", "ALREADY"):
            plus, _ = added_lines(root, kind, path)
            gap = present(worktree, path, plus) if kind != "UNTRACKED" else ([] if (worktree / path).is_file() and (worktree / path).read_bytes() == (root / path).read_bytes() else ["file differs"])
            if gap:
                outcome, detail = "LEFT", f"NOT VERIFIED: {len(gap)} line(s) the primary holds are not in the worktree after the carry"
        if outcome == "LEFT":
            left += 1
            report.append(f"  LEFT      {path}: {detail}")
            continue
        carried += outcome == "CARRIED"
        if kind == "UNTRACKED":
            (root / path).unlink()
        else:
            git(root, "checkout", "HEAD", "--", path)
        reverted += 1
        report.append(f"  {outcome:<9} {path}: {detail}; primary reverted for this path")
    head = f"{len(rows)} path(s) examined: {carried} carried, {reverted} reverted in the primary, {left} left in the primary"
    return (1 if left else 0), [head] + report + (["Left paths are still in the primary: read them, carry them by hand, and do not revert them."] if left else [])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("action", choices=("plan", "run"))
    parser.add_argument("--to", required=True, help="the worktree the lines land from (a linked worktree of this repository)")
    parser.add_argument("--root", default=None, help="the primary checkout (default: the one this tool belongs to)")
    parser.add_argument("--path", default=None, help="only paths starting with this prefix")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve() if args.root else primary_root()
    worktree = Path(args.to).resolve()
    if not (worktree / ".git").exists() or worktree == root:
        print(f"REFUSED: {worktree} is not a worktree other than the primary")
        return 2
    if args.action == "plan":
        print("\n".join(plan(root, worktree, args.path)))
        return 0
    code, lines = run(root, worktree, args.path)
    print("\n".join(lines))
    return code


if __name__ == "__main__":
    sys.exit(main())
