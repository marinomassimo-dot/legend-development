#!/usr/bin/env python3
"""Storage discipline for the VPS: classify what fills the disk, report it, sweep only scratch.

WHY THIS EXISTS
---------------
`files/` and `~/.claude/jobs` are not in git on purpose (`files/` holds copyrighted full texts and
page crops and large public datasets; jobs hold scratch). Nothing reclaimed them: on 2026-12-09
the disk stood at 20 GB free with 28 GB of finished battery clones in /tmp, about 20 GB of job
scratch and 22 GB of one re-downloadable public dataset. The policy is
`framework/protocols/storage_policy.md`; this tool reports against it and sweeps ONE class.

    python3 framework/scripts/storage_policy.py report                # snapshot + growth since the earlier samples; records one sample
    python3 framework/scripts/storage_policy.py report --no-record    # the same, writing nothing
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

GROWTH (ADV-771, 2026-12-20). A snapshot cannot say which directory is growing. Every `report` therefore appends one timestamped
size sample per place to `files/storage_samples.tsv` (git-ignored, append-only, one `utc<TAB>place<TAB>bytes` line per place) and
prints the net change per hour against the latest earlier run that is at least 30 minutes old. Three method rules, each learned
from a wrong number:
  * Sizes are ALLOCATED bytes (`st_blocks`), each hard-linked file counted once per run, symlinks not followed. `du` and the old
    apparent-size walk counted every hard link, so a clone full of them showed twice its cost on disk.
  * Growth is the CHANGE IN SIZE between two samples, never the bytes of files written in a window. A 5.9 GB SQLite rewritten in
    place is "written" and has grown by nothing; a tool that reported the former as growth would be worse than none.
  * Net, not gross: a folder deleted between two samples offsets one created. Deletions are visible here, unlike in a ctime search.
Places are fixed names (`files/<top folder>`, `worktrees`, `jobs`, `transcripts`, `codex/<top folder>`, `tmp`), plus `free` and
`unaccounted` (disk used minus every place), so growth outside the places still shows up; `transient` (SQLite write-ahead logs and
journals over 1 MB, already inside the places) lets the growth line say how much of a change a checkpoint will take back. Counting a place never deletes anything.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import stat
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import owned_scratch  # noqa: E402
import scratch_retention  # noqa: E402

THRESHOLDS_GB = (("critical", 15), ("preventive", 30), ("attention", 50))
HOME = Path.home()
CODEX = HOME / ".codex"
JOBS = HOME / ".claude" / "jobs"
PROJECTS = HOME / ".claude" / "projects"
TMP = Path("/tmp")
SCRATCH_TMP = re.compile(r"^(legend-.*|tmp[0-9A-Za-z_]+|it\d+_.*|headcopy)$")
FILES_AUDIT = re.compile(r"^legend-.+\.[A-Za-z0-9]{6}$")
MIN_GAP_S = 1800                # an earlier sample must be this old to serve as the growth baseline (back-to-back runs only measure noise)
HORIZON_S = 36 * 3600           # and no older than this, or "per hour" describes a different disk
CLASS_OF = {                    # policy classes (storage_policy.md); unlisted places print "-"
    "files/fulltext": "A", "files/supplement": "A", "files/supplements": "A", "files/figures": "A", "files/deepening_downloads": "A",
    "files/geo": "B", "files/graph-curation": "F", "files/scientific_graph_cache": "C", "files/figure_renders": "C", "files/page_renders": "C",
    "jobs": "D+", "transcripts": "E", "tmp": "D+", "worktrees": "-",
}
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


def sweep_plan(boxes: list[tuple[Path, str]]) -> dict[Path, str]:
    """Make reporting and deletion use the same retention rules."""
    holds = scratch_retention.protected(repo_root(), [p for p, _ in boxes], JOBS)
    held = open_paths()
    for path, _ in boxes:
        if not allowed(path) or path.is_symlink() or path.parent.is_symlink():
            holds[path] = "outside allowed roots"
        elif in_use(path, held):
            holds[path] = "in use"
        elif path not in holds:
            for _, dirs, files in os.walk(path, followlinks=False, onerror=raise_walk_error):
                if ".git" in dirs or ".git" in files:
                    holds[path] = "Git checkout or worktree"
                    break
    return holds


def raise_walk_error(error):
    raise error


def _chmod_rm(func, path, _exc):
    try:
        os.chmod(path, stat.S_IRWXU)
        func(path)
    except OSError:
        pass


def samples_path() -> Path:
    return Path(os.environ.get("LEGEND_STORAGE_SAMPLES") or repo_root() / "files" / "storage_samples.tsv")


def counted(st: os.stat_result, seen: set[tuple[int, int]]) -> int:
    """Allocated bytes of one regular file; a file with several links is counted the first time it is met only."""
    if not stat.S_ISREG(st.st_mode):
        return 0
    if st.st_nlink > 1:
        key = (st.st_dev, st.st_ino)
        if key in seen:
            return 0
        seen.add(key)
    return st.st_blocks * 512


def footprint(path: Path, seen: set[tuple[int, int]]) -> int:
    try:
        top = os.lstat(path)
    except OSError:
        return 0
    if not stat.S_ISDIR(top.st_mode):
        return counted(top, seen)
    total = 0
    for root, _dirs, names in os.walk(path, followlinks=False):
        for name in names:
            try:
                total += counted(os.lstat(os.path.join(root, name)), seen)
            except OSError:
                pass
    return total


def places(root: Path) -> list[tuple[str, list[Path]]]:
    """The fixed, ordered places a sample covers. The order is part of the method: a file hard-linked between two places belongs to the first."""
    out: list[tuple[str, list[Path]]] = []
    files = root / "files"
    if files.is_dir():
        loose = []
        for e in sorted(files.iterdir()):
            if e.is_dir() and not e.is_symlink():
                out.append((f"files/{e.name}", [e]))
            else:
                loose.append(e)
        out.append(("files/(loose files)", loose))
    out.append(("worktrees", [root / ".claude" / "worktrees"]))
    out.append(("jobs", [JOBS]))
    out.append(("transcripts", [PROJECTS]))
    if CODEX.is_dir():
        loose = []
        for e in sorted(CODEX.iterdir()):
            if e.is_dir() and not e.is_symlink():
                out.append((f"codex/{e.name}", [e]))
            else:
                loose.append(e)
        out.append(("codex/(loose files)", loose))
    out.append(("tmp", [TMP]))
    return out


def measure(root: Path, path: str = "/") -> dict[str, int]:
    """Allocated bytes per place, with hard links counted once across the whole run, plus `free` and `unaccounted` (disk used minus every place)."""
    seen: set[tuple[int, int]] = set()
    sizes = {key: sum(footprint(p, seen) for p in paths) for key, paths in places(root)}
    u = shutil.disk_usage(path)
    sizes["unaccounted"] = max(u.total - u.free - sum(sizes.values()), 0)
    sizes["free"] = u.free
    sizes["transient"] = sum(n for n, _ in transient_files(root, 1_000_000))      # a SUBSET of the places above (write-ahead logs and journals), kept so growth can be read with and without it
    return sizes


def record(sizes: dict[str, int], now: float, target: Path | None = None) -> Path:
    """Append one sample (one line per place, one write) to the append-only file; nothing already there is read back or rewritten."""
    path = target or samples_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))
    lines = "".join(f"{stamp}\t{key}\t{n}\n" for key, n in sizes.items())
    with open(path, "a", encoding="utf-8") as f:
        if f.tell() == 0:
            lines = "utc\tplace\tbytes\n" + lines
        f.write(lines)
    return path


def load_samples(target: Path | None = None) -> dict[float, dict[str, int]]:
    """Samples grouped by run (the shared timestamp); unreadable lines are skipped, never fatal."""
    path = target or samples_path()
    runs: dict[float, dict[str, int]] = {}
    if not path.is_file():
        return runs
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        parts = line.split("\t")
        if len(parts) != 3 or parts[0] == "utc":
            continue
        try:
            t = time.mktime(time.strptime(parts[0], "%Y-%m-%dT%H:%M:%SZ")) - time.timezone
            runs.setdefault(t, {})[parts[1]] = int(parts[2])
        except ValueError:
            continue
    return runs


def growth(current: dict[str, int], runs: dict[float, dict[str, int]], now: float) -> tuple[float, list[tuple[str, int, float]]] | None:
    """Net change per place since the latest run that is at least MIN_GAP_S old and at most HORIZON_S old, as (baseline time, [(place, delta bytes, bytes per hour)]).
    A place with no baseline row is reported as new (delta = its whole size). None when no run qualifies."""
    usable = [t for t in runs if now - HORIZON_S <= t <= now - MIN_GAP_S]
    if not usable:
        return None
    base_t = max(usable)
    hours = (now - base_t) / 3600
    base = runs[base_t]
    rows = [(key, n - base.get(key, 0), (n - base.get(key, 0)) / hours) for key, n in current.items()]
    return base_t, rows


def unswept_tmp(min_bytes: int = 100_000_000) -> list[tuple[int, str]]:
    """Large /tmp entries the sweep's name filter cannot see (reported, never selected)."""
    out = []
    if TMP.is_dir():
        seen: set[tuple[int, int]] = set()
        for e in TMP.iterdir():
            if e.is_dir() and not e.is_symlink() and not SCRATCH_TMP.match(e.name) and e.name not in KEPT_EVIDENCE:
                n = footprint(e, seen)
                if n >= min_bytes:
                    out.append((n, e.name))
    return sorted(out, reverse=True)


