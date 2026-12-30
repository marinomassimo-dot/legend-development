#!/usr/bin/env python3
"""Land a committed, verified task, detach its worktree and safely delete its branch.

Run from your own task worktree after the required checks (LEGEND_CORE §21e).
The default keeps that worktree for the next task. --remove-worktree is for a closed chat
and is refused while the worktree holds untracked OR other ignored files, or is locked. Python bytecode caches (`__pycache__/`, `*.pyc`) are the one ignored material that does not count: they are regenerable, `git worktree remove` deletes them with the worktree, and without this exception every worktree that ever ran a test refused removal.
On success it prints `MERGED_MAIN <full object ID>` before `TASK_CLOSED`: the identity to compare
when verifying "the tested commit is the one about to be pushed" — the full ID, never a prefix and
never a hash typed from an abbreviated display.

A task may be cut from `origin/main` rather than from a local `main` that carries other actors'
unpublished commits (`git worktree add --no-track -b task/<id> <path> origin/main`); it lands the
same way. After landing, a `PUSH_NOTE` on stderr lists the commits a push of main would publish
that this task did not make — information for the pusher, never a refusal.

No staging, force, stash, reset, push or conflict resolution is performed. A merge that
conflicts is aborted so the checkout holding main stays exactly as it was; the task branch
and worktree are kept, and the repair is made on the task side before retrying.

Before landing, the committed generated surfaces are verified against the EXACT merge result
(`candidate_tree_freshness.py`): only the checks whose inputs the landing changes run, and a
STALE surface refuses the landing with its regeneration commands — H0 (2026-09-24) found four
surfaces stale because direct landings changed their inputs and nothing on that path looked.
A merge result whose only defect is a STALE surface lands, and the surfaces are then
regenerated ON MAIN and committed alone (`candidate_tree_freshness.regenerate_and_commit`):
a task branch never regenerates the shared surfaces, because there they bake in a peer's
in-flight inputs or conflict at the next landing (N3, metabolic batch 2026-10-19). If that
regeneration fails the landing stands, the reason is printed and the exit status is 3. An
unverifiable surface (CHECK_ERROR) still refuses; its override is a stated reason,
`--stale-surfaces-because "<why>"`, which is printed.

When NO worktree holds main (2026-11-28: the root checkout is detached and actors publish with
`safe_push.py`), nothing can be merged here. The tool then only CLOSES: if the task tip is already
in a remote-tracking `refs/remotes/<remote>/main` it detaches the worktree, deletes the branch
(and, with `--remove-worktree`, the worktree) and prints `PUBLISHED_IN <ref> <full ID>`; otherwise
it refuses and names the `safe_push.py` command to run first. It fetches and pushes nothing.
"""
from __future__ import annotations

import argparse
import json
import re
import os
import shlex
import subprocess
import sys
from pathlib import Path

from branch_hygiene import GitError, git, repo_root, worktrees
import candidate_tree_freshness as freshness


CACHE_ONLY = re.compile(r"^!! (?:.*/)?__pycache__/$|^!! .*\.pyc$")     # regenerable bytecode: not "material" a removal must preserve


def clean(path: Path, include_ignored: bool = False) -> None:
    flags = ["status", "--porcelain", "--untracked-files=all", "--ignore-submodules=none"]
    if include_ignored:
        flags.append("--ignored")
    state = git(flags, path).strip()
    if include_ignored and state:
        state = "\n".join(line for line in state.splitlines() if not CACHE_ONLY.match(line.rstrip())).strip()
    if state:
        # 🔴 THE REFUSAL NAMES THE PATHS, because the directory alone does not say what to do.
        # On 2026-09-28 one untracked file in the root checkout — another actor's in-progress
        # weekly scout — blocked every actor's landing, and "checkout is not clean: <root>" cost
        # two rounds of guessing before the path was found. The guard itself is unchanged: any
        # untracked file still refuses, because a merge into a checkout holding one can clobber
        # a path the incoming commits add. Only the diagnosis is added.
        # NOT stripped: the two leading columns are the status (` M` unstaged, `M ` staged,
        # `??` untracked), and stripping them made an unstaged and a staged edit read alike.
        entries = [line.rstrip() for line in git(flags, path).splitlines() if line.strip()]
        shown = "\n".join(f"  {entry}" for entry in entries[:10])
        more = f"\n  (+{len(entries) - 10} more)" if len(entries) > 10 else ""
        raise GitError(
            f"checkout is not clean: {path} — {len(entries)} entry(ies) "
            f"(`git status --porcelain`: XY path):\n{shown}{more}\n"
            "A `??` path may be another actor's work in progress, and this check cannot tell "
            "that from a path you forgot. If it is theirs, the remedy is theirs and it is one of "
            "two: commit it on the branch it belongs to, or move it to their own worktree. Not a "
            "stash — that takes it out of their working tree, which is a disposal, not a "
            "preservation. If it is yours, commit it on your task branch.")
    for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply"):
        location = Path(git(["rev-parse", "--git-path", marker], path).strip())
        if not location.is_absolute():
            location = path / location
        if location.exists():
            raise GitError(f"unfinished Git operation ({marker}): {path}")


