#!/usr/bin/env python3
"""Regressions for `storage_policy.py` class-D sweeping (ADV-651, 2026-12-18): what makes a folder scratch, and what never does.

On 2026-12-18 two abandoned verification clones (57.8 GB) filled the disk. The tool swept by the date of the FOLDER, which moves only when an entry is added or removed directly in it, so a clone being written
for hours looked three days old, and it knew nothing of an owner that holds a folder without holding a file in it. Each test names the case it closes; none touches the real /tmp or the real jobs folder.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import owned_scratch  # noqa: E402
import storage_policy as sp  # noqa: E402

DAY = 86400


def age(path: Path, days: float) -> None:
    """Make `path` and everything inside it `days` old."""
    stamp = time.time() - days * DAY
    for root, dirs, files in os.walk(path, topdown=False):
        for name in files + dirs:
            os.utime(os.path.join(root, name), (stamp, stamp), follow_symlinks=False)
    os.utime(path, (stamp, stamp))


class SweepCandidates(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.tmp = Path(temp.name) / "tmp"
        self.tmp.mkdir()
        self.repo = Path(temp.name) / "repo"
        self.repo.mkdir()
        patch.object(sp, "TMP", self.tmp).start()
        patch.object(sp, "JOBS", Path(temp.name) / "no-jobs").start()
        patch.object(sp, "repo_root", lambda: self.repo).start()
        self.addCleanup(patch.stopall)

    def names(self, ttl: float = 2.0) -> set[str]:
        return {p.name for p, _ in sp.candidates(ttl, None)}

    def clone(self, name: str, days_old: float, inner_days_old: float | None = None) -> Path:
        box = self.tmp / name
        (box / "repo" / "src").mkdir(parents=True)
        (box / "repo" / "src" / "a.py").write_text("x\n")
        age(box, days_old)
        if inner_days_old is not None:                        # a file deep inside is newer than the folders above it
            stamp = time.time() - inner_days_old * DAY
            os.utime(box / "repo" / "src" / "a.py", (stamp, stamp))
        return box

    def test_an_old_folder_with_only_old_files_is_scratch(self) -> None:
        self.clone("legend-old-clone", 5)
        self.assertEqual(self.names(), {"legend-old-clone"})

    def test_a_folder_that_looks_old_but_has_a_file_written_minutes_ago_is_not_scratch(self) -> None:
        """The case of 2026-12-18: the clone's own date said three days, a file inside it said minutes."""
        self.clone("legend-verify-live", 3, inner_days_old=0.001)
        self.assertEqual(self.names(), set())

    def test_a_folder_stamped_by_a_live_owner_is_never_scratch_whatever_its_age(self) -> None:
        box = self.clone("legend-verify-owned", 5)
        (box / owned_scratch.OWNER).write_text(owned_scratch._identity(os.getpid()) + "\n")
        age(box, 5)
        self.assertEqual(self.names(), set())

    def test_a_folder_stamped_by_a_dead_owner_is_scratch_when_old(self) -> None:
        box = self.clone("legend-verify-dead", 5)
        gone = subprocess.Popen([sys.executable, "-c", "pass"])
        gone.wait()
        (box / owned_scratch.OWNER).write_text(f"{gone.pid}:1\n")             # a start time that cannot be the running incarnation
        age(box, 5)
        self.assertEqual(self.names(), {"legend-verify-dead"})

    def test_the_evidence_folder_of_verification_runs_is_never_scratch(self) -> None:
        self.clone("legend-verify-keep", 30)
        self.assertEqual(self.names(), set())

    def test_a_process_running_an_executable_from_the_folder_holds_it(self) -> None:
        """verify_run.py checks cwd, executable, open files and mapped files; the sweep looked only at the first and the third."""
        box = self.clone("legend-verify-exe", 5)
        mine = box / "sleeper"
        shutil.copy(os.path.realpath(getattr(sys, "_base_executable", sys.executable)), mine)      # a copy of the interpreter runs under any name; a copy of `sleep` may be a multi-call binary that refuses to run as "sleeper"
        mine.chmod(0o755)
        age(box, 5)
        child = subprocess.Popen([str(mine), "-c", "import time; time.sleep(30)"], cwd="/", env={**os.environ, "PYTHONHOME": sys.base_prefix + os.pathsep + sys.base_exec_prefix})
        self.addCleanup(child.wait)
        self.addCleanup(child.terminate)
        want, deadline = str(mine.resolve()), time.time() + 20
        while time.time() < deadline and child.poll() is None and os.readlink(f"/proc/{child.pid}/exe") != want:       # CI #4141/#4145/#4148: a fixed 0.3 s sleep raced the exec of the copy on a loaded runner; wait for the state, do not sleep for it
            time.sleep(0.05)
        self.assertIsNone(child.poll(), "the copy exited at once; the test would examine no running process")
        self.assertEqual(os.readlink(f"/proc/{child.pid}/exe"), want, "the child never started running the copy")
        self.assertTrue(sp.in_use(box.resolve(), sp.open_paths()))
        self.assertIn("legend-verify-exe", self.names())            # old by date, so a candidate; `in_use` is the second gate, applied by `sweep`


if __name__ == "__main__":
    unittest.main(verbosity=2)
