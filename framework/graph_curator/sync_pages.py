"""Refresh the published scientific overlay from the designated LEGEND laboratory.

The clock calls this only on an instance configured for publication. Build in
an isolated checkout of the remote default branch, test the complete Pages
projection and use the repository release gate to land only changed records.
"""

import argparse
import fcntl
from pathlib import Path
import subprocess
from datetime import datetime, timezone
import sys
import tempfile

DATA = "disease-models/wwox/research/scientific_atlas"


def run(cwd, *args, capture=False):
    return subprocess.run(
        list(map(str, args)),
        cwd=cwd,
        check=True,
        text=True,
        stdout=subprocess.PIPE if capture else None,
    )


def sync(root):
    state = root / "files/graph-curation/output"
    state.mkdir(parents=True, exist_ok=True)
    with (state / "public-sync.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        run(root, "git", "fetch", "development", "main")
        commit = run(
            root, "git", "rev-parse", "FETCH_HEAD", capture=True
        ).stdout.strip()
        with tempfile.TemporaryDirectory(prefix="legend-atlas-public-") as temp:
            area = Path(temp)
            wt = area / "checkout"
            run(root, "git", "worktree", "add", "--detach", "--quiet", wt, commit)
            try:
                run(
                    wt,
                    sys.executable,
                    "-B",
                    "framework/graph_curator/published_inputs.py",
                    root,
                    wt / DATA,
                )
                run(wt, "git", "add", "--", DATA)
                changed = run(
                    wt, "git", "diff", "--cached", "--name-only", capture=True
                ).stdout.splitlines()
                if not changed:
                    print("Public research records already up to date.")
                    return False
                if not all(p.startswith(DATA + "/") for p in changed):
                    raise RuntimeError("Unexpected staged path")
                run(
                    wt,
                    "git",
                    "commit",
                    "-m",
                    "Refresh the source-linked scientific atlas records",
                )
                run(
                    wt,
                    sys.executable,
                    "-B",
                    "framework/graph_curator/pages.py",
                    area / "atlante",
                )
                head = run(wt, "git", "rev-parse", "HEAD", capture=True).stdout.strip()
                run(
                    wt,
                    sys.executable,
                    "-B",
                    "framework/scripts/safe_push.py",
                    "development",
                    "main",
                    "--expect-sha",
                    head,
                    "--serialize",
                )
                return True
            except Exception:
                # Preserve any locally committed candidate by name for investigation, even if the gate refused it.
                head = run(wt, "git", "rev-parse", "HEAD", capture=True).stdout.strip()
                if head != commit:
                    branch = (
                        "codex/atlas-recovery-"
                        + datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
                        + "-"
                        + head[:8]
                    )
                    run(root, "git", "branch", branch, head)
                raise
            finally:
                run(root, "git", "worktree", "remove", "--force", wt)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("laboratory", type=Path)
    root = p.parse_args().laboratory.resolve()
    # A review may finish while the previous version is being gated. Re-read the
    # source and converge without waiting another hour for the timer.
    for _ in range(3):
        if not sync(root):
            break
