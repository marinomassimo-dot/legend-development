"""Synthetic windows and mocked delivery only. Never touch the live pilot."""
import io
import subprocess
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4

import harness_feedback as hfl


class Pilot(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "pilot.sqlite3"
        self.thread = str(uuid4())
        self.queue = self.enterContext(patch.object(subprocess, "run"))
        self.enterContext(patch.object(hfl, "inbox", return_value=self.path))

    def close(self, run, *args):
        return hfl.main(["--lead", "kepler", "--run", run, *args])

    def test_duplicates_and_empty_runs(self):
        with redirect_stdout(io.StringIO()):
            hfl.main([])
            self.assertFalse(self.path.exists())
            self.close("T1", "--none", "--thread", self.thread)
            self.close("T1", "--note", "late", "--thread", self.thread)
        self.queue.assert_not_called()
        self.assertEqual([r["delivery"] for r in hfl.rows(self.path)], ["silent"])

    def test_one_message_and_local_recovery(self):
        with redirect_stdout(io.StringIO()):
            self.close("T2", "--note", "first", "--note", "second", "--thread", self.thread,
                       "--tokens", "20", "3000")
            self.close("T3", "--note", "deferred")
        self.queue.assert_called_once()
        cmd = self.queue.call_args.args[0]
        self.assertEqual(cmd[:-1], ["codex", "queue", "--thread", self.thread, "--message"])
        self.assertIn("first • second", cmd[-1])
        self.assertIn("HFL20-01", cmd[-1])
        records = hfl.rows(self.path)
        self.assertEqual(records[0]["feedback_tokens"], 20)
        self.assertEqual([r["delivery"] for r in records], ["queued", "unconfirmed"])
        self.assertIn("to reconcile 1", hfl.summary(records))

    def test_timeout_does_not_lose_feedback_or_duplicate_dispatch(self):
        self.queue.side_effect = subprocess.TimeoutExpired("codex", 15)
        with redirect_stdout(io.StringIO()):
            for _ in range(2):
                self.close("T4", "--note", "slow", "--thread", self.thread)
        self.queue.assert_called_once()
        self.assertEqual(hfl.rows(self.path)[0]["delivery"], "unconfirmed")

    def test_parallel_limit_and_single_final_notice(self):
        def finish(i):
            return hfl.main(["--lead", hfl.LEADS[i % 4], "--run", f"T{i}",
                             "--none", "--thread", self.thread])
        with redirect_stdout(io.StringIO()), ThreadPoolExecutor(4) as pool:
            self.assertEqual(list(pool.map(finish, list(range(24)) * 2)), [0] * 48)
        records = hfl.rows(self.path)
        self.assertEqual(len({r["run"] for r in records}), 20)
        self.assertIn("20/20 CLOSED", hfl.summary(records))
        self.queue.assert_called_once()
        self.assertIn("HFL20-20", self.queue.call_args.args[0][-1])

    def test_invalid_inputs_never_consume_a_slot(self):
        with redirect_stderr(io.StringIO()):
            for flags in ([], ["--note", "x"] * 4, ["--note", "x" * 301],
                          ["--none", "--note", "x"], ["--none", "--tokens", "8", "5"]):
                with self.assertRaises(SystemExit):
                    self.close("BAD", *flags)
        self.assertFalse(self.path.exists())
        self.queue.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