TRANSIENT = re.compile(r"-(wal|journal)$")


def transient_files(root: Path, min_bytes: int = 100_000_000) -> list[tuple[int, str]]:
    """SQLite write-ahead logs and journals that are large right now. They are real disk use that a checkpoint collapses, so a growth
    figure that includes one is a transient, not a trend: the report names them beside the growth rather than leaving them inside it."""
    out = []
    for base in (root / "files" / "graph-curation" / "output", CODEX):
        try:
            for e in base.iterdir():
                if TRANSIENT.search(e.name) and e.is_file() and not e.is_symlink() and e.stat().st_blocks * 512 >= min_bytes:
                    out.append((e.stat().st_blocks * 512, f"{base.name}/{e.name}"))
        except OSError:
            pass
    return sorted(out, reverse=True)


def print_growth(current: dict[str, int], runs: dict[float, dict[str, int]], now: float) -> None:
    g = growth(current, runs, now)
    if g is None:
        print("growth: no earlier sample 0.5-36 h old yet; this run is the first point (run `report` again later)")
        return
    base_t, rows = g
    hours = (now - base_t) / 3600
    print(f"growth since {time.strftime('%m-%d %H:%M', time.gmtime(base_t))} UTC ({hours:.1f} h; net size change, not bytes written):")
    for key, delta, rate in sorted(rows, key=lambda r: -abs(r[1])):
        if key in ("free", "unaccounted", "transient") or abs(delta) < 50_000_000:
            continue
        print(f"  {delta / 1e9:+7.2f} GB  {rate / 1e9:+6.2f} GB/h  [{CLASS_OF.get(key, '-'):>2}] {key}")
    by = {k: (d, r) for k, d, r in rows}
    print(f"  free space {by['free'][0] / 1e9:+.2f} GB ({by['free'][1] / 1e9:+.2f} GB/h); places outside the counted ones {by['unaccounted'][0] / 1e9:+.2f} GB")
    if "transient" in runs[base_t]:
        moved = by["transient"][0]
        steady = by["free"][0] + moved                       # free space with the write-ahead logs/journals held at their earlier size
        print(f"  of which write-ahead logs/journals: {moved / 1e9:+.2f} GB (a checkpoint takes it back); free space with them held constant {steady / 1e9:+.2f} GB ({steady / 1e9 / hours:+.2f} GB/h)")
        fall = -steady / 1e9 / hours
    else:
        print("  (the baseline sample predates the transient column, so no adjustment is possible against it)")
        fall = -by["free"][1] / 1e9
    if fall > 0.05:
        left = current["free"] / 1e9
        for name, limit in reversed(THRESHOLDS_GB):
            if left > limit:
                print(f"  at this rate: {name} line ({limit} GB) in {(left - limit) / fall:.1f} h")


