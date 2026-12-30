"""Synthetic windows and mocked delivery only. Never touch the live inbox."""
import io
import os
import sqlite3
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
        self.path = Path(tmp.name) / "inbox.sqlite3"
        self.thread = str(uuid4())
        self.queue = self.enterContext(patch.object(subprocess, "run"))
        self.enterContext(patch.object(hfl, "inbox", return_value=self.path))

    def close(self, run, *args):
        return hfl.main(["--lead", "kepler", "--run", run, *args])

    def test_exploration_gaps_surface_even_without_other_notes(self):
        with patch.dict(os.environ, CODEX_THREAD_ID=self.thread), redirect_stdout(io.StringIO()):
            hfl.main(["--bind-plan"])
            for state in ("3.5", "unavailable", "skipped"):
                self.close(state, "--none", "--thread", "plan", "--explore-first", state)
        self.assertEqual(self.queue.call_count, 2)
        self.assertEqual([r["explore_first"] for r in hfl.rows(self.path) if hfl.pending(r)],
                         ["unavailable", "skipped"])

    def test_evolvi_no_close_still_wakes_plan_once_and_requires_evidence(self):
        due = "2001-01-01T14:45Z"
        schedule = ["--evolvi", due, "--leads", "strategy-lead", "lavoisier", "kepler"]
        finish = ["--finish-evolvi", due, "--evidence", "verified delivery"]
        with patch.dict(os.environ, CODEX_THREAD_ID=self.thread), redirect_stdout(io.StringIO()) as out:
            hfl.main(["--bind-plan"])
            check = ["--sweep", hfl.route_key(self.path)[1]]
            with patch.dict(os.environ, CODEX_THREAD_ID=str(uuid4())):
                self.assertEqual(hfl.main(schedule), 1)
            self.assertEqual(hfl.main(schedule), 0)
            self.assertEqual(hfl.main(schedule), 0)
            self.assertEqual(hfl.main(schedule[:-1]), 1)
            self.assertEqual(hfl.main(["--pending"]), 0)
            self.assertIn(due, out.getvalue())
            self.assertEqual(hfl.rows(self.path), [])
            with ThreadPoolExecutor(3) as pool:
                self.assertEqual(list(pool.map(hfl.main, [check]*3)), [0]*3)
            self.queue.assert_called_once()
            self.assertIn("EVOLVI", self.queue.call_args.args[0][-2])
            self.assertEqual(self.queue.call_args.args[0][-1], "--resume")
            with patch.dict(os.environ, CODEX_THREAD_ID=str(uuid4())):
                self.assertEqual(hfl.main(finish), 1)
            self.assertEqual(hfl.main(finish), 0)
            self.assertEqual(hfl.main(finish), 1)
            with sqlite3.connect(self.path) as db:
                self.assertEqual(hfl.reviews(db, True), [])
                self.assertEqual(len(hfl.reviews(db, False)), 1)

    def test_evolvi_future_review_is_quiet_and_cannot_close_early(self):
        future = "2100-01-01T00:00Z"
        with patch.dict(os.environ, CODEX_THREAD_ID=self.thread), redirect_stdout(io.StringIO()):
            hfl.main(["--bind-plan"])
            hfl.main(["--evolvi", future, "--leads", "kepler"])
            self.close("T", "--none", "--explore-first", "3.5", "--thread", "plan")
            self.assertEqual(hfl.main(["--sweep", hfl.route_key(self.path)[1]]), 0)
            self.assertEqual(hfl.main(["--finish-evolvi", future, "--evidence", "premature"]), 1)
            self.queue.assert_not_called()

    def test_evolvi_and_overdue_report_share_one_reminder_and_retry_after_outage(self):
        with patch.dict(os.environ, CODEX_THREAD_ID=self.thread), redirect_stdout(io.StringIO()):
            hfl.main(["--bind-plan"])
            self.close("T", "--note", "local detail", "--thread", "plan")
            hfl.main(["--evolvi", "2001-01-01T14:45Z", "--leads", "galeno"])
            with sqlite3.connect(self.path) as db:
                db.execute("UPDATE followup SET next_check=0")
            self.queue.reset_mock()
            self.queue.side_effect = subprocess.TimeoutExpired("codex", 15)
            self.assertEqual(hfl.main(["--sweep", hfl.route_key(self.path)[1]]), 1)
            self.queue.assert_called_once()
            self.assertNotIn("local detail", self.queue.call_args.args[0][-2])
            with sqlite3.connect(self.path) as db:
                for table in ("followup", "evolvi"):
                    delay = db.execute(f"SELECT next_check-unixepoch() FROM {table}").fetchone()[0]
                    self.assertTrue(0 < delay <= 1800)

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

    def test_parallel_admission_continues_after_single_review_notice(self):
        def finish(i):
            return hfl.main(["--lead", hfl.LEADS[i % 4], "--run", f"T{i}",
                             "--none", "--thread", self.thread])
        with redirect_stdout(io.StringIO()), ThreadPoolExecutor(4) as pool:
            self.assertEqual(list(pool.map(finish, list(range(24)) * 2)), [0] * 48)
        records = hfl.rows(self.path)
        self.assertEqual(len({r["run"] for r in records}), 24)
        self.assertIn("24 completed", hfl.summary(records))
        self.assertEqual(records[20]["id"], "HFL-21")
        self.queue.assert_called_once()
        self.assertIn("HFL20-20", self.queue.call_args.args[0][-1])

    def test_review_ack_and_resolution_are_distinct(self):
        with patch.dict(os.environ, CODEX_THREAD_ID=self.thread), redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            hfl.main(["--bind-plan"])
            self.close("T", "--thread", "plan", "--note", "local")
            finish = ["--resolve", "HFL20-01", "--outcome", "applied", "--evidence", "commit and check"]
            with self.assertRaises(SystemExit):
                hfl.main(finish)
            self.assertEqual(hfl.main(["--ack", "HFL20-01"]), 0)
            self.assertTrue(hfl.pending(hfl.rows(self.path)[0]))
            with patch.dict(os.environ, CODEX_THREAD_ID=str(uuid4())), self.assertRaises(SystemExit):
                hfl.main(finish)
            self.assertEqual(hfl.main(finish), 0)
            with self.assertRaises(SystemExit):
                hfl.main(finish)
            self.assertFalse(hfl.pending(hfl.rows(self.path)[0]))
            self.assertEqual(hfl.rows(self.path)[0]["outcome"], "applied")
            self.assertEqual(hfl.main(["--sweep", self.expire()]), 0)
            self.queue.assert_called_once()

    def expire(self):
        with sqlite3.connect(self.path) as db:
            db.execute("UPDATE followup SET next_check=0")
        return hfl.route_key(self.path)[1]

    def test_recovery_coalesces_and_respects_binding_and_no_contact(self):
        with patch.dict(os.environ, CODEX_THREAD_ID=self.thread), redirect_stdout(io.StringIO()):
            hfl.main(["--bind-plan"])
            self.close("A", "--note", "restricted")
            self.close("B", "--none", "--thread", "plan")
            self.close("C", "--note", "private", "--thread", "plan")
            hfl.main(["--ack", "HFL20-03"])
            self.queue.side_effect = subprocess.TimeoutExpired("codex", 15)
            self.close("D", "--note", "uncertain", "--thread", "plan")
            self.queue.side_effect = None
            self.queue.reset_mock()
            self.assertEqual(hfl.main(["--sweep", hfl.route_key(self.path)[1]]), 0)
            self.queue.assert_not_called()
            args = ["--sweep", self.expire()]
            self.assertEqual(hfl.main(["--sweep", "wrong"]), 1)
            self.queue.assert_not_called()
            with ThreadPoolExecutor(4) as pool:
                self.assertEqual(list(pool.map(hfl.main, [args]*4)), [0]*4)
            self.queue.assert_called_once()
            cmd = self.queue.call_args.args[0]
            self.assertIn("--resume", cmd)
            self.assertIn("--pending", cmd[-2])
            self.assertNotIn("private", cmd[-2])
            self.assertNotIn("restricted", cmd[-2])
            self.assertEqual([x["delivery"] for x in hfl.rows(self.path)],
                             ["deferred", "silent", "acknowledged", "unconfirmed"])
            with sqlite3.connect(self.path) as db:
                self.assertEqual(db.execute("SELECT slot FROM followup ORDER BY slot").fetchall(),
                                 [(3,), (4,)])

    def test_restored_binding_outage_retry_and_silence_after_resolution(self):
        with patch.dict(os.environ, CODEX_THREAD_ID=self.thread), redirect_stdout(io.StringIO()):
            self.close("lost", "--note", "local", "--thread", "plan")
            self.queue.assert_not_called()
            hfl.main(["--bind-plan"])
            args = ["--sweep", hfl.route_key(self.path)[1]]
            with sqlite3.connect(self.path) as db:
                db.execute("UPDATE followup SET next_check=0")
            self.queue.side_effect = subprocess.TimeoutExpired("codex", 15)
            self.assertEqual(hfl.main(args), 1)
            with sqlite3.connect(self.path) as db:
                delay = db.execute("SELECT next_check-unixepoch() FROM followup").fetchone()[0]
                self.assertTrue(0 < delay <= 1800)
                db.execute("UPDATE followup SET next_check=0")
            self.queue.side_effect = None
            self.assertEqual(hfl.main(args), 0)
            hfl.main(["--ack", "HFL20-01"])
            with sqlite3.connect(self.path) as db:
                db.execute("UPDATE followup SET next_check=0")
            hfl.main(["--ack", "HFL20-01"])
            self.assertEqual(hfl.main(args), 0)
            self.assertEqual(self.queue.call_count, 3)
            hfl.main(["--resolve", "HFL20-01", "--outcome", "covered", "--evidence", "tests"])
            with sqlite3.connect(self.path) as db:
                db.execute("UPDATE followup SET next_check=0")
            self.assertEqual(hfl.main(args), 0)
            self.assertEqual(self.queue.call_count, 3)

    def test_migration_preserves_pilot_without_claiming_exploration(self):
        with sqlite3.connect(self.path) as db:
            db.execute("""CREATE TABLE runs (slot INTEGER PRIMARY KEY, run TEXT UNIQUE,
                lead TEXT, notes TEXT, feedback_tokens INTEGER, run_tokens INTEGER,
                delivery TEXT, registered_utc TEXT DEFAULT CURRENT_TIMESTAMP)""")
            db.execute("""INSERT INTO runs (slot,run,lead,notes,delivery)
                VALUES (1,'old','kepler','original','acknowledged')""")
        self.assertTrue(hfl.pending(hfl.rows(self.path)[0]))
        with redirect_stdout(io.StringIO()):
            self.close("next", "--none", "--explore-first", "3.5")
        first, second = hfl.rows(self.path)
        self.assertIsNone(first["explore_first"])
        self.assertEqual((first["notes"], first["delivery"]), ("original", "acknowledged"))
        self.assertEqual(second["explore_first"], "3.5")

    def test_legacy_record_and_new_identifier(self):
        with patch.dict(os.environ, CODEX_THREAD_ID=self.thread), redirect_stdout(io.StringIO()):
            hfl.main(["--bind-plan"])
            self.close("old", "--note", "legacy")
            self.assertTrue(hfl.pending(hfl.rows(self.path)[0]))
            for i in range(19):
                self.close(str(i), "--none")
            self.close("new", "--thread", "plan", "--note", "new issue")
            self.assertEqual(hfl.main(["--ack", "HFL-21"]), 0)
            self.assertEqual(hfl.main(["--resolve", "HFL-21", "--outcome", "covered",
                                      "--evidence", "test passed"]), 0)
            self.assertEqual(hfl.rows(self.path)[-1]["outcome"], "covered")
            self.assertEqual([r["slot"] for r in hfl.rows(self.path) if hfl.pending(r)], [1, 20])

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