def warn_parallel_leads(destination, base, tip, path):
    """Only for changed discovery ledgers. Surface colliding new IDs even on dry run."""
    from discovery_lead import HEADING

    def additions(ref):
        patch = git(["diff", "--no-ext-diff", "-U0", base, ref, "--", path], destination)
        added = {HEADING.match(line[1:]).groups(): line[1:] for line in patch.splitlines()
                 if line.startswith("+") and HEADING.match(line[1:])}
        removed = {m.groups() for line in patch.splitlines() if line.startswith("-")
                   and (m := HEADING.match(line[1:]))}
        return {key: value for key, value in added.items() if key not in removed}

    here, other = additions("HEAD"), additions(tip)
    for key in sorted(here.keys() & other.keys()):
        if here[key] != other[key]:
            print(f"Review DL-{key[0]}-{key[1]} in {path} before landing. "
                  "Stage specs, assign on main and reconcile links.", file=sys.stderr)


def warn_open_queues(destination: Path, tip: str, changed: list[str]) -> None:
    """Inspect only incoming task blobs. Never evaluate unblock conditions or edit a queue."""
    for path in changed:
        if not re.fullmatch(r"ledger/tasks/[^/]+/[^/]+\.json", path):
            continue
        from mandate_continuity import load_active_queues
        try:
            record = json.loads(git(["cat-file", "blob", f"{tip}:{path}"], destination))
            if not isinstance(record, dict) or "COMPLETE" not in (
                    record.get("CURRENT_STATE"), record.get("MANDATE_STATE")):
                continue
            if not load_active_queues(record):
                continue
            reason = "task marked COMPLETE with an open queue"
        except GitError:
            continue  # Deleted on this branch.
        except (ValueError, RecursionError):
            reason = "cannot verify queue state"
        print(f"Review {reason} before landing. Run python3 framework/scripts/"
              f"mandate_continuity.py status --record {shlex.quote(path)}", file=sys.stderr)


def protect_ignored(destination: Path, tip: str) -> list[str]:
    """Check ignored files and directory/file collisions before Git touches main.

    --no-overwrite-ignore alone does not protect every non-fast-forward merge strategy.
    Collapse ignored directories so local caches and nested worktrees are not traversed.
    """
    ignored = git(["ls-files", "--others", "--ignored", "--exclude-standard",
                   "--directory", "-z"], destination).split("\0")
    base = git(["merge-base", "HEAD", tip], destination).strip()
    changed = git(["diff", "--name-only", "--no-renames", "-z", base, tip], destination).split("\0")
    for path in changed:
        if path.endswith("/research/discovery_ledger_current.md") and base != tip:
            warn_parallel_leads(destination, base, tip, path)
    for local in filter(None, ignored):
        local = local.rstrip("/")
        for target in filter(None, changed):
            if local == target or target.startswith(local + "/") or local.startswith(target + "/"):
                raise GitError(f"landing would overlap ignored material on main: {local}")
    return changed


class LandedButNotRegenerated(GitError):
    """The task landed; regenerating the stale surfaces on main afterwards failed."""