def cmd_report(a) -> int:
    root = repo_root()
    now = time.time()
    sizes = measure(root)
    earlier = load_samples()
    f = sizes["free"] / 1e9
    print(f"free {f:.1f} GB on / -> {level(f)}  (attention <50, preventive <30, critical <15; GB = 10^9 bytes, so df -BG shows {f / 1.073741824:.1f} GiB)")
    print("allocated size, hard links once (matches df, not du --apparent-size):")
    for key, n in sorted(((k, v) for k, v in sizes.items() if k not in ("free", "transient") and v >= 50_000_000), key=lambda kv: -kv[1]):
        print(f"{gb(n)}  [{CLASS_OF.get(key, '-'):>2}] {key}")
    cands = candidates(2, os.environ.get("CLAUDE_JOB_DIR", "").rstrip("/").split("/")[-1] or None)
    held = open_paths()
    seen: set[tuple[int, int]] = set()
    protected = sweep_plan(cands)
    sw = sum(footprint(p, seen) for p, _ in cands if p not in protected)
    print(f"{gb(sw)}  sweepable class D scratch now (ttl 2 d, not in use)")
    ttl_held = [(p, k) for p, k in candidates(1 / 24, os.environ.get("CLAUDE_JOB_DIR", "").rstrip("/").split("/")[-1] or None) if not in_use(p, held)]
    cutoff_names = {p for p, _ in cands}
    waiting = sum(footprint(p, seen) for p, _ in ttl_held if p not in cutoff_names)
    own = os.environ.get("CLAUDE_JOB_DIR", "").rstrip("/").split("/")[-1] or None
    one_day = sum(footprint(p, seen) for p, _ in candidates(1, own) if not in_use(p, held) and p not in cutoff_names)
    # ADV-826/828: this line was read as a recoverable amount. It is the set at a ONE-HOUR horizon; at the 2-day TTL none of it is
    # sweepable (the line above), and at 1 day only `one_day` of it is, the rest being scratch another session wrote today.
    print(f"{gb(waiting)}  class D scratch idle over 1 h, NOT sweepable at the 2-day TTL; {gb(one_day)} of it idle over 1 day (`sweep --ttl-days 1`). Not a recoverable amount: the rest is other sessions' scratch from the last day")
    blind = unswept_tmp()
    if blind:
        print("/tmp entries outside the sweep's name filter (reported, never swept):")
        for n, name in blind[:6]:
            print(f"  {gb(n)}  {name}")
    print_growth(sizes, earlier, now)
    for n, name in transient_files(root):
        print(f"  note: {gb(n)}  {name} is a write-ahead log or journal; it shrinks at a checkpoint, so a rise that is mostly this is a transient, not a trend")
    if a.no_record:
        print("sample not recorded (--no-record)")
    else:
        print(f"sample recorded: {record(sizes, now)}")
    return 0


