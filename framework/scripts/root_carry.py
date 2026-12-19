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
  * an id-keyed TSV (first header cell `id`, one record per line) is carried BY ID, never by line: a row the primary changed is added when the id is absent, replaced in place when the
    worktree still holds the base row, already there when identical, and a CONFLICT when the worktree's row differs from both (both sides edited that id): nothing is written to the file,
    the ids are named, exit 1; after the carry no id may occur twice in the worktree file (ADV-671/2026-12-19: a line-wise carry made two RP-062 rows);
  * modified by additions only (the shape of every ledger the host appends to): the added lines the worktree lacks are appended, in order; a line already there is not added twice;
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


def _keyed_lines(text: str) -> dict[str, str] | None:
    """id -> line for a TSV whose header's first cell is `id` and whose records are one per line; None when the file is not of that shape."""
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    if not lines or lines[0].split("\t")[0] != "id":
        return None
    out: dict[str, str] = {}
    for line in lines[1:]:
        key = line.split("\t")[0]
        if key in out or not key or line.count("\"") % 2:   # a repeated id, an empty id, or an unbalanced quote (a record that spans lines)
            return None
        out[key] = line
    return out


def keyed_plan(root: Path, worktree: Path, path: str) -> dict | None:
    """For an id-keyed TSV: what the primary changed, by id, against what the worktree holds. None when the path is not an id-keyed TSV in the primary."""
    if not path.endswith(".tsv") or not (root / path).is_file():
        return None
    now = _keyed_lines((root / path).read_text(encoding="utf-8", errors="replace"))
    if now is None:
        return None
    head_text = git(root, "show", f"HEAD:{path}").stdout
    head = _keyed_lines(head_text) if head_text else {}
    if head is None:
        return None
    wt_text = (worktree / path).read_text(encoding="utf-8", errors="replace") if (worktree / path).is_file() else ""
    wt = _keyed_lines(wt_text) if wt_text else {}
    if wt is None:
        return {"error": "the worktree's copy has a repeated or empty id, or records that span lines: not carried by id"}
    plan = {"add": [], "replace": [], "already": [], "conflict": [], "deleted": [k for k in head if k not in now]}
    for key, line in now.items():
        if head.get(key) == line:
            continue                                            # not changed in the primary
        if key not in wt:
            plan["add"].append(key)
        elif wt[key] == line:
            plan["already"].append(key)
        elif key in head and wt[key] == head[key]:
            plan["replace"].append(key)
        else:
            plan["conflict"].append(key)                        # the worktree's row differs from both the primary's and its base: both sides edited this id
    plan["now"], plan["wt_lines"] = now, wt_text
    return plan


def carry_keyed(root: Path, worktree: Path, path: str, plan: dict) -> tuple[str, str]:
    if "error" in plan:
        return "LEFT", plan["error"]
    if plan["conflict"] or plan["deleted"]:
        why = []
        if plan["conflict"]:
            why.append("CONFLICT, both sides changed id(s) " + ", ".join(plan["conflict"][:8]))
        if plan["deleted"]:
            why.append("row(s) deleted in the primary: " + ", ".join(plan["deleted"][:8]))
        return "LEFT", "; ".join(why) + " (nothing written to this file)"
    if not plan["add"] and not plan["replace"]:
        return "ALREADY", f"every changed id is already in the worktree ({len(plan['already'])})"
    dst = worktree / path
    lines = plan["wt_lines"].split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    for key in plan["replace"]:
        lines = [plan["now"][key] if ln.split("\t")[0] == key else ln for ln in lines]
    lines += [plan["now"][key] for key in plan["add"]]
    dst.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return "CARRIED", f"by id: {len(plan['add'])} added, {len(plan['replace'])} replaced in place"


def duplicate_ids(worktree: Path, path: str) -> list[str]:
    """Ids that occur more than once in a worktree TSV keyed by `id` (the failure this carry must never create)."""
    f = worktree / path
    if not path.endswith(".tsv") or not f.is_file():
        return []
    rows = f.read_text(encoding="utf-8", errors="replace").split("\n")
    if not rows or rows[0].split("\t")[0] != "id":
        return []
    seen, dup = set(), []
    for line in rows[1:]:
        key = line.split("\t")[0]
        if key and key in seen and key not in dup:
            dup.append(key)
        seen.add(key)
    return dup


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
    keyed = keyed_plan(root, worktree, path)
    if keyed is not None:
        return carry_keyed(root, worktree, path, keyed)         # an id-keyed table is carried by id: a changed row is not a new line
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
        keyed = keyed_plan(root, worktree, path) if kind == "MODIFIED" else None
        if keyed is not None and "error" not in keyed:
            out.append(f"  MODIFIED  {path}  (id-keyed table, carried by id: {len(keyed['add'])} to add, {len(keyed['replace'])} to replace, {len(keyed['already'])} already there, "
                       f"{len(keyed['conflict'])} CONFLICT{': ' + ', '.join(keyed['conflict'][:6]) if keyed['conflict'] else ''}, {len(keyed['deleted'])} deleted in the primary)")
            continue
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
            dup = duplicate_ids(worktree, path)
            if gap:
                outcome, detail = "LEFT", f"NOT VERIFIED: {len(gap)} line(s) the primary holds are not in the worktree after the carry"
            if dup:
                outcome, detail = "LEFT", f"NOT VERIFIED: id(s) {', '.join(dup[:8])} occur more than once in the worktree after the carry"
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
