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
  * id-keyed TSVs: append new ids and replace unchanged base rows in place. Leave incompatible headers, deleted rows and
    conflicting edits for review. Check for duplicate ids before reverting the primary.
  * any other modified path, in this order (weekly delta 2026-12-19: the earlier rule looked only at added lines, so a deletion, an edit to a line that exists elsewhere and a binary
    change all read as "already there" and were reverted, and an appended block lost every line that repeats an earlier one):
      - the worktree already holds the primary's bytes: nothing to do;
      - the worktree still holds the primary's base version: the primary's file is copied exactly (edits, deletions, insertions in place, repeated lines, binary);
      - both sides changed the file: a three-way merge in memory (`git merge-file`); a clean merge is written, nothing is written otherwise;
      - conflicting appends can combine only for JSONL event logs with compatible per-id histories. Other conflicts stay in the primary.
  * VERIFY, by count and not by presence: the worktree holds the primary's bytes, or every line the primary added occurs in the worktree at least as often as in the primary's file and
    every line the primary removed occurs no more often than there. Only then is the primary reverted for that path (`git checkout HEAD -- <path>`, or removing the one untracked
    file). Never `reset --hard`, never `clean`, never a path outside the plan.
It does not commit, push or touch the worktree's index: landing stays with `safe_push.py`. A path that did not verify stays in the primary, is named, and the exit code is 1.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from collections import Counter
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


def removed_lines(root: Path, kind: str, path: str) -> list[str]:
    """The lines the primary's HEAD holds that the primary no longer does (empty for an untracked file)."""
    if kind == "UNTRACKED":
        return []
    diff = git(root, "diff", "HEAD", "--unified=0", "--", path).stdout.splitlines()
    return [line[1:] for line in diff if line.startswith("-") and not line.startswith("---")]


def head_bytes(root: Path, path: str) -> bytes | None:
    done = subprocess.run(["git", "-C", str(root), "show", f"HEAD:{path}"], capture_output=True)
    return done.stdout if done.returncode == 0 else None


def unverified(root: Path, worktree: Path, kind: str, path: str) -> str:
    """Why the primary's change is NOT in the worktree, or "" when it is. By count, never by presence: a line that also occurs elsewhere must not stand in for the one that was added."""
    src, dst = root / path, worktree / path
    if not dst.is_file():
        return "the worktree has no such file"
    if dst.read_bytes() == src.read_bytes():
        return ""
    if kind == "UNTRACKED":
        return "the worktree's file differs from the primary's"
    if b"\0" in src.read_bytes():
        return "a binary file whose bytes differ from the primary's"
    plus, _ = added_lines(root, kind, path)
    minus = removed_lines(root, kind, path)
    here = Counter(src.read_text(encoding="utf-8", errors="replace").splitlines())
    there = Counter(dst.read_text(encoding="utf-8", errors="replace").splitlines())
    short = [line for line in dict.fromkeys(plus) if line.strip() and there[line] < here[line]]
    extra = [line for line in dict.fromkeys(minus) if line.strip() and there[line] > here[line]]
    if short or extra:
        return f"{len(short)} added line(s) occur less often in the worktree than in the primary, {len(extra)} removed line(s) are still there"
    return ""


def merged(root: Path, worktree: Path, path: str) -> tuple[int, bytes]:
    """(conflicts, result) of a three-way merge of the worktree's file with the primary's change, in memory: nothing is written. conflicts < 0: the merge could not run."""
    base = head_bytes(root, path)
    if base is None:
        return -1, b""
    with tempfile.TemporaryDirectory(prefix="root-carry-merge-") as tmp:
        ours, old, theirs = Path(tmp) / "worktree", Path(tmp) / "base", Path(tmp) / "primary"
        ours.write_bytes((worktree / path).read_bytes()); old.write_bytes(base); theirs.write_bytes((root / path).read_bytes())
        done = subprocess.run(["git", "merge-file", "-p", str(ours), str(old), str(theirs)], capture_output=True)
    return (done.returncode if 0 <= done.returncode < 128 else -1), done.stdout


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
    primary_text = (root / path).read_text(encoding="utf-8", errors="replace")
    now = _keyed_lines(primary_text)
    head_text = git(root, "show", f"HEAD:{path}").stdout
    head = _keyed_lines(head_text) if head_text else {}
    if now is None and head is None:
        return None
    if now is None or head is None or not (worktree / path).is_file():
        return {"error": "CONFLICT: missing table or invalid id-keyed rows"}
    wt_text = (worktree / path).read_text(encoding="utf-8", errors="replace")
    if not (head_text.partition("\n")[0] == primary_text.partition("\n")[0] == wt_text.partition("\n")[0]):
        return {"error": "CONFLICT: id-keyed table headers differ"}
    wt = _keyed_lines(wt_text)
    if wt is None:
        return {"error": "the worktree's copy has a repeated or empty id, or records that span lines: not carried by id"}
    plan = {"add": [], "replace": [], "already": [], "conflict": [], "deleted": [k for k in head if k not in now]}
    # Replacing rows in place and appending new IDs cannot reproduce a positional edit.
    if not plan["deleted"] and list(now) != list(head) + [k for k in now if k not in head] and list(now) != list(wt):
        return {"error": "CONFLICT: reordered or inserted ids would lose their position"}
    for key, line in now.items():
        if head.get(key) == line:
            continue                                            # not changed in the primary
        if key not in wt:
            plan["conflict" if key in head else "add"].append(key)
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
        if not plan["already"] and (root / path).read_bytes() != (worktree / path).read_bytes():
            return "LEFT", "table order or formatting changed without a row edit"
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