def cmd_sweep(a) -> int:
    own = os.environ.get("CLAUDE_JOB_DIR", "").rstrip("/").split("/")[-1] or None
    boxes = sorted(candidates(a.ttl_days, own))
    holds = sweep_plan(boxes)
    if a.apply:
        # A recorded dependency can appear between the initial inventory and the sweep.
        holds.update(sweep_plan(boxes))
    total = 0
    for p, kind in boxes:
        if p in holds:
            print(f"SKIP {holds[p]}: {p}")
            continue
        n = du(p)
        if a.apply and (p.is_symlink() or not p.is_dir() or
                        touched_since(p, time.time() - a.ttl_days * 86400) or owner_is_alive(p)):
            print(f"SKIP changed since inventory: {p}")
            continue
        total += n
        print(f"{'DELETE' if a.apply else 'would delete'} {gb(n)}  {kind}: {p}")
        if a.apply:
            shutil.rmtree(p, onerror=_chmod_rm)
    print(f"{'freed' if a.apply else 'would free'} {gb(total)}; free now {free_gb():.1f} GB")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("report")
    r.add_argument("--no-record", action="store_true", help="print the snapshot and growth, append no sample")
    r.set_defaults(fn=cmd_report)
    s = sub.add_parser("sweep")
    s.add_argument("--ttl-days", type=float, default=2.0)
    s.add_argument("--apply", action="store_true")
    s.set_defaults(fn=cmd_sweep)
    a = ap.parse_args(argv)
    try:
        return a.fn(a)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"Storage check stopped: {type(exc).__name__}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
