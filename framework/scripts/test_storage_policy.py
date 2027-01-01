#!/usr/bin/env python3
"""Regressions for `storage_policy.py` class-D sweeping (ADV-651, 2026-12-18): what makes a folder scratch, and what never does.

On 2026-12-18 two abandoned verification clones (57.8 GB) filled the disk. The tool swept by the date of the FOLDER, which moves only when an entry is added or removed directly in it, so a clone being written
for hours looked three days old, and it knew nothing of an owner that holds a folder without holding a file in it. Each test names the case it closes; none touches the real /tmp or the real jobs folder.
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import re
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

    def test_sweep_preserves_suspended_references_and_rejects_checkouts(self):
        jobs = self.tmp.parent / "jobs"
        with patch.object(sp, "JOBS", jobs):
            for name, state in (("completed", "done"), ("paused", "blocked"), ("free", "done")):
                box = jobs / name / "tmp"
                box.mkdir(parents=True)
                (box / "resume.txt").write_text("fixture")
                (box.parent / "state.json").write_text(json.dumps({"state": state}))
                age(box, 3)
            notes = self.repo / "files/handoffs"
            notes.mkdir(parents=True)
            (notes / "suspension.md").write_text("Resume from jobs/completed/tmp/resume.txt")
            checkout = self.clone("legend-checkout", 3)
            (checkout / "repo/.git").write_text("gitdir: outside")
            age(checkout, 3)
            self.assertEqual(sp.main(["sweep", "--apply"]), 0)
            self.assertTrue((jobs / "completed/tmp/resume.txt").is_file())
            self.assertTrue((jobs / "paused/tmp").is_dir())
            self.assertTrue(checkout.is_dir())
            self.assertFalse((jobs / "free/tmp").exists())

    def test_explicit_recovery_hold_and_unreadable_inventory(self):
        box = self.clone("legend-paused", 4)
        pins = self.repo / "files/cleanup-holds.txt"
        pins.parent.mkdir()
        pins.write_text(str(box / "repo/src/a.py") + "\n")
        self.assertEqual(sp.main(["sweep", "--apply"]), 0)
        self.assertTrue(box.is_dir())
        pins.write_text("relative-path\n")
        self.assertEqual(sp.main(["sweep", "--apply"]), 2)
        self.assertTrue(box.is_dir())

    def test_reference_added_after_planning_prevents_deletion(self):
        box = self.clone("legend-referenced", 3)
        handoff = self.repo / "files/handoffs/paused.md"
        handoff.parent.mkdir(parents=True)
        plan = sp.sweep_plan
        def late_reference(candidates):
            result = plan(candidates)
            handoff.write_text(str(box / "repo/src/a.py"))
            return result
        with patch.object(sp, "sweep_plan", side_effect=late_reference):
            self.assertEqual(sp.main(["sweep", "--apply"]), 0)
        self.assertTrue(box.is_dir())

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


class GrowthSamples(unittest.TestCase):
    """ADV-771 (2026-12-20): growth is the change in size between two recorded samples, not a snapshot and not the bytes of files written."""

    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        self.repo, self.tmp, self.jobs, self.codex = base / "repo", base / "tmp", base / "jobs", base / "codex"
        for d in (self.repo / "files" / "graph-curation", self.repo / "files" / "fulltext", self.repo / ".claude" / "worktrees", self.tmp, self.jobs, self.codex / "visualizations"):
            d.mkdir(parents=True)
        self.samples = base / "samples.tsv"
        patch.object(sp, "TMP", self.tmp).start()
        patch.object(sp, "JOBS", self.jobs).start()
        patch.object(sp, "PROJECTS", base / "no-projects").start()
        patch.object(sp, "CODEX", self.codex).start()
        patch.object(sp, "repo_root", lambda: self.repo).start()
        patch.dict(os.environ, {"LEGEND_STORAGE_SAMPLES": str(self.samples)}).start()
        self.addCleanup(patch.stopall)

    def blob(self, path: Path, mb: float) -> None:
        path.write_bytes(os.urandom(int(mb * 1024 * 1024)))

    def test_a_hard_link_is_counted_once_and_a_symlink_not_at_all(self):
        self.blob(self.repo / "files" / "fulltext" / "a.bin", 2)
        os.link(self.repo / "files" / "fulltext" / "a.bin", self.tmp / "clone.bin")
        os.symlink(self.repo / "files" / "fulltext" / "a.bin", self.tmp / "link.bin")
        sizes = sp.measure(self.repo, str(self.repo))
        self.assertGreaterEqual(sizes["files/fulltext"], 2 * 1024 * 1024)
        self.assertEqual(sizes["tmp"], 0, "the second name of a file already counted, and a symlink, add nothing")

    def test_rewriting_a_file_in_place_is_not_growth_but_adding_bytes_is(self):
        db = self.repo / "files" / "graph-curation" / "catalog.sqlite"
        self.blob(db, 3)
        first = sp.measure(self.repo, str(self.repo))
        self.blob(db, 3)                                   # same size, new bytes, new mtime: "written", not grown
        os.utime(db, (time.time() + 60, time.time() + 60))
        second = sp.measure(self.repo, str(self.repo))
        self.assertEqual(first["files/graph-curation"], second["files/graph-curation"])
        self.blob(self.repo / "files" / "graph-curation" / "new.bin", 1)
        third = sp.measure(self.repo, str(self.repo))
        self.assertEqual(third["files/graph-curation"] - second["files/graph-curation"], 1024 * 1024)

    def test_samples_are_append_only_and_growth_uses_the_run_at_least_half_an_hour_old(self):
        now = 1_800_000_000.0
        sp.record({"worktrees": 1_000, "free": 50_000_000_000}, now - 7200, self.samples)
        sp.record({"worktrees": 1_000 + 2 * 10**9, "free": 46_000_000_000}, now - 600, self.samples)   # too recent to be the baseline
        text = self.samples.read_text()
        self.assertEqual(text.count("utc\tplace\tbytes"), 1)
        self.assertEqual(text.count("\n"), 5)
        before = text
        sp.record({"worktrees": 5}, now, self.samples)
        self.assertTrue(self.samples.read_text().startswith(before), "an earlier sample is never rewritten")
        runs = sp.load_samples(self.samples)
        base_t, rows = sp.growth({"worktrees": 1_000 + 4 * 10**9, "free": 42_000_000_000}, runs, now)
        self.assertEqual(base_t, now - 7200)
        by = {k: (d, r) for k, d, r in rows}
        self.assertEqual(by["worktrees"][0], 4 * 10**9)
        self.assertAlmostEqual(by["worktrees"][1], 2 * 10**9)         # 4 GB over 2 h
        self.assertAlmostEqual(by["free"][1], -4 * 10**9)             # 8 GB over 2 h

    def test_no_baseline_is_said_not_estimated(self):
        now = 1_800_000_000.0
        self.assertIsNone(sp.growth({"free": 1}, {}, now))
        runs = {now - 60: {"free": 1}, now - 40 * 3600: {"free": 2}}   # one too recent, one beyond the horizon
        self.assertIsNone(sp.growth({"free": 1}, runs, now))

    def test_a_place_with_no_earlier_row_is_reported_as_new(self):
        now = 1_800_000_000.0
        base_t, rows = sp.growth({"codex/visualizations": 3 * 10**9, "free": 1}, {now - 3600: {"free": 1}}, now)
        self.assertEqual({k: d for k, d, _ in rows}["codex/visualizations"], 3 * 10**9)

    def test_a_large_write_ahead_log_is_named_as_a_transient(self):
        out = self.repo / "files" / "graph-curation" / "output"
        out.mkdir()
        self.blob(out / "catalog.sqlite-wal", 3)
        self.blob(out / "catalog.sqlite", 3)
        self.assertEqual([name for _, name in sp.transient_files(self.repo, 1_000_000)], ["output/catalog.sqlite-wal"])
        self.assertEqual(sp.transient_files(self.repo, 100_000_000), [])

    def test_the_growth_line_separates_a_write_ahead_log_from_the_trend(self):
        out = self.repo / "files" / "graph-curation" / "output"
        out.mkdir()
        self.blob(out / "catalog.sqlite-wal", 4)
        sizes = sp.measure(self.repo, str(self.repo))
        self.assertGreaterEqual(sizes["transient"], 4 * 1024 * 1024)
        self.assertLessEqual(sizes["transient"], sizes["files/graph-curation"], "the transient is inside the places, never added to them")
        now = 1_800_000_000.0
        before = {"files/graph-curation": 10**9, "free": 50 * 10**9, "unaccounted": 0, "transient": 0}
        after = {"files/graph-curation": 10**9 + 4 * 10**9, "free": 46 * 10**9, "unaccounted": 0, "transient": 4 * 10**9}
        import contextlib, io
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            sp.print_growth(after, {now - 7200: before}, now)
        text = buffer.getvalue()
        self.assertIn("write-ahead logs/journals: +4.00 GB", text)
        self.assertIn("held constant +0.00 GB", text)
        self.assertNotIn("at this rate", text, "free space is flat once the transient is held constant, so no line is projected")
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            sp.print_growth(after, {now - 7200: {k: v for k, v in before.items() if k != "transient"}}, now)
        self.assertIn("predates the transient column", buffer.getvalue())

    def test_report_records_one_sample_unless_told_not_to_and_deletes_nothing(self):
        (self.tmp / "gc-novel.x").mkdir()                                  # a /tmp folder outside the sweep's name filter
        self.blob(self.tmp / "gc-novel.x" / "a.bin", 120)
        self.blob(self.codex / "visualizations" / "run.bin", 1)
        self.assertEqual(sp.cmd_report(type("A", (), {"no_record": True})()), 0)
        self.assertFalse(self.samples.exists())
        self.assertEqual(sp.cmd_report(type("A", (), {"no_record": False})()), 0)
        runs = sp.load_samples(self.samples)
        self.assertEqual(len(runs), 1)
        self.assertIn("codex/visualizations", next(iter(runs.values())))
        self.assertTrue((self.tmp / "gc-novel.x" / "a.bin").exists())
        self.assertEqual([n for _, n in sp.unswept_tmp(100_000_000)], ["gc-novel.x"])

    def test_the_held_back_line_gives_the_one_day_figure_and_says_it_is_not_recoverable(self):
        """ADV-826: 10.2 GB was computed at one hour and read as recoverable; at the 2-day TTL it was 0 and at 1 day 1.2 GB."""
        def scratch(job: str, hours_old: float, mb: int) -> None:
            box = self.jobs / job / "tmp"
            box.mkdir(parents=True)
            self.blob(box / "a.bin", mb)
            stamp = time.time() - hours_old * 3600
            os.utime(box / "a.bin", (stamp, stamp))
            os.utime(box, (stamp, stamp))
        scratch("aaaa0001", 3, 300)                                      # idle 3 h: the one-hour set only
        scratch("bbbb0002", 30, 100)                                     # idle 30 h: also in the one-day set
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            sp.cmd_report(type("A", (), {"no_record": True})())
        line = next(l for l in buffer.getvalue().splitlines() if "idle over 1 h" in l)
        self.assertIn("NOT sweepable at the 2-day TTL", line)
        self.assertIn("Not a recoverable amount", line)
        held, day = (float(x) for x in re.findall(r"(\d+\.\d) GB", line)[:2])
        self.assertGreater(held, day)                                     # 0.4 GB at one hour, 0.1 GB at one day
        self.assertGreater(day, 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
