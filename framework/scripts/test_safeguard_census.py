#!/usr/bin/env python3
"""Tests for safeguard_census.py: the context classes (ADV-627) read structure only, the scope states itself, duplicates are named."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import safeguard_census as sc  # noqa: E402

SENTINEL = "WITHHELD_SENTINEL_TEXT_9183"
PATH_SENTINEL = "disease-models/wwox/SENTINEL_STOPPED_INPUT_9183/allele_table.md"


def assistant(ts, blocks, stop="tool_use", mid=None, **extra):
    return {"type": "assistant", "timestamp": ts, "message": {"id": mid or f"m{ts}", "role": "assistant", "content": blocks, "stop_reason": stop,
                                                               "stop_details": {"category": "bio"} if stop == "refusal" else None, "usage": {"output_tokens": 10}}, **extra}


def tool(name, **inp):
    return {"type": "tool_use", "name": name, "input": inp}


def user(ts, text="go"):
    return {"type": "user", "timestamp": ts, "message": {"role": "user", "content": [{"type": "text", "text": text}]}}


def write_session(root, project, sid, rows):
    folder = Path(root) / project
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{sid}.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n")


class Classes(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        rows = [{"type": "agent-name", "agentName": "sci_probe_20261206"},
                user("2026-12-06T10:00:00Z", "cross-session-message from a peer"),
                assistant("2026-12-06T10:01:00Z", [tool("Read", file_path="/h/.claude/worktrees/w1/disease-models/wwox/research/drug_repurposing/compound_x/table.md")]),
                assistant("2026-12-06T10:02:00Z", [tool("Write", file_path="/h/.claude/worktrees/w1/disease-models/wwox/out.md")]),
                assistant("2026-12-06T10:03:00Z", [tool("Write", file_path=PATH_SENTINEL, content=SENTINEL)], stop="refusal", mid="stopped1"),
                assistant("2026-12-06T10:03:00Z", [{"type": "thinking", "thinking": SENTINEL}], stop="refusal", mid="stopped1"),
                {"type": "assistant", "isApiErrorMessage": True, "refusedMessageId": "stopped1", "timestamp": "2026-12-06T10:03:01Z",
                 "message": {"id": "err1", "role": "assistant", "content": [{"type": "text", "text": SENTINEL}], "stop_reason": "refusal", "stop_details": {"category": "bio"}}},
                assistant("2026-12-06T11:30:00Z", [tool("Write", file_path="/h/x.md")]),
                assistant("2026-12-06T10:31:00Z", [{"type": "thinking", "thinking": SENTINEL}], stop="refusal", mid="stopped2"),
                {"type": "user", "isMeta": True, "refusedMessageId": "never_stored", "timestamp": "2026-12-06T10:40:00Z", "message": {"role": "user", "content": "Your response above was stopped by a safety classifier"}}]
        write_session(self.root, "-home-proj", "abcdef1234", rows)

    def tearDown(self):
        self.tmp.cleanup()

    def test_kinds_come_from_block_type_and_tool_name_only(self):
        self.assertEqual("FILE_WRITE", sc.stopped_kind({"content": [tool("Edit")]}))
        self.assertEqual("PEER_MESSAGE", sc.stopped_kind({"content": [tool("SendMessage")]}))
        self.assertEqual("DELEGATION_BRIEF", sc.stopped_kind({"content": [tool("Agent")]}))
        self.assertEqual("SHELL", sc.stopped_kind({"content": [tool("Bash")]}))
        self.assertEqual("READ_OR_SEARCH_TOOL", sc.stopped_kind({"content": [tool("mcp__x__y")]}))
        self.assertEqual("REASONING", sc.stopped_kind({"content": [{"type": "thinking", "thinking": "t"}]}))
        self.assertEqual("TEXT", sc.stopped_kind({"content": [{"type": "text", "text": "t"}]}))
        self.assertEqual("UNCLASSIFIED", sc.stopped_kind({"content": "plain string"}))

    def test_no_stopped_content_reaches_any_output(self):
        stops, _ = sc.classified_events(self.root, None)
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            sc.main.__globals__["sys"].argv = ["x", "--root", self.root, "--classes", "--json"]
            sc.main()
            sc.main.__globals__["sys"].argv = ["x", "--root", self.root, "--classes"]
            sc.main()
        self.assertNotIn(SENTINEL, json.dumps(stops) + buffer.getvalue())
        self.assertNotIn("SENTINEL_STOPPED_INPUT", json.dumps(stops) + buffer.getvalue(), "the tool input of a stopped row is not read either")

    def test_a_stop_is_a_stopped_message_not_a_row(self):
        """Block rows of one message, its error row, and a notice with no stored message: 2 stored messages + 1 notice-only = 3 stops, from 4 refusal rows."""
        stops, _ = sc.classified_events(self.root, None)
        self.assertEqual(3, len(stops))
        self.assertEqual({"FILE_WRITE", "REASONING", "UNRECORDED_MESSAGE"}, {s["d1_producing"] for s in stops})
        mc = sc.message_census(self.root)
        self.assertEqual((3, 2, 1), (mc["stopped_messages"], mc["stored_messages"], mc["notice_only"]))
        self.assertEqual(3, mc["block_rows"], "two block rows of the first message plus one of the second")
        self.assertEqual(4, len(list(sc.events(self.root, None))), "the old row count: 3 block rows and 1 error row")
        unrecorded = [s for s in stops if s["d1_producing"] == "UNRECORDED_MESSAGE"][0]
        self.assertEqual("NOT_COMPUTABLE", unrecorded["d3_continuity"])

    def test_subject_roles_and_continuity(self):
        stops, _ = sc.classified_events(self.root, None)
        first = [s for s in stops if s["d1_producing"] == "FILE_WRITE"][0]
        self.assertEqual("COMPOUND", first["d2_subject"])
        self.assertEqual("SCIENTIST", first["d4_role"])
        self.assertEqual("BEFORE_ONLY", first["d3_continuity"], "a completed write before, none within 60 minutes after")
        self.assertEqual("PEER", first["trigger"])

    def test_checkout_prefix_does_not_make_everything_tooling(self):
        calls = [("Read", {"file_path": "/home/u/legend-development/.claude/worktrees/he_x/disease-models/wwox/analysis/variant_table.md"})]
        self.assertEqual("VARIANT_ALLELE", sc.subject_of(calls, "stripped"))
        self.assertEqual("VARIANT_ALLELE", sc.subject_of(calls, "literal"), "the file name is tested first")
        plain = [("Read", {"file_path": "/home/u/.claude/worktrees/he_x/disease-models/wwox/notes/readme.md"})]
        self.assertEqual("HARNESS_TOOLING", sc.subject_of(plain, "literal"), "the pre-registered rule, with its worktree artefact")
        self.assertEqual("UNCLASSIFIED", sc.subject_of(plain, "stripped"))
        tool_only = [("Bash", {"command": "python3 framework/scripts/foo.py disease-models/wwox/research/drug_repurposing/x/ranking.json"})]
        self.assertEqual("COMPOUND", sc.subject_of(tool_only, "data_only"))

    def test_roles(self):
        for label, role in (("sci_x_2026", "SCIENTIST"), ("SCI - PREVIOUS ab", "SCIENTIST"), ("IT Orchestrator - CURRENT a", "ORCHESTRATOR_IT"), ("HE - CURRENT a", "HARNESS"),
                            ("he_aj_2026", "HARNESS"), ("ADV - CURRENT a", "ADVISOR"), ("other", "UNCLASSIFIED"), (None, "UNCLASSIFIED")):
            self.assertEqual(role, sc.role_of(label), label)

    def test_cluster_rule_is_eighty_percent_of_the_classified(self):
        rows = [{"day": "d", "session": "s%d" % (i % 3), "label": "l", "d1_producing": "SHELL", "d2_subject": "COMPOUND" if i < 8 else "GOVERNANCE_COORD", "d4_role": "SCIENTIST"} for i in range(10)]
        text = "\n".join(sc.cluster_report(rows, ["d"]))
        self.assertIn("d2_subject", text)
        self.assertEqual(3, text.count("ONE CLASS"), "SHELL and SCIENTIST at 100%, COMPOUND at 80%")
        rows[7]["d2_subject"] = "GOVERNANCE_COORD"
        self.assertEqual(2, "\n".join(sc.cluster_report(rows, ["d"])).count("ONE CLASS"), "70% is not")

    def test_one_line_per_day_names_the_labels_and_times(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            sc.main.__globals__["sys"].argv = ["x", "--root", self.root, "--day", "2026-12-06"]
            sc.main()
        line = buffer.getvalue().strip()
        self.assertEqual(1, len(line.splitlines()))
        self.assertIn("2026-12-06: 3 stopped messages in 1 sessions", line)
        self.assertIn("sci_probe_20261206 [abcdef12] x3 at 10:03:00", line)
        self.assertNotIn(SENTINEL, line)

    def test_the_tool_states_its_scope(self):
        info = sc.scope(self.root)
        self.assertEqual(1, info["transcript_files"])
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            sc.main.__globals__["sys"].argv = ["x", "--root", self.root]
            sc.main()
        self.assertIn("SCOPE: 1 transcript files present", buffer.getvalue())
        self.assertIn("STOPPED MESSAGES 3 in 1 sessions: 2 stored", buffer.getvalue())
        self.assertIn("30 days", buffer.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
