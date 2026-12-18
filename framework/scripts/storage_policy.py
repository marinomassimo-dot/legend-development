#!/usr/bin/env python3
"""Storage discipline for the VPS: classify what fills the disk, report it, sweep only scratch.

WHY THIS EXISTS
---------------
`files/` and `~/.claude/jobs` are not in git on purpose (`files/` holds copyrighted full texts and
page crops and large public datasets; jobs hold scratch). Nothing reclaimed them: on 2026-12-09
the disk stood at 20 GB free with 28 GB of finished battery clones in /tmp, about 20 GB of job
scratch and 22 GB of one re-downloadable public dataset. The policy is
`framework/protocols/storage_policy.md`; this tool reports against it and sweeps ONE class.

    python3 framework/scripts/storage_policy.py report
    python3 framework/scripts/storage_policy.py sweep                # plan only
    python3 framework/scripts/storage_policy.py sweep --apply        # delete class D scratch
    python3 framework/scripts/storage_policy.py sweep --ttl-days 1 --apply

It deletes ONLY class D (scratch): `/tmp/legend-*`, `/tmp/tmp*`, `<jobs>/<id>/tmp` for finished
jobs, and `files/legend-*.XXXXXX` audit folders. Every target is resolved and must sit directly
under an allowed root; anything with an open file handle, a process working directory inside it,
the current job's own directory, or any file or folder inside it written within the TTL (the newest
entry inside, not the folder's own date) or a folder stamped by `owned_scratch` whose owner is still
alive is skipped; `/tmp/legend-verify-keep` (the evidence of verification runs) is never scratch. It never
touches `files/` evidence, datasets, worktrees, transcripts or anything of another actor.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import stat
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import owned_scratch  # noqa: E402

THRESHOLDS_GB = (("critical", 15), ("preventive", 30), ("attention", 50))
HOME = Path.home()
JOBS = HOME / ".claude" / "jobs"
PROJECTS = HOME / ".claude" / "projects"
TMP = Path("/tmp")
SCRATCH_TMP = re.compile(r"^(legend-.*|tmp[0-9A-Za-z_]+|it\d+_.*|headcopy)$")
FILES_AUDIT = re.compile(r"^legend-.+\.[A-Za-z0-9]{6}$")
KEPT_EVIDENCE = {"legend-verify-keep"}      # `verify_run.py` keeps the manifests and logs of its runs here, outside the clones, on purpose: it is evidence, never scratch by name or age


def repo_root() -> Path:
    """The PRIMARY checkout (where git-ignored `files/` lives), also when run from a worktree."""
    here = Path(__file__).resolve()
    for p in here.parents:
        git = p / ".git"
        if git.is_dir():
            return p
        if git.is_file():  # worktree: .git is a file pointing into <primary>/.git/worktrees/<n>
            m = re.match(r"gitdir:\s*(.+)", git.read_text().strip())
            if m:
                return Path(m.group(1)).resolve().parents[2]
    return here.parents[2]


def free_gb(path: str = "/") -> float:
    u = shutil.disk_usage(path)
    return u.free / 1e9


def level(gb: float) -> str:
    for name, limit in THRESHOLDS_GB:
        if gb < limit:
            return name
    return "ok"


def du(path: Path) -> int:
    total = 0
    try:
        for root, dirs, files in os.walk(path, followlinks=False):
            for f in files:
                try:
                    total += os.lstat(os.path.join(root, f)).st_size
                except OSError:
                    pass
    except OSError:
        pass
    return total


def gb(n: int) -> str:
    return f"{n / 1e9:6.1f} GB"


def open_paths() -> set[str]:
    """Resolved paths held by any process: its working directory, its executable, an open file, a mapped file.

    2026-12-18 (ADV-651): the same four things `verify_run.py` checks before it removes a box. A process that runs an interpreter out of a clone, or maps a library from it, holds the clone without a
    file handle or a working directory in it."""
    held: set[str] = set()
    for p in Path("/proc").glob("[0-9]*"):
        for link in ("cwd", "exe"):
            try:
                held.add(os.readlink(p / link))
            except OSError:
                pass
        try:
            for fd in (p / "fd").iterdir():
                try:
                    held.add(os.readlink(fd))
                except OSError:
                    pass
        except OSError:
            pass
        try:
            for line in (p / "maps").read_text(errors="replace").splitlines():
                path = line.split(None, 5)[5] if line.count(" ") >= 5 else ""
                if path.startswith("/"):
                    held.add(path)
        except (OSError, IndexError):
            pass
    return held


def in_use(target: Path, held: set[str]) -> bool:
    t = str(target)
    return any(h == t or h.startswith(t + os.sep) for h in held)


def touched_since(path: Path, cutoff: float) -> bool:
    """True when the folder or anything inside it was written after `cutoff` (stops at the first such entry, so a live folder answers at once).

    2026-12-18 (ADV-651): the age of a folder was the modification time of the FOLDER, which moves only when an entry is added or removed directly in it. A clone that a battery had been writing into
    for hours looked three days old, and files inside it were minutes old. The newest thing inside is the age."""
    try:
        if path.stat().st_mtime >= cutoff:
            return True
    except OSError:
        return False
    for root, dirs, files in os.walk(path, followlinks=False):
        for name in files + dirs:
            try:
                if os.lstat(os.path.join(root, name)).st_mtime >= cutoff:
                    return True
            except OSError:
                pass
    return False


def owner_is_alive(path: Path) -> bool:
    """A folder stamped by `owned_scratch` (a verification clone, a landing clone, a candidate tree) whose recorded creator, `PID:START`, is still the live process: not scratch yet, whatever its age
    and whether or not that process holds a file in it at this moment (a supervisor between two steps holds nothing)."""
    return (path / owned_scratch.OWNER).is_file() and owned_scratch.owner_alive(path)


def candidates(ttl_days: float, own_job: str | None) -> list[tuple[Path, str]]:
    cutoff = time.time() - ttl_days * 86400
    out: list[tuple[Path, str]] = []
    if TMP.is_dir():
        for e in TMP.iterdir():
            if SCRATCH_TMP.match(e.name) and e.name not in KEPT_EVIDENCE and e.is_dir() and not e.is_symlink():
                out.append((e, "/tmp scratch"))
    if JOBS.is_dir():
        for j in JOBS.iterdir():
            if own_job and j.name == own_job:
                continue
            t = j / "tmp"
            if t.is_dir() and not t.is_symlink():
                out.append((t, "job scratch"))
    files = repo_root() / "files"
    if files.is_dir():
        for e in files.iterdir():
            if FILES_AUDIT.match(e.name) and e.is_dir() and not e.is_symlink():
                out.append((e, "files audit scratch"))
    keep = []
    for p, kind in out:
        try:
            if not touched_since(p, cutoff) and not owner_is_alive(p):
                keep.append((p, kind))
        except OSError:
            pass
    return keep


def allowed(p: Path) -> bool:
    r = p.resolve()
    roots = [TMP.resolve(), JOBS.resolve(), (repo_root() / "files").resolve()]
    return any(r.parent == root or (r.name == "tmp" and r.parent.parent == root) for root in roots)


def _chmod_rm(func, path, _exc):
    try:
        os.chmod(path, stat.S_IRWXU)
        func(path)
    except OSError:
        pass


def cmd_report(_a) -> int:
    f = free_gb()
    print(f"free {f:.1f} GB on / -> {level(f)}  (attention <50, preventive <30, critical <15)")
    root = repo_root()
    rows = []
    for label, p in (
        ("files/ (git-ignored evidence + data)", root / "files"),
        ("jobs (all)", JOBS),
        ("transcripts (~/.claude/projects)", PROJECTS),
        ("worktrees", root / ".claude" / "worktrees"),
        ("/tmp", TMP),
    ):
        rows.append((du(p), label))
    for n, label in sorted(rows, reverse=True):
        print(f"{gb(n)}  {label}")
    cands = candidates(2, os.environ.get("CLAUDE_JOB_DIR", "").rstrip("/").split("/")[-1] or None)
    held = open_paths()
    sw = sum(du(p) for p, _ in cands if not in_use(p, held))
    print(f"{gb(sw)}  sweepable class D scratch now (ttl 2 d, not in use)")
    files = root / "files"
    if files.is_dir():
        print("largest under files/:")
        sub = sorted(((du(e), e.name) for e in files.iterdir() if e.is_dir() and not e.is_symlink()), reverse=True)[:6]
        for n, name in sub:
            print(f"  {gb(n)}  {name}")
    return 0


def cmd_sweep(a) -> int:
    own = os.environ.get("CLAUDE_JOB_DIR", "").rstrip("/").split("/")[-1] or None
    held = open_paths()
    total = 0
    for p, kind in sorted(candidates(a.ttl_days, own)):
        if not allowed(p):
            print(f"SKIP not under an allowed root: {p}")
            continue
        if in_use(p, held):
            print(f"SKIP in use: {p}")
            continue
        n = du(p)
        total += n
        print(f"{'DELETE' if a.apply else 'would delete'} {gb(n)}  {kind}: {p}")
        if a.apply:
            shutil.rmtree(p, onerror=_chmod_rm)
    print(f"{'freed' if a.apply else 'would free'} {gb(total)}; free now {free_gb():.1f} GB")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("report").set_defaults(fn=cmd_report)
    s = sub.add_parser("sweep")
    s.add_argument("--ttl-days", type=float, default=2.0)
    s.add_argument("--apply", action="store_true")
    s.set_defaults(fn=cmd_sweep)
    a = ap.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
