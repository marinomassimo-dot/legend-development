#!/usr/bin/env python3
"""What is not on `main`, and how old is it — the weekly hygiene report of LEGEND_CORE §21e.

Under `DEC-20260905-AGILE-HARNESS-MODE` a worktree is a place to work during a task, never a
place to keep work: every author lands its own task branch on `main` at task end and deletes
it, and nothing stays unmerged at rest. A rule like that is only as real as the instrument
that shows when it is broken, and before this script existed the fact was invisible — on
2026-09-05 six actor branches carried 291 commits that were not in the model, some of them
for over two weeks, and the repository had diagnosed the condition three times without
anyone being able to list it in one command.

This is a REPORT, not a gate. It never mutates anything, it never exits non-zero on what it
finds (only on a git it cannot talk to), and it ends with the landing recipe rather than
with a verdict — Harness Engineering runs it every Monday and acts on the table.

Classes, one per branch:

  MAIN                          the integration branch itself
  PRESERVED_BACKUP              backup/* history, visible but outside the task-landing rule
  LAND_OVERDUE                  ahead of main, and older than --max-age-days (default 1)
  IN_PROGRESS                   ahead of main, within the age limit
  DELETE_READY                  nothing ahead of main, not checked out anywhere
  DELETE_BLOCKED_CHECKED_OUT    nothing ahead of main, but a worktree has it checked out

Usage:
  python3 framework/scripts/branch_hygiene.py                 # markdown report
  python3 framework/scripts/branch_hygiene.py --json          # same data, machine-readable
  python3 framework/scripts/branch_hygiene.py --max-age-days 3 --exclude-pattern '^codex/'
  python3 framework/scripts/branch_hygiene.py --removal      # what would keep each linked worktree

`--removal` adds, per linked worktree, every reason found to keep it: HEAD not on the base, a changed or
untracked file, an ignored file other than a regenerable cache (`git worktree remove` deletes ignored
files WITHOUT asking), a lock, a process working in it or naming it, a window launched there that wrote its
transcript in the last 24 hours, or in the last 6 when the window handed its mandate over (a transcript there
wrote MANDATE_RELEASED and none still holds a MANDATE_BOUND; ADV decision of 2026-11-25). It removes nothing. It cannot see a window that works in a worktree it was
not launched in, so an owner is still asked; and the act is `git worktree remove <path>`, never `--force`.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional

from mandate_continuity import marker_states
from tmp_clone_report import is_regenerable, process_holders

# keep-age, in hours since the last transcript write, of a window that released its mandate; any other window keeps 24
RELEASED_IDLE_HOURS = 6.0

MAIN = "MAIN"
LAND_OVERDUE = "LAND_OVERDUE"
IN_PROGRESS = "IN_PROGRESS"
DELETE_READY = "DELETE_READY"
DELETE_BLOCKED_CHECKED_OUT = "DELETE_BLOCKED_CHECKED_OUT"
PRESERVED_BACKUP = "PRESERVED_BACKUP"

CLASS_ORDER = (LAND_OVERDUE, IN_PROGRESS, DELETE_BLOCKED_CHECKED_OUT, DELETE_READY,
               PRESERVED_BACKUP, MAIN)


class GitError(RuntimeError):
    pass


def git(args: List[str], cwd: Path) -> str:
    result = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, text=True)
    if result.returncode != 0:
        # `git merge` writes its conflict diagnostic to STDOUT; a stderr-only message
        # ended at the colon with no cause when task_close reported a conflict.
        detail = " | ".join(s for s in (result.stderr.strip(), result.stdout.strip()) if s)
        raise GitError(f"git {' '.join(args)}: {detail}")
    return result.stdout


def repo_root(start: Path) -> Path:
    return Path(git(["rev-parse", "--show-toplevel"], start).strip())


def worktrees(root: Path, count_dirty: bool = True) -> List[Dict[str, object]]:
    """`git worktree list --porcelain`, plus a dirty count per checkout that still exists.

    The count is one `git status` per checkout, almost all of the cost of this call: a caller that never reads
    `dirty` passes `count_dirty=False` and gets None there (measured 2026-12-07: 32 s for 29 checkouts, paid twice
    by every landing)."""
    out: List[Dict[str, object]] = []
    current: Dict[str, object] = {}
    for line in git(["worktree", "list", "--porcelain"], root).splitlines():
        if not line.strip():
            if current:
                out.append(current)
                current = {}
            continue
        key, _, value = line.partition(" ")
        if key == "worktree":
            current = {"path": value, "branch": None, "head": None}
        elif key == "HEAD":
            current["head"] = value
        elif key == "branch":
            current["branch"] = value.replace("refs/heads/", "", 1)
        elif key == "detached":
            current["branch"] = None
        elif key == "locked":
            current["locked"] = value or True
        elif key == "prunable":
            # git's own verdict that only stale metadata remains; reported, never acted on.
            current["prunable"] = value or True
    if current:
        out.append(current)
    for entry in out:
        path = Path(str(entry["path"]))
        if not path.exists():
            entry["missing"] = True
            entry["dirty"] = None
            continue
        entry["missing"] = False
        if not count_dirty:
            entry["dirty"] = None
            continue
        try:
            porcelain = git(["status", "--porcelain"], path)
            entry["dirty"] = len([ln for ln in porcelain.splitlines() if ln.strip()])
        except GitError:
            entry["dirty"] = None
    return out


REMOTE_BASES = ("development/main", "origin/main")


def _ref_exists(root: Path, ref: str) -> bool:
    try:
        git(["rev-parse", "--verify", "-q", ref], root)
        return True
    except GitError:
        return False


def _is_ancestor(root: Path, older: str, newer: str) -> bool:
    try:
        git(["merge-base", "--is-ancestor", older, newer], root)
        return True
    except GitError:
        return False


def resolve_base(root: Path, requested: Optional[str] = None) -> Dict[str, str]:
    """The integration ref the report compares with, and a sentence saying which and why.

    The root checkout's local `main` is not what other actors landed on: it lags whenever
    nobody updated it, and on 2026-11-24 it was 449 commits behind `development/main`, so the
    report called 25 branches LAND_OVERDUE and 7 DELETE_READY where the truth was 0 and 37.
    Unless a base is named, the base is the furthest-ahead of local `main` and the
    remote-tracking `development/main` / `origin/main` along one line of history; a remote
    ref that is not a descendant of the base is ignored only while local `main` has at least
    as many commits of its own as the remote has beyond it (an unpushed local `main`); when
    the two have diverged and the remote is further ahead, the remote is the base and the note
    names the local-only commits, which stay unlanded and are never hidden (2026-12-06: a
    local `main` holding 2 unpushed commits and 2,543 behind made every worktree read 'HEAD not
    on main' and 108 branches LAND_OVERDUE, 47 against the remote). With no remote ref at all
    the base is local `main`, exactly as before."""
    if requested:
        return {"ref": requested, "note": f"base `{requested}` (named with --main)"}
    best = "main" if _ref_exists(root, "main") else ""
    for cand in REMOTE_BASES:
        if not _ref_exists(root, f"refs/remotes/{cand}"):
            continue
        if not best or _is_ancestor(root, best, f"refs/remotes/{cand}"):
            best = cand
    if best == "main":
        # No remote descends from local main. A diverged remote that is clearly further ahead
        # is still where the other actors landed; pick the furthest of them.
        diverged = ""
        beyond = 0
        for cand in REMOTE_BASES:
            ref = f"refs/remotes/{cand}"
            if not _ref_exists(root, ref):
                continue
            ahead = int(git(["rev-list", "--count", f"main..{ref}"], root).strip())
            if ahead > beyond:
                diverged, beyond = cand, ahead
        if diverged:
            own = int(git(["rev-list", "--count", f"{diverged}..main"], root).strip())
            if beyond > own:
                return {"ref": diverged,
                        "note": (f"base `{diverged}` (local `main` has diverged: {own} commit(s) "
                                 f"of its own are not on it, {beyond} landed there that `main` "
                                 f"lacks; those {own} are unlanded: see "
                                 f"`git log {diverged}..main`)")}
    if not best:
        return {"ref": "main", "note": "base `main` (no local or remote-tracking main found)"}
    if best == "main":
        return {"ref": "main", "note": "base `main` (local; no remote-tracking main ahead of it)"}
    if _ref_exists(root, "main"):
        lag = git(["rev-list", "--count", f"main..{best}"], root).strip()
        return {"ref": best, "note": f"base `{best}` (local `main` is {lag} commit(s) behind it)"}
    return {"ref": best, "note": f"base `{best}` (there is no local `main`)"}


def ahead_behind(root: Path, main: str) -> Dict[str, str]:
    """`<ahead> <behind>` of every local branch from ONE git call (git 2.41+); empty on an older git, and the
    caller then asks branch by branch as before."""
    try:
        listing = git(["for-each-ref", f"--format=%(refname:short)%09%(ahead-behind:{main})", "refs/heads"], root)
    except GitError:
        return {}
    return dict(line.split("\t", 1) for line in listing.splitlines() if "\t" in line)


def branches(root: Path, main: str, now: dt.datetime) -> List[Dict[str, object]]:
    rows: List[Dict[str, object]] = []
    listing = git(["for-each-ref", "--format=%(refname:short)%09%(committerdate:iso-strict)",
                   "refs/heads"], root)
    counted = ahead_behind(root, main)
    for line in listing.splitlines():
        if not line.strip():
            continue
        name, _, date = line.partition("\t")
        # `iso-strict` writes a trailing `Z` for UTC, which `fromisoformat` accepts only
        # from Python 3.11; the explicit offset is understood everywhere.
        when = dt.datetime.fromisoformat(date.strip().replace("Z", "+00:00"))
        if when.tzinfo is None:
            when = when.replace(tzinfo=dt.timezone.utc)
        age_seconds = max(0, (now - when).total_seconds())
        age_days = int(age_seconds // 86400)
        # Local `main` under a remote-tracking base is counted like any branch: how far it lags is the reason the
        # base was chosen.
        if name == main:
            behind = ahead = 0
        elif name in counted:
            ahead, behind = (int(n) for n in counted[name].split())
        else:
            counts = git(["rev-list", "--left-right", "--count", f"{main}...{name}"], root)
            left, _, right = counts.strip().partition("\t")
            behind, ahead = int(left or 0), int(right or 0)
        rows.append({"branch": name, "ahead": ahead, "behind": behind,
                     "last_commit": when.isoformat(), "age_days": age_days,
                     "age_seconds": age_seconds})
    return rows


def classify(rows: List[Dict[str, object]], trees: List[Dict[str, object]],
             main: str, max_age_days: int) -> List[Dict[str, object]]:
    checked_out = {str(t["branch"]): str(t["path"]) for t in trees if t.get("branch")}
    for row in rows:
        name = str(row["branch"])
        row["checked_out_at"] = checked_out.get(name)
        if name == main or name == "main":
            row["class"] = MAIN
        elif name.startswith("backup/"):
            # Preserved history is not a task awaiting landing. Keep its divergence and
            # worktree visible; neither age nor ancestry makes it safe to land or delete.
            row["class"] = PRESERVED_BACKUP
        elif int(row["ahead"]) > 0:
            elapsed = float(row.get("age_seconds", float(row["age_days"]) * 86400))
            row["class"] = LAND_OVERDUE if elapsed > max_age_days * 86400 else IN_PROGRESS
        elif row["checked_out_at"]:
            row["class"] = DELETE_BLOCKED_CHECKED_OUT
        else:
            row["class"] = DELETE_READY
    rows.sort(key=lambda r: (CLASS_ORDER.index(str(r["class"])), -int(r["age_days"]),
                             str(r["branch"])))
    return rows


def totals_line(rows: List[Dict[str, object]]) -> str:
    n = len(rows)
    ahead = sum(int(r["ahead"]) for r in rows)
    overdue = sum(1 for r in rows if r["class"] == LAND_OVERDUE)
    ready = sum(1 for r in rows if r["class"] == DELETE_READY)
    preserved = sum(1 for r in rows if r["class"] == PRESERVED_BACKUP)
    return (f"{n} branches · {ahead} ahead-of-main commits total · "
            f"{overdue} LAND_OVERDUE · {ready} DELETE_READY"
            + (f" · {preserved} PRESERVED_BACKUP" if preserved else ""))


def landing_recipe(root: Path) -> str:
    return "\n".join([
        "```",
        "# In your clean task worktree, after committing the task:",
        "python3 framework/scripts/task_close.py",
        "# Keeps the worktree detached; --remove-worktree also removes the worktree, and is",
        "# refused while it holds untracked OR ignored files, or is locked.",
        "# Sequence performed by the command (a conflicting merge is aborted, main unchanged):",
        "# git -C <checkout-holding-main> merge --no-ff --no-edit --no-overwrite-ignore refs/heads/<branch>",
        "# git switch --detach HEAD                       # in the task worktree",
        "# git -C <checkout-holding-main> branch -d <branch>   # after verifying ancestry in main",
        "```",
    ])


def worktree_state(tree: Dict[str, object]) -> str:
    """One word per worktree. PRUNABLE is git's own verdict: the checkout is gone and only
    its metadata remains, which `git worktree prune` removes. Nothing here deletes anything."""
    if tree.get("prunable"):
        reason = tree["prunable"]
        return "PRUNABLE" + (f" ({reason})" if isinstance(reason, str) else "")
    if tree.get("missing"):
        return "MISSING"
    return "dirty" if tree.get("dirty") else "clean"


def name_holder(holder: str) -> str:
    """`123 (cwd)` -> `123 chrome (cwd)`; the name is left out when the process has gone."""
    pid, _, how = holder.partition(" ")
    try:
        return f"{pid} {Path('/proc', pid, 'comm').read_text().strip()} {how}"
    except OSError:
        return holder


def released_window(transcripts: List[Path]) -> bool:
    """At least one session launched here released a mandate and none of them still holds one."""
    states = [state for t in transcripts for state in marker_states(t).values()]
    return "RELEASED" in states and "BOUND" not in states


def removal_blockers(root: Path, tree: Dict[str, object], base: str, projects_dir: Path,
                     now: dt.datetime, idle_hours: float = 24.0) -> List[str]:
    """Every reason found to keep one linked worktree. An empty list is "nothing found", not an order to remove."""
    if tree.get("missing") or tree.get("prunable"):
        return ["no checkout on disk: `git worktree prune`, not remove"]
    path = Path(str(tree["path"]))
    blockers = ["locked"] if tree.get("locked") else []
    ancestor = subprocess.run(["git", "merge-base", "--is-ancestor", str(tree["head"]), base],
                              cwd=str(root), capture_output=True, text=True)
    if ancestor.returncode != 0:
        blockers.append(f"HEAD not on {base}")
    try:
        status = git(["--no-optional-locks", "status", "--porcelain", "--ignored"], path).splitlines()
    except GitError:
        return blockers + ["git status failed"]
    changed = [ln for ln in status if ln.strip() and not ln.startswith("!!")]
    ignored = [ln[3:] for ln in status if ln.startswith("!!") and not is_regenerable(ln[3:])]
    if changed:
        blockers.append(f"{len(changed)} changed or untracked")
    if ignored:
        blockers.append(f"{len(ignored)} ignored, deleted silently by remove: {', '.join(ignored[:3])}")
    holders = process_holders(path)
    if holders:
        # those working inside first: they are what a removal would pull the ground from
        named = [name_holder(h) for h in sorted(holders, key=lambda h: not h.endswith("(cwd)"))]
        blockers.append(f"{len(holders)} process(es): {', '.join(named[:8])}" + (f" and {len(named) - 8} more" if len(named) > 8 else ""))
    # the folder Claude Code keeps a worktree's transcripts in: the path with every other character as "-"
    transcripts = list((projects_dir / re.sub(r"[^A-Za-z0-9]", "-", str(path))).glob("*.jsonl"))
    stamps = [t.stat().st_mtime for t in transcripts]
    if stamps and (now.timestamp() - max(stamps)) / 3600 < idle_hours and released_window(transcripts):
        idle_hours = min(idle_hours, RELEASED_IDLE_HOURS)
    if stamps and (now.timestamp() - max(stamps)) / 3600 < idle_hours:
        eligible = dt.datetime.fromtimestamp(max(stamps) + idle_hours * 3600, dt.timezone.utc)
        blockers.append(f"a window launched here wrote {(now.timestamp() - max(stamps)) / 3600:.1f} h ago (keep-age {idle_hours:g} h), "
                        f"eligible after {eligible:%Y-%m-%dT%H:%MZ} if it writes no more")
    return blockers


def removal_rows(root: Path, trees: List[Dict[str, object]], base: str, projects_dir: Path,
                 now: Optional[dt.datetime] = None) -> List[Dict[str, object]]:
    now = now or dt.datetime.now(dt.timezone.utc)
    # git lists the primary checkout first; it is never a candidate
    return [{"path": t["path"], "keep": removal_blockers(root, t, base, projects_dir, now)} for t in trees[1:]]


def render_removal(rows: List[Dict[str, object]]) -> str:
    lines = ["## Removal check", "", "| worktree | reasons to keep it |", "|---|---|"]
    for r in sorted(rows, key=lambda r: (bool(r["keep"]), str(r["path"]))):
        lines.append(f"| {r['path']} | {'; '.join(r['keep']) or 'none found'} |")
    lines += ["", "Nothing was removed. A window working here but launched elsewhere is not seen: ask the owner. "
              "The act is `git worktree remove <path>`, never `--force`.", ""]
    return "\n".join(lines)


def render_markdown(root: Path, rows: List[Dict[str, object]],
                    trees: List[Dict[str, object]], max_age_days: int, base_note: str = "") -> str:
    lines = [f"# Branch hygiene — {root}", "",
             *([f"Compared with: {base_note}.", ""] if base_note else []),
             f"Rule: LEGEND_CORE §21e · a branch ahead of `main` for more than "
             f"{max_age_days} day(s) is LAND_OVERDUE.", "",
             "`backup/*` refs preserve history: their divergence stays visible, but they are "
             "not task branches to land or delete.", "",
             "| class | branch | ahead | behind | age (days) | last commit | checked out at |",
             "|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['class']} | `{r['branch']}` | {r['ahead']} | {r['behind']} | "
                     f"{r['age_days']} | {str(r['last_commit'])[:10]} | "
                     f"{r['checked_out_at'] or '—'} |")
    lines += ["", f"**{totals_line(rows)}**", "", "## Worktrees", "",
              "| path | branch | dirty files | state |", "|---|---|---|---|"]
    for t in trees:
        state = worktree_state(t)
        dirty = "?" if t.get("dirty") is None else str(t.get("dirty"))
        lines.append(f"| {t['path']} | `{t.get('branch') or '(detached)'}` | {dirty} | {state} |")
    stale = [t for t in trees if t.get("prunable")]
    if stale:
        lines += ["", f"{len(stale)} worktree entr{'y is' if len(stale) == 1 else 'ies are'} "
                  "stale metadata only (git reports them prunable). Nothing was removed; "
                  "`git worktree prune` clears exactly these."]
    lines += ["", "## Landing recipe", "", landing_recipe(root), ""]
    return "\n".join(lines)


def build_report(root: Path, main: Optional[str], max_age_days: int, include: Optional[str],
                 exclude: Optional[str], now: Optional[dt.datetime] = None,
                 count_dirty: bool = True) -> Dict[str, object]:
    now = now or dt.datetime.now(dt.timezone.utc)
    base = resolve_base(root, main)
    main = base["ref"]
    trees = worktrees(root, count_dirty)
    rows = branches(root, main, now)
    if include:
        rows = [r for r in rows if re.search(include, str(r["branch"])) or r["branch"] == main]
    if exclude:
        rows = [r for r in rows if not re.search(exclude, str(r["branch"])) or r["branch"] == main]
    rows = classify(rows, trees, main, max_age_days)
    return {"root": str(root), "main": main, "base_note": base["note"],
            "max_age_days": max_age_days,
            "generated": now.isoformat(), "branches": rows, "worktrees": trees,
            "totals": totals_line(rows) + f" · {base['note']}", "landing_recipe": landing_recipe(root)}


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=".", help="any path inside the repository")
    parser.add_argument("--main", default=None,
                        help="the integration ref (default: the furthest-ahead of local main and "
                             "the remote-tracking development/main or origin/main; the report "
                             "says which it used)")
    parser.add_argument("--max-age-days", type=int, default=1,
                        help="a branch ahead of main and older than this is LAND_OVERDUE")
    parser.add_argument("--include-pattern", default=None, help="regex; keep matching branches")
    parser.add_argument("--exclude-pattern", default=None, help="regex; drop matching branches")
    parser.add_argument("--json", action="store_true", help="emit JSON instead of markdown")
    parser.add_argument("--removal", action="store_true",
                        help="also report, per linked worktree, every reason found to keep it; removes nothing")
    parser.add_argument("--projects-dir", default="~/.claude/projects",
                        help="with --removal: where the windows' transcripts are")
    args = parser.parse_args(argv)
    try:
        root = repo_root(Path(args.root).resolve())
        report = build_report(root, args.main, args.max_age_days,
                              args.include_pattern, args.exclude_pattern)
        if args.removal:
            report["removal"] = removal_rows(root, list(report["worktrees"]), str(report["main"]),
                                             Path(args.projects_dir).expanduser())
    except GitError as exc:
        print(f"branch_hygiene: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(render_markdown(root, list(report["branches"]), list(report["worktrees"]),
                              args.max_age_days, str(report["base_note"])))
        if args.removal:
            print(render_removal(report["removal"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
