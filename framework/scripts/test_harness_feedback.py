"""Synthetic windows and mocked delivery only. Never touch the live pilot."""
import io
import os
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
        self.assertEqual([r["delivery"] for r in records], ["queued", "deferred"])
        self.assertIn("to reconcile 1", hfl.summary(records))

    def test_shared_opt_in_sends_only_a_pointer_for_every_lead(self):
        with patch.dict(os.environ, CODEX_THREAD_ID=self.thread), redirect_stdout(io.StringIO()):
            hfl.main(["--bind-plan"])
            for i, lead in enumerate(hfl.LEADS, 1):
                hfl.main(["--lead", lead, "--run", f"WINDOW-{i}", "--thread", "plan",
                          "--note", "local detail"])
                cmd = self.queue.call_args.args[0]
                self.assertEqual(cmd[:-1], ["codex", "queue", "--thread", self.thread, "--message"])
                self.assertIn(f"HFL20-{i:02}", cmd[-1])
                self.assertNotIn("WINDOW-", cmd[-1])
                self.assertNotIn("local detail", cmd[-1])
        self.assertEqual(self.queue.call_count, len(hfl.LEADS))

    def test_missing_or_invalid_binding_defers_until_recovery(self):
        with redirect_stdout(io.StringIO()):
            self.close("T", "--thread", "plan", "--note", "local")
            self.path.with_suffix(".plan").write_text("wrong")
            hfl.main(["--deliver", "HFL20-01", "--thread", "plan"])
            self.queue.assert_not_called()
            self.assertEqual(hfl.rows(self.path)[0]["delivery"], "deferred")
            with patch.dict(os.environ, CODEX_THREAD_ID=self.thread):
                hfl.main(["--bind-plan"])
            hfl.main(["--deliver", "HFL20-01", "--thread", "plan"])
        self.queue.assert_called_once()

    def test_local_ack_without_resend(self):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.close("T3", "--note", "read locally")
            with patch.dict(os.environ, CODEX_THREAD_ID=self.thread):
                self.assertEqual(hfl.main(["--bind-plan"]), 0)
                with patch.dict(os.environ, CODEX_THREAD_ID=str(uuid4())), self.assertRaises(SystemExit):
                    hfl.main(["--ack", "HFL20-01"])
                self.assertEqual(hfl.main(["--ack", "HFL20-01"]), 0)
            hfl.main(["--deliver", "HFL20-01", "--thread", self.thread])
        self.assertEqual(hfl.rows(self.path)[0]["delivery"], "acknowledged")
        self.queue.assert_not_called()

    def test_concurrent_recovery_is_a_single_first_send(self):
        def recover(_):
            return hfl.main(["--deliver", "HFL20-01", "--thread", self.thread])
        with redirect_stdout(io.StringIO()), ThreadPoolExecutor(4) as pool:
            hfl.main(["--lead", "lavoisier", "--run", "T", "--note", "original"])
            self.assertEqual(list(pool.map(recover, range(6))), [0] * 6)
        self.queue.assert_called_once()
        message = self.queue.call_args.args[0][-1]
        self.assertIn("HFL20-01 · lavoisier · Loop 4 T", message)
        self.assertIn("original", message)
        self.assertEqual([r["delivery"] for r in hfl.rows(self.path)], ["queued"])

    def test_ack_during_send_is_preserved(self):
        with patch.dict(os.environ, CODEX_THREAD_ID=self.thread), redirect_stdout(io.StringIO()):
            hfl.main(["--bind-plan"])
            self.queue.side_effect = lambda *a, **kw: hfl.main(["--ack", "HFL20-01"])
            self.close("T", "--note", "fast", "--thread", self.thread)
        self.assertEqual(hfl.rows(self.path)[0]["delivery"], "acknowledged")

    def test_timeout_does_not_lose_feedback_or_duplicate_dispatch(self):
        self.queue.side_effect = subprocess.TimeoutExpired("codex", 15)
        with redirect_stdout(io.StringIO()):
            for _ in range(2):
                self.close("T4", "--note", "slow", "--thread", self.thread)
            hfl.main(["--deliver", "HFL20-01", "--thread", self.thread])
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