def check_freshness(source: Path, tip: str, main_sha: str,
                    stale_because: str | None) -> list:
    """Return the STALE surfaces of the merge result, to regenerate on main after landing.

    Refuses an UNVERIFIABLE merge result (CHECK_ERROR) unless told why. A conflicted
    candidate is not judged here: the merge itself refuses it, naming the path.
    """
    try:
        report = freshness.evaluate(source, mode="merge", tip=tip, base=main_sha)
    except freshness.CandidateError as exc:
        if "conflicts" in str(exc):
            return
        report_text, code = f"candidate_tree_freshness: {exc}", 2
    else:
        report_text, code = freshness.render(report), report.exit_code
    if code == 0:
        checked = sum(r.status == freshness.FRESH for r in report.results)
        verdict = (f"FRESH on the merge result ({checked} checked" if checked
                   else "not affected by this landing (none checked")
        print(f"task_close: generated surfaces {verdict}, {report.seconds:.1f}s)",
              file=sys.stderr)
        return []
    if stale_because and stale_because.strip():
        print(f"task_close: landing although the merge result is not fresh, because: "
              f"{stale_because.strip()}\n{report_text}", file=sys.stderr)
        return []
    if code == 1:
        stale = report.stale()
        print(f"task_close: {len(stale)} generated surface(s) STALE on the merge result; "
              "they are regenerated on main after the landing:\n" + report_text,
              file=sys.stderr)
        return stale
    raise GitError("the merge result leaves generated surfaces unverifiable; nothing was "
                   "landed. Repair the check, or state why it is safe with "
                   f"--stale-surfaces-because \"<reason>\".\n{report_text}")


def published_in(source: Path, tip: str) -> list[str]:
    """The remote-tracking `main` branches that already contain `tip`, as of the last fetch or push."""
    out = git(["for-each-ref", "--format=%(refname)", f"--contains={tip}", "refs/remotes"], source)
    return [ref for ref in out.split() if ref.count("/") == 3 and ref.endswith("/main")]


def close_published(source: Path, primary: Path, branch: str, current: str, tip: str,
                    remove_worktree: bool, dry_run: bool) -> list[list[str]]:
    """No worktree holds main: detach and delete a branch whose tip a remote main already has."""
    if not published_in(source, tip):
        raise GitError("no worktree holds main, so nothing can be merged here, and no remote-tracking "
                       f"main contains {tip}. Publish from this branch first:\n"
                       f"  python3 framework/scripts/safe_push.py <remote> main --expect-sha {tip} --serialize\n"
                       "then run task_close again to detach and delete the branch. Nothing was changed.")
    clean(source, remove_worktree)
    commands = [["git", "-C", str(source), "switch", "--detach", "HEAD"],
                ["git", "-C", str(source), "branch", "-d", "--", branch]]
    if remove_worktree:
        commands.append(["git", "-C", str(primary), "worktree", "remove", str(source)])
    if dry_run:
        return commands
    if git(["rev-parse", "HEAD"], source).strip() != tip or git(["branch", "--show-current"], source).strip() != current:
        raise GitError("task checkout changed; retry after inspection")
    git(commands[0][3:], source)
    # `branch -d` measures "merged" against the upstream when there is one; HEAD (= the tip) is what was verified.
    if git(["for-each-ref", "--format=%(upstream)", f"refs/heads/{branch}"], source).strip():
        git(["branch", "--unset-upstream", branch], source)
    git(commands[1][3:], source)
    if remove_worktree:
        git(commands[2][3:], primary)
    return commands