def compatible_append(base: bytes, mine: bytes, theirs: bytes) -> bytes | None:
    """Combine append-only JSONL tails when each shared id has a common event prefix."""
    if not (mine.startswith(base) and theirs.startswith(base)) or (base and not base.endswith(b"\n")):
        return None
    histories = {}
    pending = []
    try:
        for tail, incoming in ((mine[len(base):], False), (theirs[len(base):], True)):
            for line in tail.splitlines(keepends=True):
                key = json.loads(line)["id"]
                if not isinstance(key, str) or not key or not line.endswith(b"\n"):
                    return None
                if not incoming:
                    histories.setdefault(key, []).append(line)
                elif histories.get(key):
                    if histories[key].pop(0) != line:
                        return None
                else:
                    pending.append(line)
    except (ValueError, KeyError, TypeError):
        return None
    return b"".join(pending)


def carry_one(root: Path, worktree: Path, kind: str, path: str) -> tuple[str, str]:
    """(outcome, detail): CARRIED, ALREADY or LEFT with the reason. Writes only inside the worktree."""
    plus, _ = added_lines(root, kind, path)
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
    if not dst.is_file():
        return "LEFT", "the worktree has no such file (deleted or moved on its branch): not carried automatically"
    mine, theirs, base = dst.read_bytes(), src.read_bytes(), head_bytes(root, path)
    if mine == theirs:
        return "ALREADY", "the worktree holds the primary's bytes"
    if base is not None and mine == base:
        dst.write_bytes(theirs)                                 # the worktree did not move on this path: the exact file, not a reconstruction from its added lines
        return "CARRIED", f"copied exactly ({len(plus)} line(s) added, {len(removed_lines(root, kind, path))} removed)"
    if b"\0" in theirs or b"\0" in mine:
        return "LEFT", "CONFLICT: a binary file changed on both sides"
    conflicts, result = merged(root, worktree, path)
    if conflicts == 0:
        if result == mine:
            return "ALREADY", "the worktree already holds the primary's change (three-way merge changes nothing)"
        dst.write_bytes(result)
        return "CARRIED", "merged three-way, no conflict"
    if conflicts > 0 and path.endswith(".jsonl") and base is not None:
        tail = compatible_append(base, mine, theirs)
        if tail == b"":
            return "ALREADY", "the worktree holds the appended events"
        if tail:
            dst.write_bytes(mine + tail)
            return "CARRIED", f"{len(tail.splitlines())} event(s) appended"
    return "LEFT", ("CONFLICT: both sides changed the same lines (nothing written to this file)" if conflicts > 0 else "the three-way merge could not run (nothing written to this file)")


def plan(root: Path, worktree: Path, only: str | None) -> list[str]:
    rows = changed(root, only)
    if not rows:
        return [f"NOTHING EXAMINED: the primary at {root} has no modified or untracked path" + (f" under {only}" if only else "") + ". A revert would destroy nothing, and nothing needs carrying."]
    out = [f"{len(rows)} path(s) in the primary differ from its HEAD ({sum(k == 'UNTRACKED' for k, _ in rows)} untracked, {sum(k == 'MODIFIED' for k, _ in rows)} modified, {sum(k == 'DELETED' for k, _ in rows)} deleted)"]
    for kind, path in rows:
        plus, additions_only = added_lines(root, kind, path)
        missing = present(worktree, path, plus)
        keyed = keyed_plan(root, worktree, path) if kind == "MODIFIED" else None
        if keyed is not None and "error" in keyed:
            out.append(f"  MODIFIED  {path}  ({keyed['error']})")
            continue
        if keyed is not None:
            out.append(f"  MODIFIED  {path}  (id-keyed table, carried by id: {len(keyed['add'])} to add, {len(keyed['replace'])} to replace, {len(keyed['already'])} already there, "
                       f"{len(keyed['conflict'])} CONFLICT{': ' + ', '.join(keyed['conflict'][:6]) if keyed['conflict'] else ''}, {len(keyed['deleted'])} deleted in the primary)")
            continue
        what = "deletion: not carried" if kind == "DELETED" else (f"{len(plus)} line(s), {len(missing)} not yet in the worktree" + ("" if additions_only else f"; {len(removed_lines(root, kind, path))} line(s) removed or edited: exact copy or three-way merge"))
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
            gap = unverified(root, worktree, kind, path)
            dup = duplicate_ids(worktree, path)
            if gap:
                outcome, detail = "LEFT", f"NOT VERIFIED: {gap} (read the worktree's file too: the carry may have written to it)"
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
