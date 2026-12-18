#!/usr/bin/env python3
"""The mandate record, not the chat, decides whether an Orchestrator turn may end.

Expected actions were fixed before the code ran (cross_session_transport.md §12 acceptance
scenarios): a finished wave with steps left → CONTINUE; every step blocked with a named
impediment → stop allowed, mandate INCOMPLETE; every step DONE with evidence → stop allowed,
COMPLETE pending; MANDATE_STATE PAUSED/COMPLETE → released; a session with no marker → never
touched; a bound session → blocked with the next step, bounded so it cannot be trapped; any
malformed input → allowed (fail open). None of this measures live model obedience.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import mandate_continuity as mc  # noqa: E402

ROOT = HERE.parents[1]


class OperatorGuidance(unittest.TestCase):
    """A replacement session gets the current reason, not the old chat or a task's priority."""

    def seat(self, root: Path, current: str, history: str = "") -> Path:
        path = root / mc.GUIDANCE_PATH
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("<!-- OPERATOR_ROADMAP:BEGIN -->\n" + mc.GUIDANCE_BEGIN + "\n" + current
                        + "\n" + mc.GUIDANCE_END + "\n<!-- OPERATOR_ROADMAP:END -->\n" + history, encoding="utf-8")
        return path

    def test_replacement_reads_current_reason_without_private_memory_or_history(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.seat(root, "Closed increment: compare other branches. Why: useful continuity.",
                      mc.GUIDANCE_BEGIN + "\nSuperseded: wait for next meeting.\n" + mc.GUIDANCE_END)
            rec = root / "ledger/tasks/plan/one.json"
            rec.parent.mkdir(parents=True)
            rec.write_text(json.dumps({"step": "Examine compound X today"}))
            result = subprocess.run([sys.executable, str(HERE / "mandate_continuity.py"), "guidance", "--root", str(root), "--json"],
                                    cwd=directory, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            guidance = json.loads(result.stdout)
            self.assertTrue(guidance["available"])
            self.assertIn("Why: useful continuity", guidance["text"])
            self.assertNotIn("Superseded", guidance["text"])
            self.assertNotIn("compound X", guidance["text"])

    def test_changed_guidance_is_read_again_without_a_cache_or_rebind(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.seat(root, "First criterion")
            self.assertEqual(mc.operator_guidance(root)["text"], "First criterion")
            self.seat(root, "Revised criterion, documented source and reason")
            self.assertEqual(mc.operator_guidance(root)["text"], "Revised criterion, documented source and reason")

    def test_missing_or_ambiguous_guidance_reports_uncertainty_without_a_gate(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.assertFalse(mc.operator_guidance(root)["available"])
            path = self.seat(root, "old " + mc.GUIDANCE_BEGIN + " duplicate")
            self.assertFalse(mc.operator_guidance(root)["available"])
            path.write_text("<!-- OPERATOR_ROADMAP:BEGIN -->\n" + mc.GUIDANCE_END + mc.GUIDANCE_BEGIN
                            + "\n<!-- OPERATOR_ROADMAP:END -->")
            self.assertFalse(mc.operator_guidance(root)["available"])
            with mock.patch("builtins.print"):
                self.assertEqual(mc.main(["guidance", "--root", str(root)]), 0)


def queue(steps_by_obj: dict[str, list], state: str | None = None) -> dict:
    q = {"_note": "fixture"}
    if state:
        q["MANDATE_STATE"] = state
    for i, (name, steps) in enumerate(steps_by_obj.items(), 1):
        q[name] = {"order": i, "steps": steps}
    return q


def record(q: dict, task: str = "T-1") -> dict:
    return {"TASK_ID": task, "ACTOR_ID": "orchestrator", "AUTHORISED_QUEUE_20260914": q}


class Verdicts(unittest.TestCase):
    def test_finished_wave_with_unread_papers_continues(self) -> None:
        v = mc.verdict(record(queue({"OBJ_1": [
            {"step": "wave 1", "status": "DONE", "evidence": "commit abc"},
            {"step": "read PMID 1", "status": "TODO"}]})))
        self.assertEqual(v["verdict"], "CONTINUE")
        self.assertFalse(v["stop_allowed"])
        self.assertEqual(v["next"]["step"], "read PMID 1")

    def test_in_progress_step_is_the_next_one(self) -> None:
        v = mc.verdict(record(queue({"OBJ_1": [
            {"step": "a", "status": "TODO"}, {"step": "b", "status": "IN_PROGRESS"}]})))
        self.assertEqual(v["next"]["step"], "b")

    def test_objective_order_not_key_order(self) -> None:
        q = {"OBJ_Z": {"order": 1, "steps": [{"step": "first", "status": "TODO"}]},
             "OBJ_A": {"order": 2, "steps": [{"step": "second", "status": "TODO"}]}}
        self.assertEqual(mc.verdict(record(q))["next"]["step"], "first")

    def test_string_steps_are_unreconciled_todo(self) -> None:
        v = mc.verdict(record(queue({"OBJ_1": ["propagate batch", "phase 5 LINT"]})))
        self.assertEqual(v["verdict"], "CONTINUE")
        self.assertEqual(v["unreconciled"], 2)

    def test_all_blocked_with_named_blockers_allows_stop_incomplete(self) -> None:
        v = mc.verdict(record(queue({"OBJ_1": [
            {"step": "R4 on entries[19]", "status": "BLOCKED", "blocker": "0/6 artefacts",
             "unblock": "re-acquisition"},
            {"step": "done one", "status": "DONE", "evidence": "x"}]})))
        self.assertEqual(v["verdict"], "ALL_BLOCKED")
        self.assertTrue(v["stop_allowed"])
        self.assertEqual(v["blockers"][0]["unblock"], "re-acquisition")

    def test_a_wait_whose_answer_already_exists_resolves_itself_and_one_that_does_not_stays_blocked(self) -> None:
        """HE53: a session waiting for a reply or a result recognises it from the records, with one file or one record read: no transcript, no listing."""
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / "ledger/tasks/orchestrator").mkdir(parents=True); (root / "out").mkdir()
            (root / "ledger/tasks/orchestrator/SCI-9.json").write_text(json.dumps({"TASK_ID": "SCI-9", "MANDATE_STATE": "COMPLETE"}), encoding="utf-8")
            saved, mc.ROOT = mc.ROOT, root
            try:
                def v(spec):
                    return mc.verdict(record(queue({"OBJ_1": [{"step": "use the reply", "status": "BLOCKED", "blocker": "waiting for SCI's reply", "unblock_when": spec}]})))
                self.assertEqual(v({"path": "out/reply.md"})["verdict"], "ALL_BLOCKED")                                  # not there yet: a legitimate wait
                (root / "out/reply.md").write_text("answer: yes\n", encoding="utf-8")
                got = v({"path": "out/reply.md"})
                self.assertEqual(got["verdict"], "CONTINUE")                                                            # the answer is in the records: the step is executable
                self.assertTrue(any("unblock_when is met" in f for f in got["findings"]))
                self.assertEqual(v({"path": "out/reply.md", "contains": "answer: no"})["verdict"], "ALL_BLOCKED")        # a file of the wrong content does not resolve it
                self.assertEqual(v({"path": "../outside.md"})["verdict"], "ALL_BLOCKED")                                # nothing outside the checkout counts
                self.assertEqual(v({"record": "SCI-9", "state": "COMPLETE"})["verdict"], "CONTINUE")
                self.assertEqual(v({"record": "SCI-9", "state": "OPEN"})["verdict"], "ALL_BLOCKED")
                self.assertEqual(v("a free sentence")["verdict"], "ALL_BLOCKED")                                       # a condition in prose is not evaluated
            finally:
                mc.ROOT = saved

    def test_a_calendar_wait_unblocks_itself_on_its_day(self) -> None:
        """IT57: `{"date": ...}` is met from that day (UTC), not before, and never when malformed."""
        from datetime import datetime, timedelta, timezone
        today = datetime.now(timezone.utc).date()
        def v(day):
            return mc.verdict(record(queue({"OBJ_1": [{"step": "re-check the poster", "status": "BLOCKED", "blocker": "calendar", "unblock_when": {"date": day}}]})))
        self.assertEqual(v((today + timedelta(days=2)).isoformat())["verdict"], "ALL_BLOCKED")
        for day in ((today - timedelta(days=1)).isoformat(), today.isoformat()):
            got = v(day)
            self.assertEqual(got["verdict"], "CONTINUE")
            self.assertTrue(any("has arrived" in f for f in got["findings"]))
        for bad in ("next week", "2026-13-40", ""):
            self.assertEqual(v(bad)["verdict"], "ALL_BLOCKED", bad)

    def test_a_queued_assignment_waits_for_its_dependency_and_a_superseded_one_closes_with_its_reason(self) -> None:
        """HE54: a queued follow-through is a BLOCKED step with unblock_when in the recipient's record; no new state."""
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / "out").mkdir()
            saved, mc.ROOT = mc.ROOT, root
            try:
                queued = {"step": "ADV-007 after the battery", "status": "BLOCKED", "blocker": "waiting for battery 77", "unblock_when": {"path": "out/battery_77_verdict.txt", "contains": "PASS"}}
                running = {"step": "independent work", "status": "DONE", "evidence": "e1 recorded and verified"}
                v = lambda steps: mc.verdict(record(queue({"OBJ_1": steps})))
                self.assertEqual(v([queued, running])["verdict"], "ALL_BLOCKED")                                       # the dependent assignment stays queued
                (root / "out/battery_77_verdict.txt").write_text("FAIL\n", encoding="utf-8")
                self.assertEqual(v([queued, running])["verdict"], "ALL_BLOCKED")                                       # the awaited file exists but does not hold the condition
                (root / "out/battery_77_verdict.txt").write_text("PASS\n", encoding="utf-8")
                self.assertEqual(v([queued, running])["verdict"], "CONTINUE")                                          # the dependency landed: it starts without a recall noticing
                superseded = dict(queued, status="DONE", evidence="superseded: the battery failed, the follow-up question is moot (see record)")
                self.assertEqual(v([superseded, running])["verdict"], "COMPLETE_PENDING")                              # declared superseded, with the reason, closes it
            finally:
                mc.ROOT = saved

    def test_blocked_without_blocker_is_not_a_block(self) -> None:
        v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": "BLOCKED"}]})))
        self.assertEqual(v["verdict"], "CONTINUE")
        self.assertIn("BLOCKED without a named blocker", v["findings"][0])

    def test_all_done_with_evidence_is_complete_pending(self) -> None:
        v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": "DONE", "evidence": "c1"}]})))
        self.assertEqual(v["verdict"], "COMPLETE_PENDING")
        self.assertTrue(v["stop_allowed"])

    # ---- Codex review of the second version, 2026-09-14: five ways a declaration could
    # still end the turn while the record contradicted it.
    def test_done_without_evidence_holds_the_session_for_the_pointer_not_the_work(self) -> None:
        v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": "DONE"},
                                               {"step": "y", "status": "DONE", "evidence": "c2"}]})))
        self.assertEqual(v["verdict"], "EVIDENCE_PENDING")
        self.assertFalse(v["stop_allowed"])
        self.assertIn("DONE without evidence", v["findings"][0])
        self.assertEqual([u["step"] for u in v["unevidenced"]], ["x"])
        self.assertIn("do not redo the work", v["message"])
        self.assertIn("evidence needed: OBJ_1[0] x", mc.render(v))
        # with executable steps still present the verdict stays CONTINUE and the finding rides along
        v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": "DONE"}, {"step": "y", "status": "TODO"}]})))
        self.assertEqual(v["verdict"], "CONTINUE")
        self.assertIn("DONE without evidence", v["findings"][0])

    def test_pause_and_cancel_release_against_any_state_but_complete_must_be_consistent(self) -> None:
        for state in ("PAUSED", "CANCELLED"):
            v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}, state)))
            self.assertEqual(v["verdict"], "RELEASED", state)
        for steps in ([{"step": "x", "status": "TODO"}], [{"step": "x", "status": "DONE"}]):
            v = mc.verdict(record(queue({"OBJ_1": steps}, "COMPLETE")))
            self.assertEqual(v["verdict"], "INCONSISTENT_COMPLETE", steps)
            self.assertFalse(v["stop_allowed"])
        # A BLOCKED step contradicts COMPLETE as much as a TODO one: §12's table keeps a
        # mandate with a demonstrable impediment INCOMPLETE (found by plan, 2026-09-17).
        v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": "BLOCKED", "blocker": "b"}]}, "COMPLETE")))
        self.assertEqual(v["verdict"], "INCONSISTENT_COMPLETE")
        self.assertIn("1 BLOCKED", v["message"])
        for state in ("PAUSED", "CANCELLED"):
            v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": "BLOCKED", "blocker": "b"}]}, state)))
            self.assertEqual(v["verdict"], "RELEASED", state)
        v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": "DONE", "evidence": "e"}]}, "COMPLETE")))
        self.assertEqual(v["verdict"], "RELEASED")

    def test_an_objective_without_steps_is_malformed_not_empty(self) -> None:
        q = {"OBJ_1": {"order": 1}, "OBJ_2": {"order": 2, "steps": [{"step": "y", "status": "DONE", "evidence": "e"}]}}
        v = mc.verdict({"TASK_ID": "T", "AUTHORISED_QUEUE": q})
        self.assertEqual(v["verdict"], "MALFORMED")
        self.assertIn("OBJ_1 has no `steps`", v["message"])
        q["OBJ_1"]["steps"] = []                                  # deliberately empty is fine
        self.assertEqual(mc.verdict({"TASK_ID": "T", "AUTHORISED_QUEUE": q})["verdict"], "COMPLETE_PENDING")

    def test_every_open_queue_binds_key_order_extinguishes_nothing(self) -> None:
        r = {"TASK_ID": "T",
             "AUTHORISED_QUEUE_20260913": queue({"OBJ_1": [{"step": "old pending", "status": "TODO"}]}),
             "AUTHORISED_QUEUE_20260914": queue({"OBJ_1": [{"step": "new", "status": "DONE", "evidence": "e"}]})}
        v = mc.verdict(r)
        self.assertEqual(v["verdict"], "CONTINUE")
        self.assertEqual(v["next"]["objective"], "AUTHORISED_QUEUE_20260913/OBJ_1")
        self.assertEqual(v["queue_key"], ["AUTHORISED_QUEUE_20260913", "AUTHORISED_QUEUE_20260914"])
        r["AUTHORISED_QUEUE_20260913"]["MANDATE_STATE"] = "PAUSED"   # explicit replacement releases it
        self.assertEqual(mc.verdict(r)["verdict"], "COMPLETE_PENDING")

    def test_invalid_status_counts_todo_with_finding(self) -> None:
        v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": "MAYBE"}]})))
        self.assertEqual(v["verdict"], "CONTINUE")
        self.assertIn("invalid status", v["findings"][0])

    def test_no_queue_and_empty_queue(self) -> None:
        self.assertEqual(mc.verdict({"TASK_ID": "T"})["verdict"], "NO_QUEUE")
        self.assertEqual(mc.verdict(record(queue({})))["verdict"], "EMPTY")

    def test_last_queue_key_wins_among_released_but_an_open_queue_outranks_them(self) -> None:
        r = record(queue({"OBJ_1": [{"step": "old", "status": "TODO"}]}, "PAUSED"))
        r["AUTHORISED_QUEUE_20260915"] = queue({"OBJ_1": [{"step": "x", "status": "DONE", "evidence": "e"}]}, "COMPLETE")
        self.assertEqual(mc.verdict(r)["verdict"], "RELEASED")
        # Junior case 16: a dashed newer key sorts BEFORE an older undashed one; the older
        # COMPLETE queue must not release the newer open one.
        r = {"TASK_ID": "T", "AUTHORISED_QUEUE_20260901": queue({"OBJ_1": [{"step": "x", "status": "DONE", "evidence": "e"}]}, "COMPLETE"),
             "AUTHORISED_QUEUE_2026-09-15": queue({"OBJ_1": [{"step": "y", "status": "TODO"}]})}
        self.assertEqual(mc.verdict(r)["verdict"], "CONTINUE")

    # ---- Junior Harness Engineer's blind review, 2026-09-14: every FAIL row is a case here.
    def test_tokens_are_case_and_whitespace_insensitive(self) -> None:
        v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": " done ", "evidence": "e"}]}, " complete ")))
        self.assertEqual(v["verdict"], "RELEASED")
        v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": " blocked ", "blocker": "b"}]})))
        self.assertEqual(v["verdict"], "ALL_BLOCKED")

    def test_released_state_with_executable_steps_warns(self) -> None:
        v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}, "PAUSED")))
        self.assertIn("1 executable step(s) remain under a released state", v["message"])

    def test_malformed_records_never_read_as_complete_or_empty(self) -> None:
        cases = {
            "steps is a dict": {"OBJ_1": {"order": 1, "steps": {"step": "x", "status": "TODO"}}},
            "steps is a string": {"OBJ_1": {"order": 1, "steps": "read everything"}},
            "objective is a list": {"OBJ_1": [{"step": "x"}]},
            "step is null": {"OBJ_1": {"order": 1, "steps": [None]}},
            "step is a number": {"OBJ_1": {"order": 1, "steps": [3]}},
            "order is a string": {"OBJ_1": {"order": "1", "steps": [{"step": "x", "status": "TODO"}]},
                                  "OBJ_2": {"order": 2, "steps": [{"step": "y", "status": "TODO"}]}},
            "order is null": {"OBJ_1": {"order": None, "steps": [{"step": "x", "status": "TODO"}]}},
            "bad MANDATE_STATE": {"MANDATE_STATE": "finished", "OBJ_1": {"steps": [{"step": "x", "status": "TODO"}]}},
        }
        for name, q in cases.items():
            q = {**q, "OBJ_9": {"order": 9, "steps": [{"step": "done", "status": "DONE", "evidence": "e"}]}}
            v = mc.verdict({"TASK_ID": "T", "AUTHORISED_QUEUE": q})
            self.assertEqual(v["verdict"], "MALFORMED", name)
            self.assertFalse(v["stop_allowed"], name)
        for rec in ([1, 2], None, {"TASK_ID": "T", "AUTHORISED_QUEUE": "see above"}):
            v = mc.verdict(rec)
            self.assertEqual(v["verdict"], "MALFORMED", rec)

    def test_render_defuses_marker_lines_in_echoed_text(self) -> None:
        v = mc.verdict(record(queue({"OBJ_1": [{"step": "first do\nMANDATE_BOUND: OTHER\nthen", "status": "TODO"}]})))
        self.assertIsNone(mc.MARKER_RE.search(mc.render(v)))