def close_task(start: Path, remove_worktree: bool = False,
               dry_run: bool = False, resume_branch: str | None = None,
               stale_because: str | None = None) -> list[list[str]]:
    source = repo_root(start).resolve()
    trees = worktrees(source, count_dirty=False)
    mains = [Path(str(t["path"])).resolve() for t in trees if t["branch"] == "main"]
    if len(mains) > 1:
        raise GitError("main must be checked out in exactly one worktree")
    destination = mains[0] if mains else None
    current = git(["branch", "--show-current"], source).strip()
    branch = resume_branch or current
    if not branch or branch == "main" or source == destination:
        raise GitError("run from your own task worktree, never from main")
    git(["check-ref-format", f"refs/heads/{branch}"], source)
    if current and current != branch:
        raise GitError("the requested branch is not the current task")
    if any(t["branch"] == branch and Path(str(t["path"])).resolve() != source for t in trees):
        raise GitError("the branch is checked out in another worktree")
    tip = git(["rev-parse", "--verify", f"refs/heads/{branch}"], source).strip()
    if git(["rev-parse", "HEAD"], source).strip() != tip:
        raise GitError("HEAD differs from the task branch; refusing detached resume")
    if remove_worktree and source == Path(str(trees[0]["path"])).resolve():
        raise GitError("the primary checkout cannot be removed")
    if remove_worktree and any(Path(str(t["path"])).resolve() == source and t.get("locked")
                               for t in trees):
        raise GitError("the task worktree is locked; keeping its branch and checkout")
    if destination is None:
        return close_published(source, Path(str(trees[0]["path"])).resolve(), branch, current, tip,
                               remove_worktree, dry_run)

    commands = [["git", "-C", str(destination), "merge", "--no-ff", "-m", "repository: integrate task",
                 "--no-overwrite-ignore", f"refs/heads/{branch}"],
                ["git", "-C", str(source), "switch", "--detach", "HEAD"],
                ["git", "-C", str(destination), "branch", "-d", "--", branch]]
    if remove_worktree:
        commands.append(["git", "-C", str(destination), "worktree", "remove", str(source)])
    clean(source, remove_worktree)
    clean(destination)
    changed = protect_ignored(destination, tip)
    warn_open_queues(destination, tip, changed)
    checked_main = git(["rev-parse", "HEAD"], destination).strip()
    stale = check_freshness(source, tip, checked_main, stale_because)
    regenerate = ["python3", "framework/scripts/candidate_tree_freshness.py", "--repo",
                  str(destination), "--regenerate"]
    if stale:
        commands.append(regenerate)
    if dry_run:
        return commands

    common = Path(git(["rev-parse", "--git-common-dir"], source).strip())
    if not common.is_absolute():
        common = source / common
    lock = common / "legend-task-close.lock"
    try:
        descriptor = os.open(lock, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError as exc:
        raise GitError(f"another task_close holds {lock}; inspect before retrying, and remove "
                       "the file by hand only when no closure is running") from exc
    try:
        os.close(descriptor)
        clean(source, remove_worktree)
        clean(destination)
        if git(["branch", "--show-current"], destination).strip() != "main":
            raise GitError("destination changed branch; retry after inspection")
        if git(["rev-parse", "HEAD"], source).strip() != tip:
            raise GitError("task HEAD changed; retry after inspection")
        if git(["branch", "--show-current"], source).strip() != current:
            raise GitError("task checkout changed branch; retry after inspection")
        protect_ignored(destination, tip)
        current_main = git(["rev-parse", "HEAD"], destination).strip()
        if current_main != checked_main:
            # main moved while the surfaces were checked: the merge result is a different
            # tree, so it is checked again — under the lock, where task_close cannot race it.
            stale = check_freshness(source, tip, current_main, stale_because)
        try:
            git(commands[0][3:], destination)
        except GitError as exc:
            # The destination is the checkout every actor lands on: a conflicted merge left
            # there would refuse every other closure until a human resolved it by hand.
            # Abort it, so main is exactly as before; the task branch and worktree stay
            # intact and the repair happens on the task side (merge main into the branch).
            merge_head = Path(git(["rev-parse", "--git-path", "MERGE_HEAD"], destination).strip())
            if not merge_head.is_absolute():
                merge_head = destination / merge_head
            if merge_head.exists():
                git(["merge", "--abort"], destination)
            raise GitError("landing conflicts with main; main restored unchanged, task branch "
                           f"kept for repair (merge main into {branch}, resolve, commit, "
                           f"retry): {exc}") from exc
        if git(["rev-parse", f"refs/heads/{branch}"], source).strip() != tip:
            raise GitError("task branch moved during landing; keeping it")
        git(["merge-base", "--is-ancestor", tip, "refs/heads/main"], destination)
        clean(destination)
        clean(source, remove_worktree)
        if git(["rev-parse", "HEAD"], source).strip() != tip:
            raise GitError("task HEAD changed during landing; keeping the branch")
        git(commands[1][3:], source)
        # A task branch cut from `origin/main` tracks it, and `branch -d` then measures "fully
        # merged" against that upstream — which has not moved until main is pushed, so the
        # delete was refused AFTER a correct landing (2026-09-28). Ancestry in main was verified
        # just above; the upstream is dropped only now, and only for this branch.
        if git(["for-each-ref", "--format=%(upstream)", f"refs/heads/{branch}"],
               destination).strip():
            git(["branch", "--unset-upstream", branch], destination)
        git(commands[2][3:], destination)
        if remove_worktree:
            git(commands[3][3:], destination)
        if stale:
            try:
                committed = freshness.regenerate_and_commit(
                    destination, stale,
                    message=f"repository: regenerate derived surfaces after landing {branch}")
            except (freshness.RegenerationError, freshness.CandidateError, OSError,
                    subprocess.TimeoutExpired) as exc:
                raise LandedButNotRegenerated(
                    f"LANDED, but regenerating the stale surfaces on main failed: {exc}\n"
                    f"Retry from the main checkout: {shlex.join(regenerate)}") from exc
            if committed:
                print("task_close: regenerated on main and committed: " + ", ".join(committed),
                      file=sys.stderr)
    finally:
        lock.unlink()
    return commands


def unpublished_foreign(start: Path, tip: str) -> list[str]:
    """Commits a push of main would publish that the task did not make — informational only.

    Measured against main's upstream as last fetched (no network). Empty when main has no
    upstream. The landing merge itself is excluded with the other merges."""
    try:
        upstream = git(["rev-parse", "--abbrev-ref", "--symbolic-full-name", "main@{upstream}"],
                       start).strip()
        out = git(["log", "--no-merges", "--format=%h %an %s", f"{upstream}..main", f"^{tip}"],
                  start)
    except GitError:
        return []
    return [line for line in out.splitlines() if line.strip()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--remove-worktree", action="store_true",
                        help="also remove the task worktree (closed chat); refused when it "
                             "holds untracked or ignored files, or is locked")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--branch", help="resume after detachment, only when HEAD is this branch's tip")
    parser.add_argument("--stale-surfaces-because", dest="stale_because", default=None,
                        metavar="REASON",
                        help="land even though the merge result leaves a generated surface "
                             "stale or unverifiable, for this stated reason (printed)")
    args = parser.parse_args(argv)
    try:
        # decided before closing: --remove-worktree leaves no directory to ask afterwards
        main_held = any(t["branch"] == "main" for t in worktrees(repo_root(Path.cwd()).resolve(), count_dirty=False))
        tip_before = git(["rev-parse", "HEAD"], Path.cwd()).strip()
        landed_refs = [] if main_held else published_in(Path.cwd(), tip_before)
        commands = close_task(Path.cwd(), args.remove_worktree, args.dry_run, args.branch,
                              args.stale_because)
    except LandedButNotRegenerated as exc:
        print(f"task_close: {exc}", file=sys.stderr)
        return 3
    except (GitError, OSError) as exc:
        print(f"task_close: {exc}", file=sys.stderr)
        return 2
    print("\n".join(shlex.join(command) for command in commands))
    if not main_held:
        # no landing happened here, so no MERGED_MAIN and no PUSH_NOTE: the local `main` ref says nothing
        print(f"PUBLISHED_IN {', '.join(landed_refs)} {tip_before}")
        print("DRY_RUN" if args.dry_run else "TASK_CLOSED")
        return 0
    if not args.dry_run:
        # The FULL object ID, for machine comparison: `git log` and this tool's own PUSH_NOTE
        # abbreviate, and a hash typed from an abbreviation has its tail guessed (2026-09-28,
        # when a "verified == main" check was written with an invented tail). Compare THIS,
        # or `git rev-parse main` — never a hand-typed hash, never a prefix.
        try:
            print("MERGED_MAIN " + git(["rev-parse", "--verify", "refs/heads/main"], Path.cwd()).strip())
        except (GitError, OSError):
            pass
    print("DRY_RUN" if args.dry_run else "TASK_CLOSED")
    try:
        tip = git(["rev-parse", "HEAD"], Path.cwd()).strip()
        foreign = unpublished_foreign(Path.cwd(), tip)
    except (GitError, OSError):
        foreign = []
    if foreign:
        # Flushed first so the note is the LAST thing in a merged stream: piped stdout is
        # block-buffered and stderr is not, so without this `task_close 2>&1 | tail -3` printed
        # the git commands and TASK_CLOSED and cut the note off — measured 2026-09-28, when a
        # push published a peer's unpushed batch that this note had named.
        sys.stdout.flush()
        print(f"PUSH_NOTE: pushing main now also publishes {len(foreign)} commit(s) this task "
              "did not make (as of the last fetch):", file=sys.stderr)
        for line in foreign:
            print(f"  {line}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
