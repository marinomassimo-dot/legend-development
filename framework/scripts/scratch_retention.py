"""Local, read-only recovery references for scratch cleanup.

Protect an entire box when a record names anything inside it. Never read or
copy the referenced payload, and never print the contents of a session record.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess


def _records(root: Path):
    """Include checked-in suspension notes, task queues and local handoffs."""
    paths = set()
    if (root / ".git").exists():
        tracked = subprocess.check_output(
            ["git", "-C", str(root), "ls-files", "-z", "--",
             ":(glob,icase)**/suspens*", ":(glob,icase)**/suspended*",
             ":(glob,icase)**/resume*", ":(glob,icase)**/pause*"],
            timeout=30,
        )
        paths.update(root / name.decode() for name in tracked.split(b"\0") if name)
    for folder in (root / "ledger/tasks", root / "files/handoffs"):
        if folder.is_dir():
            paths.update(p for p in folder.rglob("*")
                         if p.suffix in {".json", ".md", ".txt"} and p.is_file())
    # Local pause notes may exist before the first commit.
    for folder in (root / "files", root / "files/coordination"):
        if folder.is_dir():
            paths.update(p for p in folder.iterdir() if p.is_file()
                         and p.name.lower().startswith(("suspens", "suspended", "pause", "resume")))
    return sorted(paths)


def _finished(state: dict) -> bool:
    flight = state.get("inFlight", {})
    return (state.get("state") == "done" and isinstance(flight, dict)
            and not any(flight.get(k) for k in ("tasks", "queued", "drainableMonitors")))


def hold_reason(box: Path) -> str | None:
    """Recheck a single owned box on the removal path, including linked worktrees."""
    root = Path(__file__).resolve().parents[2]
    try:
        if (root / ".git").is_file():
            common = subprocess.check_output(
                ["git", "-C", str(root), "rev-parse", "--path-format=absolute", "--git-common-dir"],
                timeout=20,
            )
            root = Path(common.decode().strip()).parent
        return protected(root, [box]).get(box)
    except (OSError, ValueError, subprocess.SubprocessError):
        return "recovery inventory unavailable"


def protected(root: Path, boxes: list[Path], jobs: Path | None = None) -> dict[Path, str]:
    """Return holds for the requested boxes. An unreadable inventory stops cleanup."""
    if not boxes:
        return {}
    jobs = jobs or Path.home() / ".claude/jobs"
    holds = {}
    references = {}
    for box in boxes:
        references[str(box)] = box
        references[str(box.resolve())] = box
        if box.parent.parent == jobs and box.name == "tmp":
            references["jobs/" + box.parent.name + "/tmp"] = box
            state_path = box.parent / "state.json"
            if not state_path.is_file() or not _finished(json.loads(state_path.read_text())):
                holds[box] = "job unfinished or unverified"
        elif box.is_relative_to(root):
            references[str(box.relative_to(root))] = box
    names = sorted(references, key=len, reverse=True)
    pattern = re.compile(r"(?<![\w.-])(" + "|".join(map(re.escape, names)) + r")(?![\w.-])")

    def scan(text: str, reason: str):
        for match in pattern.finditer(text):
            holds.setdefault(references[match.group()], reason)

    for path in _records(root):
        scan(path.read_text(encoding="utf-8"), "recovery or task reference")
    # A stopped session can retain another job's path in its saved instructions.
    if jobs.is_dir():
        for path in jobs.glob("*/state.json"):
            raw = path.read_text(encoding="utf-8")
            if not _finished(json.loads(raw)):
                scan(raw, "unfinished session reference")
    pins = root / "files/cleanup-holds.txt"
    if pins.exists():
        for line in pins.read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            path = Path(line.strip()).expanduser()
            if not path.is_absolute() or ".." in path.parts:
                raise ValueError("Cleanup holds require absolute paths")
            for box in boxes:
                if (path.is_relative_to(box) or box.is_relative_to(path)
                        or path.resolve().is_relative_to(box.resolve())):
                    holds[box] = "local recovery hold"
    return holds