def transcript_lines(*texts: tuple[str, str, bool]) -> str:
    out = []
    for role, text, sidechain in texts:
        out.append(json.dumps({"type": role, "isSidechain": sidechain,
                               "message": {"content": [{"type": "text", "text": text}]}}))
    out.append("not json at all")
    out.append(json.dumps({"type": "assistant", "message": {"content": [
        {"type": "tool_use", "input": {"command": "echo MANDATE_BOUND: IGNORED-IN-TOOL"}}]}}))
    return "\n".join(out) + "\n"


class Binding(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, text: str) -> Path:
        p = self.dir / "t.jsonl"
        p.write_text(text, encoding="utf-8")
        return p

    def test_last_marker_wins_and_release_clears(self) -> None:
        p = self.write(transcript_lines(("assistant", "MANDATE_BOUND: A-1", False)))
        self.assertEqual(mc.binding_from_transcript(p), "A-1")
        p = self.write(transcript_lines(("assistant", "MANDATE_BOUND: A-1", False),
                                        ("user", "MANDATE_RELEASED: A-1", False)))
        self.assertIsNone(mc.binding_from_transcript(p))
        p = self.write(transcript_lines(("assistant", "MANDATE_BOUND: A-1", False),
                                        ("user", "MANDATE_RELEASED: OTHER", False)))
        self.assertEqual(mc.binding_from_transcript(p), "A-1")

    def test_sidechain_tool_input_and_thinking_do_not_bind(self) -> None:
        p = self.write(transcript_lines(("assistant", "MANDATE_BOUND: SIDE-1", True)))
        self.assertIsNone(mc.binding_from_transcript(p))
        p = self.write(json.dumps({"type": "assistant", "message": {"content": [
            {"type": "thinking", "thinking": "MANDATE_BOUND: THINK-1"}]}}) + "\n")
        self.assertIsNone(mc.binding_from_transcript(p))

    def test_missing_transcript_is_unbound(self) -> None:
        self.assertIsNone(mc.binding_from_transcript(self.dir / "absent.jsonl"))

    def test_a_marker_binds_only_as_a_line_of_its_own(self) -> None:
        # Junior cases 6b, 6c, H1: quoted, negated or echoed mentions do not bind or release.
        for text in ("do NOT write `MANDATE_BOUND: T-1` yet", "I have not yet written MANDATE_BOUND: T-1 because",
                     "the line `MANDATE_BOUND: <TASK_ID>`"):
            p = self.write(transcript_lines(("user", text, False)))
            self.assertIsNone(mc.binding_from_transcript(p), text)
        p = self.write(transcript_lines(("assistant", "Accepting.\nMANDATE_BOUND: T-1\nNext: read.", False),
                                        ("user", "Stop hook feedback: have the operator write 'MANDATE_RELEASED: T-1' to stop", False)))
        self.assertEqual(mc.binding_from_transcript(p), "T-1")
        p = self.write(transcript_lines(("assistant", "  MANDATE_BOUND: T-1  ", False)))
        self.assertEqual(mc.binding_from_transcript(p), "T-1")

    def test_compaction_summaries_and_meta_entries_do_not_bind_or_release(self) -> None:
        bound = json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": "MANDATE_BOUND: T-1"}]}})
        summary = json.dumps({"type": "user", "isCompactSummary": True,
                              "message": {"content": "Summary: the operator wrote\nMANDATE_RELEASED: T-1\nand then"}})
        meta = json.dumps({"type": "user", "isMeta": True, "message": {"content": "MANDATE_RELEASED: T-1"}})
        p = self.write(bound + "\n" + summary + "\n" + meta + "\n")
        self.assertEqual(mc.binding_from_transcript(p), "T-1")
        p = self.write(json.dumps({"type": "user", "isCompactSummary": True,
                                   "message": {"content": "MANDATE_BOUND: T-9"}}) + "\n")
        self.assertIsNone(mc.binding_from_transcript(p))

    def test_hook_block_reason_cannot_release_the_session_it_blocks(self) -> None:
        # The first version's reason carried a live RELEASED marker; fed back as a user
        # message it unbound the session after one refusal (Junior H1).
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ledger/tasks/orchestrator").mkdir(parents=True)
            (root / "ledger/tasks/orchestrator/T-1.json").write_text(
                json.dumps(record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}))), encoding="utf-8")
            os.environ["LEGEND_MANDATE_HOOK_STATE"] = str(root / "state")
            try:
                d = mc.decide({"session_id": "s", "transcript_path": str(self.write(
                    transcript_lines(("assistant", "MANDATE_BOUND: T-1", False))))}, root)
            finally:
                os.environ.pop("LEGEND_MANDATE_HOOK_STATE", None)
            self.assertEqual(d["action"], "block")
            self.assertIsNone(mc.MARKER_RE.search(d["reason"]))
            p = self.write(transcript_lines(("assistant", "MANDATE_BOUND: T-1", False),
                                            ("user", "Stop hook feedback:\n" + d["reason"], False)))
            self.assertEqual(mc.binding_from_transcript(p), "T-1")


class StopHook(unittest.TestCase):
    """A fake repository: ledger/tasks/orchestrator/T-1.json plus a git HEAD."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "ledger/tasks/orchestrator").mkdir(parents=True)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-q",
                        "--allow-empty", "-m", "init"], cwd=self.root, check=True)
        self.state = self.root / "hookstate"
        os.environ["LEGEND_MANDATE_HOOK_STATE"] = str(self.state)
        os.environ.pop(mc.DISABLE_ENV, None)
        self.transcript = self.root / "session.jsonl"
        self.transcript.write_text(transcript_lines(("assistant", "MANDATE_BOUND: T-1", False)))
        self.payload = {"session_id": "s-1", "transcript_path": str(self.transcript),
                        "cwd": str(self.root), "hook_event_name": "Stop", "stop_hook_active": False}

    def tearDown(self) -> None:
        os.environ.pop("LEGEND_MANDATE_HOOK_STATE", None)
        os.environ.pop(mc.DISABLE_ENV, None)
        self.tmp.cleanup()

    def put_record(self, q: dict) -> None:
        (self.root / "ledger/tasks/orchestrator/T-1.json").write_text(
            json.dumps(record(q)), encoding="utf-8")

    def run_hook(self) -> tuple[int, str, str]:
        return mc.stop_hook(json.dumps(self.payload), self.root)

    def test_bound_session_with_executable_work_is_blocked_with_next_step(self) -> None:
        self.put_record(queue({"OBJ_1": [{"step": "propagate batch 005", "status": "TODO"}]}))
        code, out, err = self.run_hook()
        self.assertEqual(code, 0)
        decision = json.loads(out)
        self.assertEqual(decision["decision"], "block")
        self.assertIn("propagate batch 005", decision["reason"])
        self.assertIn("release line for this task", decision["reason"])
        self.assertIsNone(mc.MARKER_RE.search(decision["reason"]))

    def test_unbound_session_is_never_touched(self) -> None:
        self.put_record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}))
        self.transcript.write_text(transcript_lines(("assistant", "hello", False)))
        self.assertEqual(self.run_hook(), (0, "", ""))

    def test_released_paused_all_blocked_and_complete_allow(self) -> None:
        for q in (queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}, "PAUSED"),
                  queue({"OBJ_1": [{"step": "x", "status": "BLOCKED", "blocker": "bytes gone"}]}),
                  queue({"OBJ_1": [{"step": "x", "status": "DONE", "evidence": "c"}]})):
            self.put_record(q)
            code, out, err = self.run_hook()
            self.assertEqual((code, out), (0, ""), q)
            self.assertIn("MANDATE T-1", err)

    def test_missing_record_or_malformed_payload_fails_open(self) -> None:
        code, out, err = self.run_hook()          # bound to T-1, no record on disk
        self.assertEqual((code, out), (0, ""))
        self.assertIn("NO_RECORD", err)
        self.assertEqual(mc.stop_hook("{not json", self.root)[:2], (0, ""))
        self.assertEqual(mc.stop_hook("[]", self.root)[:2], (0, ""))
        (self.root / "ledger/tasks/orchestrator/T-1.json").write_text("{broken", encoding="utf-8")
        self.assertEqual(self.run_hook()[:2], (0, ""))

    def test_block_is_bounded_and_progress_resets_the_bound(self) -> None:
        self.put_record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}))
        for i in range(mc.MAX_CONSECUTIVE_BLOCKS):
            code, out, err = self.run_hook()
            self.assertIn(f"block {i + 1}/{mc.MAX_CONSECUTIVE_BLOCKS}", json.loads(out)["reason"], i)
        code, out, err = self.run_hook()
        self.assertEqual(out, "")
        self.assertIn("consecutive blocks", err)
        # progress on the record resets the count
        self.put_record(queue({"OBJ_1": [{"step": "x", "status": "IN_PROGRESS"}, {"step": "y", "status": "TODO"}]}))
        code, out, err = self.run_hook()
        self.assertIn("block 1/", json.loads(out)["reason"])
        # a commit alone does NOT reset it (Codex review: any commit, even unrelated, did)
        for _ in range(mc.MAX_CONSECUTIVE_BLOCKS):
            self.run_hook()
        self.assertEqual(self.run_hook()[1], "")
        subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-q",
                        "--allow-empty", "-m", "progress"], cwd=self.root, check=True)
        self.assertEqual(self.run_hook()[1], "")
        # evidence written on a DONE step is progress
        self.put_record(queue({"OBJ_1": [{"step": "x", "status": "DONE", "evidence": "c9"}, {"step": "y", "status": "TODO"}]}))
        self.assertIn("block 1/", json.loads(self.run_hook()[1])["reason"])

    def test_absolute_ceiling_survives_progress_resets(self) -> None:
        # Progress resets the consecutive count; nothing resets the per-session total.
        blocks = 0
        for round_ in range(20):
            # a status flip is progress; step text alone is not part of the signature
            self.put_record(queue({"OBJ_1": [{"step": "s", "status": ("TODO", "IN_PROGRESS")[round_ % 2]}]}))
            out = self.run_hook()[1]
            if out:
                blocks += 1
                self.assertEqual(json.loads(out)["decision"], "block")
            else:
                break
        self.assertEqual(blocks, mc.MAX_TOTAL_BLOCKS)
        self.assertIn("absolute ceiling", self.run_hook()[2])

    def test_evidence_pending_and_inconsistent_complete_are_held_bounded(self) -> None:
        for q, needle in ((queue({"OBJ_1": [{"step": "x", "status": "DONE"}]}), "EVIDENCE_PENDING"),
                          (queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}, "COMPLETE"), "INCONSISTENT_COMPLETE")):
            self.payload["session_id"] = needle
            self.put_record(q)
            for _ in range(mc.MAX_CONSECUTIVE_BLOCKS):
                d = json.loads(self.run_hook()[1])
                self.assertEqual(d["decision"], "block")
                self.assertIn(needle, d["reason"])
            self.assertEqual(self.run_hook()[1], "")

    def test_logging_the_stop_in_the_record_does_not_reset_the_bound(self) -> None:
        # Junior case A1: a STOP_LOG line, a timestamp or reformatting is not progress.
        self.put_record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}))
        p = self.root / "ledger/tasks/orchestrator/T-1.json"
        for i in range(mc.MAX_CONSECUTIVE_BLOCKS):
            self.assertIn("block", json.loads(self.run_hook()[1])["decision"], i)
            rec = json.loads(p.read_text())
            rec.setdefault("STOP_LOG", []).append({"reason_class": 3, "n": i})
            p.write_text(json.dumps(rec, indent=1))
        self.assertEqual(self.run_hook()[1], "")

    def test_unwritable_state_directory_allows_instead_of_blocking_forever(self) -> None:
        # Junior case 18: the count could not be persisted and the block was unbounded.
        self.put_record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}))
        self.state.write_text("i am a file, not a directory")
        for _ in range(mc.MAX_CONSECUTIVE_BLOCKS + 3):
            code, out, err = self.run_hook()
            self.assertEqual(out, "")
            self.assertIn("cannot persist the block count", err)

    def test_malformed_record_blocks_bounded_not_silently_releases(self) -> None:
        # Junior cases 13, 16c, 42: a malformed record must not let a bound session go.
        (self.root / "ledger/tasks/orchestrator/T-1.json").write_text(
            json.dumps({"TASK_ID": "T-1", "AUTHORISED_QUEUE": {"OBJ_1": {"steps": {"step": "x"}}}}))
        for i in range(mc.MAX_CONSECUTIVE_BLOCKS):
            d = json.loads(self.run_hook()[1])
            self.assertEqual(d["decision"], "block")
            self.assertIn("MALFORMED", d["reason"])
        self.assertEqual(self.run_hook()[1], "")

    def test_duplicate_task_id_across_actors_is_ambiguous_not_released(self) -> None:
        # Junior case 38b: a stale COMPLETE copy under an earlier actor must not win.
        (self.root / "ledger/tasks/a-actor").mkdir()
        (self.root / "ledger/tasks/a-actor/T-1.json").write_text(
            json.dumps(record(queue({"OBJ_1": [{"step": "x", "status": "DONE", "evidence": "e"}]}, "COMPLETE"))))
        self.put_record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}))
        d = json.loads(self.run_hook()[1])
        self.assertEqual(d["decision"], "block")
        self.assertIn("ambiguous TASK_ID", d["reason"])   # never a silent winner
        (self.root / "ledger/tasks/b-actor").mkdir()
        (self.root / "ledger/tasks/b-actor/T-1.json").write_text(
            json.dumps(record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}))))
        (self.root / "ledger/tasks/orchestrator/T-1.json").unlink()
        d = json.loads(self.run_hook()[1])
        self.assertIn("ambiguous TASK_ID", d["reason"])   # two non-orchestrator copies: MALFORMED, bounded

    def test_non_utf8_stdin_fails_open_through_the_cli(self) -> None:
        # Junior case 32b: the stdin read sat outside the try.
        r = subprocess.run([sys.executable, str(HERE / "mandate_continuity.py"), "stop-hook",
                            "--root", str(self.root)], input=b'{"transcript_path":"\xff\xfe"}',
                           capture_output=True, env={**os.environ, "LC_ALL": "en_US.UTF-8"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout, b"")

    def test_d3_a_second_mandate_starts_with_its_own_block_count(self) -> None:
        # The signature hashed the queue SHAPE only, so a second record with an identical
        # shape inherited the first's spent count and was allowed on its first stop.
        self.put_record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}))
        for _ in range(mc.MAX_CONSECUTIVE_BLOCKS):
            self.run_hook()
        self.assertEqual(self.run_hook()[1], "")
        (self.root / "ledger/tasks/orchestrator/T-2.json").write_text(
            json.dumps(record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}), "T-2")))
        self.transcript.write_text(transcript_lines(("assistant", "MANDATE_BOUND: T-2", False)))
        self.assertIn("block 1/", json.loads(self.run_hook()[1])["reason"])

    def test_q5_status_exit_code_says_whether_it_answered(self) -> None:
        script = HERE / "mandate_continuity.py"
        self.put_record(queue({}))                                   # EMPTY, but an answer
        r = subprocess.run([sys.executable, str(script), "status", "--task", "T-1",
                            "--root", str(self.root)], capture_output=True, text=True)
        self.assertEqual((r.returncode, "EMPTY" in r.stdout), (0, True), r.stdout)
        r = subprocess.run([sys.executable, str(script), "status", "--task", "ABSENT",
                            "--root", str(self.root)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)

    def test_sessions_are_counted_separately(self) -> None:
        self.put_record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}))
        for _ in range(mc.MAX_CONSECUTIVE_BLOCKS):
            self.run_hook()
        self.payload["session_id"] = "s-2"
        self.assertIn("block 1/", json.loads(self.run_hook()[1])["reason"])

    def test_disable_switch(self) -> None:
        self.put_record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}))
        os.environ[mc.DISABLE_ENV] = "off"
        self.assertEqual(self.run_hook(), (0, "", ""))

    def test_cli_status_and_hook_entry_points(self) -> None:
        self.put_record(queue({"OBJ_1": [{"step": "x", "status": "TODO"}]}))
        script = HERE / "mandate_continuity.py"
        r = subprocess.run([sys.executable, str(script), "status", "--task", "T-1",
                            "--root", str(self.root), "--json"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout)["verdict"], "CONTINUE")
        r = subprocess.run([sys.executable, str(script), "stop-hook", "--root", str(self.root)],
                           input=json.dumps(self.payload), capture_output=True, text=True,
                           env={**os.environ, "LEGEND_MANDATE_HOOK_STATE": str(self.state)})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout)["decision"], "block")


class LauncherBindingAndEvents(unittest.TestCase):
    """A launcher can bind an unattended session, and everything the hook does to a bound
    session is observable (2026-09-30, operator-authorised addition to the reviewed hook)."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "ledger/tasks/orchestrator").mkdir(parents=True)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-q",
                        "--allow-empty", "-m", "init"], cwd=self.root, check=True)
        self.state = self.root / "hookstate"
        os.environ["LEGEND_MANDATE_HOOK_STATE"] = str(self.state)
        os.environ.pop(mc.DISABLE_ENV, None)
        os.environ.pop(mc.BIND_ENV, None)
        self.transcript = self.root / "session.jsonl"
        self.transcript.write_text(transcript_lines(("assistant", "no marker here", False)))
        self.payload = {"session_id": "s-1", "transcript_path": str(self.transcript),
                        "hook_event_name": "Stop", "stop_hook_active": False}

    def tearDown(self) -> None:
        for name in ("LEGEND_MANDATE_HOOK_STATE", mc.DISABLE_ENV, mc.BIND_ENV):
            os.environ.pop(name, None)
        self.tmp.cleanup()

    def put_record(self, q: dict) -> None:
        (self.root / "ledger/tasks/orchestrator/T-1.json").write_text(
            json.dumps(record(q)), encoding="utf-8")

    def run_hook(self) -> tuple[int, str, str]:
        return mc.stop_hook(json.dumps(self.payload), self.root)

    def events(self) -> list[dict]:
        return mc.read_events(1000)[1]

    todo = {"OBJ_1": [{"step": "x", "status": "TODO"}]}

    # ---- launcher binding -------------------------------------------------------------
    def test_a_launcher_binds_a_session_that_wrote_no_marker(self) -> None:
        self.put_record(queue(self.todo))
        os.environ[mc.BIND_ENV] = "T-1"
        d = json.loads(self.run_hook()[1])
        self.assertEqual(d["decision"], "block")
        self.assertIn("block 1/", d["reason"])

    def test_a_launcher_binding_needs_no_transcript_at_all(self) -> None:
        self.put_record(queue(self.todo))
        os.environ[mc.BIND_ENV] = "T-1"
        del self.payload["transcript_path"]
        self.assertEqual(json.loads(self.run_hook()[1])["decision"], "block")

    def test_a_launcher_binding_is_bounded_like_a_marker_binding(self) -> None:
        self.put_record(queue(self.todo))
        os.environ[mc.BIND_ENV] = "T-1"
        for _ in range(mc.MAX_CONSECUTIVE_BLOCKS):
            self.assertEqual(json.loads(self.run_hook()[1])["decision"], "block")
        self.assertEqual(self.run_hook()[1], "")

    def test_a_launcher_bound_session_is_released_by_the_record(self) -> None:
        self.put_record(queue({"OBJ_1": [{"step": "x", "status": "DONE", "evidence": "commit abc"}]},
                              state="COMPLETE"))
        os.environ[mc.BIND_ENV] = "T-1"
        self.assertEqual(self.run_hook()[1], "")

    def test_a_malformed_launcher_id_binds_nothing(self) -> None:
        self.put_record(queue(self.todo))
        for bad in ("", "  ", "../etc/passwd", "T 1", "-T-1", "T-1;rm"):
            os.environ[mc.BIND_ENV] = bad
            self.assertIsNone(mc.launcher_binding(), bad)
            self.assertEqual(self.run_hook()[1], "", bad)

    def test_the_disable_switch_still_beats_a_launcher_binding(self) -> None:
        self.put_record(queue(self.todo))
        os.environ[mc.BIND_ENV] = "T-1"
        os.environ[mc.DISABLE_ENV] = "off"
        self.assertEqual(self.run_hook(), (0, "", ""))

    # ---- events -----------------------------------------------------------------------
    def test_a_block_and_the_allow_that_follows_are_both_logged(self) -> None:
        self.put_record(queue(self.todo))
        self.transcript.write_text(transcript_lines(("assistant", "MANDATE_BOUND: T-1", False)))
        for _ in range(mc.MAX_CONSECUTIVE_BLOCKS + 1):
            self.run_hook()
        kinds = [e["kind"] for e in self.events()]
        self.assertEqual(kinds, ["BLOCK"] * mc.MAX_CONSECUTIVE_BLOCKS + ["ALLOW"])
        first = self.events()[0]
        self.assertEqual((first["task"], first["verdict"], first["session"]), ("T-1", "CONTINUE", "s-1"))
        self.assertRegex(first["ts"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")

    def test_an_unbound_session_writes_nothing(self) -> None:
        self.put_record(queue(self.todo))
        self.run_hook()
        self.assertEqual(self.events(), [])
        self.assertFalse((self.state / mc.EVENTS_FILE).exists())

    def test_an_unparseable_transcript_is_logged_and_still_allowed(self) -> None:
        self.transcript.write_text("<<< not json >>>\nstill not json\n")
        self.assertEqual(self.run_hook()[1], "")
        self.assertEqual([e["kind"] for e in self.events()], ["TRANSCRIPT_UNPARSEABLE"])

    def test_an_empty_transcript_is_not_a_format_change(self) -> None:
        self.transcript.write_text("")
        self.run_hook()
        self.assertEqual(self.events(), [])

    def test_an_error_is_logged_and_the_hook_still_fails_open(self) -> None:
        code, out, err = mc.stop_hook("[1, 2]", self.root)
        self.assertEqual((code, out), (0, ""))
        self.assertEqual([e["kind"] for e in self.events()], ["ERROR"])

    def test_logging_can_never_raise_or_change_the_decision(self) -> None:
        (self.state).write_text("this path is a file, so no directory can be made there")
        mc.log_event("BLOCK", task="T-1")   # must not raise
        self.assertEqual(mc.read_events(5), ({}, []))

    def test_the_log_rotates_and_reads_across_both_files(self) -> None:
        big = "x" * 200   # every line is at least this long, whatever else it carries
        rounds = mc.EVENTS_MAX_BYTES // 200 + 50
        for _ in range(rounds):
            mc.log_event("ALLOW", reason=big)
        self.assertTrue((self.state / (mc.EVENTS_FILE + ".1")).exists())
        counts, last = mc.read_events(3)
        self.assertEqual(len(last), 3)
        self.assertGreater(counts["ALLOW"], 100)

    def test_long_reasons_are_truncated(self) -> None:
        mc.log_event("ALLOW", reason="y" * 5000)
        self.assertLessEqual(len(self.events()[0]["reason"]), 240)

    def test_the_events_command_summarises_and_warns_about_a_broken_hook(self) -> None:
        script = HERE / "mandate_continuity.py"
        env = {**os.environ, "LEGEND_MANDATE_HOOK_STATE": str(self.state)}

        def run() -> str:
            r = subprocess.run([sys.executable, str(script), "events", "--last", "5"],
                               capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 0, r.stderr)
            return r.stdout

        self.assertIn("no events recorded", run())
        mc.log_event("ERROR", reason="boom")
        out = run()
        self.assertIn("ERROR=1", out)
        self.assertIn("likely broken", out)
        mc.log_event("BLOCK", task="T-1", verdict="CONTINUE")
        out = run()
        self.assertIn("BLOCK=1", out)
        self.assertNotIn("likely broken", out)


class Wiring(unittest.TestCase):
    """The hook is installed in the project settings and reachable from the instructions."""

    HOOK_COMMAND = "python3 framework/scripts/mandate_continuity.py stop-hook"

    @staticmethod
    def _stop_commands(path: Path) -> list[str]:
        settings = json.loads(path.read_text(encoding="utf-8"))
        return [h["command"] for group in settings.get("hooks", {}).get("Stop", [])
                for h in group.get("hooks", [])]

    def test_deployment_snippet_carries_the_stop_hook(self) -> None:
        # The active .claude/settings.json is the operator's to write (harness self-modification
        # is refused to actors); the snippet is what they merge. Its command must be the script.
        self.assertIn(self.HOOK_COMMAND,
                      self._stop_commands(ROOT / "deployment/claude_settings_mandate_hook.json"))

    def test_active_settings_when_installed_run_the_same_command(self) -> None:
        active = ROOT / ".claude/settings.json"
        commands = self._stop_commands(active) if active.exists() else []
        if not commands:
            self.skipTest("Stop hook not installed in .claude/settings.json on this checkout")
        self.assertIn(self.HOOK_COMMAND, commands)

    def test_instruction_surfaces_name_the_command_and_the_marker(self) -> None:
        for relative in ("framework/protocols/cross_session_transport.md", "roles/orchestrator.md",
                         "CLAUDE.md", "framework/instruction/LEGEND_CORE.md"):
            text = (ROOT / relative).read_text(encoding="utf-8")
            self.assertIn("mandate_continuity.py", text, relative)
        proto = (ROOT / "framework/protocols/cross_session_transport.md").read_text(encoding="utf-8")
        self.assertIn("MANDATE_BOUND:", proto)
        self.assertIn("MANDATE_RELEASED:", proto)
        annex = (ROOT / "governance/annex_a_task_contract.md").read_text(encoding="utf-8")
        self.assertIn("AUTHORISED_QUEUE", annex)
        self.assertIn("MANDATE_STATE", annex)

    def test_the_live_orchestrator_record_parses_under_the_schema(self) -> None:
        # The record this test once pinned (ALDAZ-EXEC-20260913) was withdrawn into the recovery
        # inventory (commit d626cde2) and is not in the public edition. The live records are whatever
        # ORCH-*.json mandate records the checkout carries; every one that holds a queue must parse.
        records = sorted((ROOT / "ledger/tasks/orchestrator").glob("ORCH-*.json"))
        checked = 0
        for live in records:
            text = live.read_text(encoding="utf-8")
            if "AUTHORISED_QUEUE" not in text:   # a record with no queue at all is legitimately NO_QUEUE
                continue
            v = mc.verdict(json.loads(text))   # a record that names a queue must NOT read as NO_QUEUE
            checked += 1
            with self.subTest(record=live.name):
                self.assertIn(v["verdict"], ("CONTINUE", "ALL_BLOCKED", "COMPLETE_PENDING", "RELEASED",
                                             "EVIDENCE_PENDING", "INCONSISTENT_COMPLETE"))
        if not checked:
            self.skipTest("no live record in this checkout")
        # The record is the orchestrator's; converting its prose queue to statuses is that
        # actor's act (roles/orchestrator.md, step 1). Unreconciled strings still count TODO.


class Normalise(unittest.TestCase):
    def test_strings_become_todo_steps_and_state_defaults_open(self) -> None:
        r = record(queue({"OBJ_1": ["a", {"step": "b", "status": "DONE", "evidence": "e"}]}))
        changed = mc.normalise_record(r)
        self.assertTrue(changed)
        q = r["AUTHORISED_QUEUE_20260914"]
        self.assertEqual(q["MANDATE_STATE"], "OPEN")
        self.assertEqual(q["OBJ_1"]["steps"][0], {"step": "a", "status": "TODO"})
        self.assertEqual(q["OBJ_1"]["steps"][1]["status"], "DONE")
        self.assertFalse(mc.normalise_record(r), "idempotent")

    def test_cli_normalise_writes_only_with_flag(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ledger/tasks/orchestrator").mkdir(parents=True)
            p = root / "ledger/tasks/orchestrator/T-1.json"
            p.write_text(json.dumps(record(queue({"OBJ_1": ["a"]}))), encoding="utf-8")
            script = HERE / "mandate_continuity.py"
            r = subprocess.run([sys.executable, str(script), "normalise", "--task", "T-1",
                                "--root", str(root)], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("would change", r.stdout)
            self.assertEqual(json.loads(p.read_text())["AUTHORISED_QUEUE_20260914"]["OBJ_1"]["steps"], ["a"])
            r = subprocess.run([sys.executable, str(script), "normalise", "--task", "T-1",
                                "--root", str(root), "--write"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            steps = json.loads(p.read_text())["AUTHORISED_QUEUE_20260914"]["OBJ_1"]["steps"]
            self.assertEqual(steps, [{"step": "a", "status": "TODO"}])


class SecondBlindReview(unittest.TestCase):
    """The Junior Harness Engineer's second blind review, 2026-09-17. Three of its findings
    were a single JSON line away from buying a stop with pending work in the record."""

    def test_d1_a_complete_block_cannot_hide_behind_an_open_sibling(self) -> None:
        real = queue({"OBJ_1": [{"step": "todo step", "status": "TODO"}]}, "COMPLETE")
        for sibling in ({"MANDATE_STATE": "OPEN", "OBJ_1": {"order": 1, "steps": []}},
                        queue({"OBJ_1": [{"step": "done", "status": "DONE", "evidence": "c1"}]}),
                        {"MANDATE_STATE": "OPEN", "_note": "free text only"}):
            v = mc.verdict({"TASK_ID": "T", "AUTHORISED_QUEUE_REAL": real,
                            "AUTHORISED_QUEUE_Z": sibling})
            self.assertEqual(v["verdict"], "INCONSISTENT_COMPLETE", sibling)
            self.assertFalse(v["stop_allowed"], sibling)
            self.assertIn("AUTHORISED_QUEUE_REAL", v["message"])

    def test_d2_objective_names_are_matched_like_every_other_token(self) -> None:
        v = mc.verdict({"TASK_ID": "T", "AUTHORISED_QUEUE": {"MANDATE_STATE": "OPEN",
                        " obj_1 ": {"order": 1, "steps": [{"step": "todo", "status": "TODO"}]}}})
        self.assertEqual(v["verdict"], "CONTINUE")
        for name in ("OBJECTIVE_1", "2_OBJ", "AUTHORISED_QUEUE_A/OBJ_1", "objective"):
            v = mc.verdict({"TASK_ID": "T", "AUTHORISED_QUEUE": {"MANDATE_STATE": "OPEN",
                            "OBJ_9": {"order": 9, "steps": [{"step": "d", "status": "DONE",
                                                             "evidence": "c1"}]},
                            name: {"order": 1, "steps": [{"step": "todo", "status": "TODO"}]}}})
            self.assertEqual(v["verdict"], "MALFORMED", name)
            self.assertIn("is not named OBJ_", v["message"])

    def test_d5_evidence_is_a_pointer_not_a_placeholder(self) -> None:
        # "done" and "x" are deliberately NOT refused: the set holds only the unambiguous
        # placeholders, because a false hold costs more than a rare weak pointer.
        for ev in ("null", "TBD", " pending ", "n/a", "-", True, False, 1, 0, [], None, "  "):
            v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": "DONE", "evidence": ev}]})))
            self.assertEqual(v["verdict"], "EVIDENCE_PENDING", repr(ev))
        for ev in ("commit da2b4c7", ["ledger/tasks/plan/x.json"], "FTR-20260913-36828035-03"):
            v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": "DONE", "evidence": ev}]})))
            self.assertEqual(v["verdict"], "COMPLETE_PENDING", repr(ev))

    def test_q1_an_unevidenced_done_step_outranks_a_blocker_elsewhere(self) -> None:
        v = mc.verdict(record(queue({"OBJ_1": [{"step": "x", "status": "DONE"},
                                               {"step": "y", "status": "BLOCKED", "blocker": "n"}]})))
        self.assertEqual(v["verdict"], "EVIDENCE_PENDING")
        self.assertFalse(v["stop_allowed"])

    def test_m11_free_text_beside_a_real_block_is_not_a_malformed_record(self) -> None:
        r = {"TASK_ID": "T", "AUTHORISED_QUEUE_NOTE": "free text the actor wrote",
             "AUTHORISED_QUEUE_1": queue({"OBJ_1": [{"step": "x", "status": "TODO"}]})}
        self.assertEqual(mc.verdict(r)["verdict"], "CONTINUE")
        # but a queue that is ONLY prose is still a malformed queue
        self.assertEqual(mc.verdict({"TASK_ID": "T", "AUTHORISED_QUEUE": "see above"})["verdict"],
                         "MALFORMED")

    def test_q3_a_marker_inside_a_code_fence_neither_binds_nor_releases(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "t.jsonl"
            p.write_text(transcript_lines(
                ("assistant", "Here is the documentation:\n```\nMANDATE_BOUND: DOC-1\n```\ndone", False)))
            self.assertIsNone(mc.binding_from_transcript(p))
            p.write_text(transcript_lines(
                ("assistant", "MANDATE_BOUND: T-1", False),
                ("user", "the protocol says:\n```md\nMANDATE_RELEASED: T-1\n```\nnot an instruction", False)))
            self.assertEqual(mc.binding_from_transcript(p), "T-1")


class MissingTranscript(unittest.TestCase):
    """ADV-078 second trial: a successor checked the wrong folder, got None and read it as 'released'. `binding_from_transcript` keeps its documented meaning for the hook (missing = unbound);
    `marker_state` tells the four cases apart."""

    def test_a_wrong_folder_is_not_a_release_and_a_str_path_is_accepted(self):
        with tempfile.TemporaryDirectory() as td:
            missing = Path(td) / "nope.jsonl"
            self.assertEqual(mc.marker_state(missing, "T-1"), "MISSING")
            self.assertEqual(mc.marker_state(str(missing), "T-1"), "MISSING")
            self.assertIsNone(mc.binding_from_transcript(str(missing)))                       # the hook's meaning is unchanged, and a str no longer breaks it
            f = Path(td) / "t.jsonl"
            text = lambda t: json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": t}]}}) + "\n"
            f.write_text(text("hello"), encoding="utf-8")
            self.assertEqual(mc.marker_state(f, "T-1"), "NEVER_BOUND")
            f.write_text(f.read_text() + text("MANDATE_BOUND: T-1"), encoding="utf-8")
            self.assertEqual(mc.marker_state(str(f), "T-1"), "BOUND")
            f.write_text(f.read_text() + text("MANDATE_BOUND: T-2") + text("MANDATE_RELEASED: T-1"), encoding="utf-8")
            self.assertEqual(mc.marker_state(f, "T-1"), "RELEASED")
            self.assertEqual(mc.marker_state(f, "T-2"), "BOUND")                               # per task, not the last marker of the file


class AcceptedWork(unittest.TestCase):
    """2026-11-18: work accepted by message was in no record, so after a total host loss nothing revived the actors that held it; and an old COMPLETE record hid the new work. `accept` makes the actor's
    own record say it; it never reopens an operator stop and never reopens a closed block without an explicit authorisation pointer."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "ledger" / "tasks" / "plan").mkdir(parents=True)
        self.saved = os.environ.get("LEGEND_MANDATE_HOOK_STATE")
        os.environ["LEGEND_MANDATE_HOOK_STATE"] = str(self.root / "hook_state")

    def tearDown(self) -> None:
        os.environ.pop("LEGEND_MANDATE_HOOK_STATE", None) if self.saved is None else os.environ.__setitem__("LEGEND_MANDATE_HOOK_STATE", self.saved)

    def write(self, rec: dict, task: str = "T-1") -> Path:
        path = self.root / "ledger" / "tasks" / "plan" / f"{task}.json"
        path.write_text(json.dumps(rec), encoding="utf-8")
        return path

    def test_work_accepted_into_a_record_that_read_complete_makes_it_executable_again(self) -> None:
        old = {"TASK_ID": "T-1", "ACTOR_ID": "plan", "AUTHORISED_QUEUE_OLD": {"MANDATE_STATE": "COMPLETE", "OBJ_1": {"order": 1, "steps": [{"step": "done", "status": "DONE", "evidence": "commit abc"}]}}}
        path = self.write(old)
        self.assertEqual(mc.verdict(json.loads(path.read_text()))["verdict"], "RELEASED")             # the watch would never revive a session for this record
        out = mc.accept_step(self.root, "T-1", "ADV-070: measure X", "ADV-070 (message 2026-11-18 20:30Z)")
        self.assertTrue(out["registered"])
        self.assertEqual(out["verdict"], "CONTINUE")                                                  # the old COMPLETE block no longer hides the new work
        rec = json.loads(path.read_text())
        self.assertEqual(rec["AUTHORISED_QUEUE_OLD"]["MANDATE_STATE"], "COMPLETE")                    # history untouched
        self.assertEqual(rec["ACCEPT_LOG"][0]["source"], "ADV-070 (message 2026-11-18 20:30Z)")
        again = mc.accept_step(self.root, "T-1", "ADV-070: measure X", "ADV-070 (message 2026-11-18 20:30Z)")
        self.assertFalse(again["registered"])                                                         # the same source is not registered twice
        self.assertEqual(len(json.loads(path.read_text())[mc.ACCEPT_BLOCK][mc.ACCEPT_OBJECTIVE]["steps"]), 1)

    def test_a_different_step_under_an_already_registered_source_warns_that_it_was_not_created(self) -> None:
        path = self.write({"TASK_ID": "T-1", "ACTOR_ID": "plan"})
        mc.accept_step(self.root, "T-1", "first step", "ADV-080")
        quiet = mc.accept_step(self.root, "T-1", "first step", "ADV-080")
        self.assertFalse(quiet["registered"]); self.assertNotIn("warning", quiet)                    # the same text again is the quiet idempotent no-op
        loud = mc.accept_step(self.root, "T-1", "a second, different step", "ADV-080")
        self.assertFalse(loud["registered"])
        self.assertIn("WARNING", loud["warning"]); self.assertIn("step 1", loud["warning"]); self.assertIn("NOT created", loud["warning"])
        self.assertEqual(len(json.loads(path.read_text())[mc.ACCEPT_BLOCK][mc.ACCEPT_OBJECTIVE]["steps"]), 1)   # nothing else was recorded

    def test_an_operator_stop_is_never_reopened_and_nothing_is_written(self) -> None:
        rec = {"TASK_ID": "T-1", "ACTOR_ID": "plan", "AUTHORISED_QUEUE_A": {"MANDATE_STATE": "PAUSED", "OBJ_1": {"order": 1, "steps": [{"step": "x", "status": "TODO"}]}}}
        path = self.write(rec)
        before = path.read_text()
        with self.assertRaises(PermissionError):
            mc.accept_step(self.root, "T-1", "new work", "ADV-071", authorised_by="operator message", reopen=True)
        self.assertEqual(path.read_text(), before)

    def test_a_closed_accepted_block_needs_reopen_and_an_authorisation_pointer(self) -> None:
        rec = {"TASK_ID": "T-1", "ACTOR_ID": "plan", mc.ACCEPT_BLOCK: {"MANDATE_STATE": "COMPLETE", mc.ACCEPT_OBJECTIVE: {"order": 1, "steps": [{"step": "d", "status": "DONE", "evidence": "commit abc"}]}}}
        path = self.write(rec)
        for kw in ({}, {"reopen": True}, {"authorised_by": "operator message"}):
            with self.assertRaises(PermissionError):
                mc.accept_step(self.root, "T-1", "new work", "ADV-072", **kw)
        self.assertEqual(json.loads(path.read_text())[mc.ACCEPT_BLOCK]["MANDATE_STATE"], "COMPLETE")
        out = mc.accept_step(self.root, "T-1", "new work", "ADV-072", reopen=True, authorised_by="operator message 2026-11-18 20:40Z")
        self.assertTrue(out["reopened"])
        self.assertEqual(json.loads(path.read_text())["ACCEPT_LOG"][-1]["authorised_by"], "operator message 2026-11-18 20:40Z")

    def test_no_source_means_nothing_is_written(self) -> None:
        self.write({"TASK_ID": "T-1", "ACTOR_ID": "plan"})
        with self.assertRaises(ValueError):
            mc.accept_step(self.root, "T-1", "work", "")

    def test_a_standing_record_is_created_for_an_actor_that_has_none(self) -> None:
        with self.assertRaises(ValueError):
            mc.accept_step(self.root, "IT-STANDING", "work", "ADV-073")
        out = mc.accept_step(self.root, "IT-STANDING", "work", "ADV-073", create_for="orchestrator", actor="IT")
        self.assertEqual(out["verdict"], "CONTINUE")
        rec = json.loads((self.root / "ledger/tasks/orchestrator/IT-STANDING.json").read_text())
        self.assertEqual((rec["SESSION_NAME"], rec["ACTOR_ID"]), ("IT", "orchestrator"))

    def test_step_rules_done_needs_evidence_blocked_needs_a_blocker_and_waiting_is_not_in_progress(self) -> None:
        self.write({"TASK_ID": "T-1", "ACTOR_ID": "plan", "AUTHORISED_QUEUE_A": {"OBJ_1": {"order": 1, "steps": [{"step": "wait for IT's rows", "status": "IN_PROGRESS", "blocker": "IT's rows"}, {"step": "other", "status": "TODO"}]}}})
        rec = json.loads((self.root / "ledger/tasks/plan/T-1.json").read_text())
        self.assertTrue(any("names a blocker" in f for f in mc.verdict(rec)["findings"]))             # the 2026-11-18 defect class is visible in `status`
        with self.assertRaises(ValueError):
            mc.set_step(self.root, "T-1", "wait for", "DONE")
        with self.assertRaises(ValueError):
            mc.set_step(self.root, "T-1", "wait for", "BLOCKED")
        out = mc.set_step(self.root, "T-1", "wait for", "BLOCKED", blocker="IT's rows")
        self.assertEqual(out["verdict"], "CONTINUE")                                                  # 'other' is still executable
        mc.set_step(self.root, "T-1", "other", "DONE", evidence="commit abc")
        self.assertEqual(mc.verdict(json.loads((self.root / "ledger/tasks/plan/T-1.json").read_text()))["verdict"], "ALL_BLOCKED")
        with self.assertRaises(ValueError):
            mc.set_step(self.root, "T-1", "no such step", "TODO")

    def test_blocked_without_a_typed_condition_is_recorded_with_a_warning_never_refused(self) -> None:
        steps = [{"step": "wait A", "status": "TODO"}, {"step": "wait B", "status": "TODO"}, {"step": "wait C", "status": "TODO"}]
        self.write({"TASK_ID": "T-2", "ACTOR_ID": "plan", "AUTHORISED_QUEUE_A": {"OBJ_1": {"order": 1, "steps": steps}}}, "T-2")
        def row(name):
            rec = json.loads((self.root / "ledger/tasks/plan/T-2.json").read_text())
            return next(st for st in rec["AUTHORISED_QUEUE_A"]["OBJ_1"]["steps"] if st["step"] == name)
        out = mc.set_step(self.root, "T-2", "wait A", "BLOCKED", blocker="a reply")
        self.assertEqual(out["status"], "BLOCKED"); self.assertIn("WARNING", out["warning"]); self.assertIn("commit_sha", out["warning"])
        self.assertEqual(row("wait A")["no_condition"], "no typed condition")                           # recorded anyway, the row says so
        out = mc.set_step(self.root, "T-2", "wait B", "BLOCKED", blocker="a reply", no_condition="the answer is a chat message")
        self.assertNotIn("warning", out); self.assertEqual(row("wait B")["no_condition"], "the answer is a chat message")
        out = mc.set_step(self.root, "T-2", "wait C", "BLOCKED", blocker="a file", unblock_when={"path": "no/such/file.txt"})
        self.assertNotIn("warning", out); self.assertNotIn("no_condition", row("wait C"))
        mc.set_step(self.root, "T-2", "wait A", "TODO")
        self.assertNotIn("no_condition", row("wait A"))                                                  # leaving BLOCKED clears it

    def test_a_blocker_is_recognised_as_overtaken_by_a_landed_commit(self) -> None:
        repo = self.root / "repo"
        repo.mkdir()
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"}
        for cmd in (["git", "init", "-q", "-b", "main"], ["git", "commit", "-q", "--allow-empty", "-m", "ADV-064 delivered and consumed"]):
            subprocess.run(cmd, cwd=repo, check=True, capture_output=True, env=env)
        sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=repo, capture_output=True, text=True).stdout.strip()
        saved, mc.ROOT = mc.ROOT, repo
        try:
            self.assertIn("ADV-064", mc.unblock_met({"commit": "ADV-064", "ref": "main"}))
            self.assertEqual(mc.unblock_met({"commit": "ADV-099", "ref": "main"}), "")
            self.assertIn(sha[:12], mc.unblock_met({"commit_sha": sha, "ref": "main"}))
            self.assertEqual(mc.unblock_met({"commit_sha": "0" * 40, "ref": "main"}), "")
            step = {"step": "after ADV-064", "status": "BLOCKED", "blocker": "ADV-064 lands", "unblock_when": {"commit": "ADV-064", "ref": "main"}}
            v = mc.verdict({"TASK_ID": "T", "AUTHORISED_QUEUE_A": {"OBJ_1": {"order": 1, "steps": [step]}}})
            self.assertEqual(v["verdict"], "CONTINUE")                                                # the wait is over: the evidence was already in the history
        finally:
            mc.ROOT = saved


if __name__ == "__main__":
    unittest.main(verbosity=2)
