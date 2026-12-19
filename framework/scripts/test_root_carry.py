#!/usr/bin/env python3
"""Tests for root_carry.py (ADV-667): the carry is done over the population that actually changed, and the primary is reverted only for what the worktree holds."""
from __future__ import annotations

import io
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import root_carry as rc  # noqa: E402


def sh(cwd: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    return done.stdout


class Carry(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="root-carry-"))
        self.addCleanup(lambda: shutil.rmtree(self.tmp, ignore_errors=True))
        self.root, self.wt = self.tmp / "root", self.tmp / "wt"
        self.root.mkdir()
        sh(self.root, "init", "-q", "-b", "main")
        sh(self.root, "config", "user.email", "t" + chr(64) + "example.invalid"); sh(self.root, "config", "user.name", "t")
        (self.root / "ledger.jsonl").write_text('{"id": "A", "state": "DRAFTED"}\n', encoding="utf-8")
        (self.root / "notes.md").write_text("one\ntwo\n", encoding="utf-8")
        sh(self.root, "add", "-A"); sh(self.root, "commit", "-q", "-m", "base")
        sh(self.root, "worktree", "add", "-q", "-b", "wt", str(self.wt))

    def status(self) -> list[str]:
        return sorted(l for l in sh(self.root, "status", "--porcelain", "--untracked-files=all").splitlines())

    def run_cli(self, *args: str) -> tuple[int, str]:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = rc.main([*args, "--to", str(self.wt), "--root", str(self.root)])
        return code, buffer.getvalue()

    def test_a_clean_primary_says_nothing_was_examined_rather_than_reading_as_a_pass(self) -> None:
        code, out = self.run_cli("run")
        self.assertEqual(code, 0)
        self.assertIn("NOTHING EXAMINED", out)

    def test_appended_lines_new_files_and_edits_all_arrive_and_the_primary_is_clean_afterwards(self) -> None:
        with (self.root / "ledger.jsonl").open("a", encoding="utf-8") as fh:
            fh.write('{"id": "A", "state": "SENT"}\n{"id": "B", "state": "DRAFTED"}\n')
        (self.root / "brief.md").write_text("key: x\n", encoding="utf-8")
        (self.root / "notes.md").write_text("one\nTWO\n", encoding="utf-8")                      # an edit, not an addition
        code, out = self.run_cli("run")
        self.assertEqual(code, 0, out)
        self.assertIn("3 path(s) examined: 3 carried, 3 reverted in the primary, 0 left", out)
        self.assertEqual(self.status(), [])                                                         # the primary is back on its HEAD
        self.assertEqual((self.wt / "ledger.jsonl").read_text().splitlines()[-2:], ['{"id": "A", "state": "SENT"}', '{"id": "B", "state": "DRAFTED"}'])
        self.assertEqual((self.wt / "brief.md").read_text(), "key: x\n")
        self.assertEqual((self.wt / "notes.md").read_text(), "one\nTWO\n")

    def test_a_line_already_in_the_worktree_is_not_added_twice(self) -> None:
        with (self.root / "ledger.jsonl").open("a", encoding="utf-8") as fh:
            fh.write('{"id": "A", "state": "SENT"}\n{"id": "B", "state": "DRAFTED"}\n')
        with (self.wt / "ledger.jsonl").open("a", encoding="utf-8") as fh:
            fh.write('{"id": "A", "state": "SENT"}\n')                                              # carried by hand earlier
        code, out = self.run_cli("run")
        self.assertEqual(code, 0, out)
        lines = (self.wt / "ledger.jsonl").read_text().splitlines()
        self.assertEqual(lines.count('{"id": "A", "state": "SENT"}'), 1)
        self.assertIn('{"id": "B", "state": "DRAFTED"}', lines)

    def test_a_conflicting_untracked_file_is_left_in_the_primary_and_the_exit_code_says_so(self) -> None:
        (self.root / "brief.md").write_text("key: mine\n", encoding="utf-8")
        (self.wt / "brief.md").write_text("key: another\n", encoding="utf-8")
        code, out = self.run_cli("run")
        self.assertEqual(code, 1)
        self.assertIn("CONFLICT", out)
        self.assertEqual((self.root / "brief.md").read_text(), "key: mine\n")                     # not destroyed
        self.assertEqual((self.wt / "brief.md").read_text(), "key: another\n")                    # not overwritten

    def test_a_carry_that_did_not_arrive_is_not_reverted(self) -> None:
        """The failure this tool exists for: the revert must follow the verification, not the attempt."""
        with (self.root / "ledger.jsonl").open("a", encoding="utf-8") as fh:
            fh.write('{"id": "B", "state": "DRAFTED"}\n')
        saved = rc.carry_one
        rc.carry_one = lambda root, worktree, kind, path: ("CARRIED", "claimed")                  # says carried, writes nothing
        try:
            code, out = self.run_cli("run")
        finally:
            rc.carry_one = saved
        self.assertEqual(code, 1)
        self.assertIn("NOT VERIFIED", out)
        self.assertIn('{"id": "B", "state": "DRAFTED"}', (self.root / "ledger.jsonl").read_text())   # still in the primary

    def test_a_deletion_in_the_primary_is_left_for_a_human(self) -> None:
        (self.root / "notes.md").unlink()
        code, out = self.run_cli("run")
        self.assertEqual(code, 1)
        self.assertIn("deleted in the primary", out)
        self.assertFalse((self.root / "notes.md").exists())

    def test_plan_reads_and_changes_nothing_and_names_each_path_with_its_count(self) -> None:
        with (self.root / "ledger.jsonl").open("a", encoding="utf-8") as fh:
            fh.write('{"id": "B", "state": "DRAFTED"}\n')
        before = self.status()
        code, out = self.run_cli("plan")
        self.assertEqual(code, 0)
        self.assertIn("1 path(s) in the primary differ", out)
        self.assertIn("1 line(s), 1 not yet in the worktree", out)
        self.assertEqual(self.status(), before)
        self.assertNotIn("B", (self.wt / "ledger.jsonl").read_text())

    def tsv(self, rows: list[str]) -> str:
        return "\n".join(["id\ttheme\tstatus"] + rows) + "\n"

    def commit_tsv(self, rows: list[str]) -> None:
        (self.root / "table.tsv").write_text(self.tsv(rows), encoding="utf-8")
        sh(self.root, "add", "-A"); sh(self.root, "commit", "-q", "-m", "table")
        sh(self.wt, "reset", "-q", "--hard", "main")                                               # the worktree branch takes the committed table

    def test_an_id_keyed_table_is_carried_by_id_and_a_row_edited_on_both_sides_is_a_conflict_not_a_second_line(self) -> None:
        self.commit_tsv(["RP-1\ta\topen", "RP-2\tb\topen"])
        # the primary edits RP-2 and adds RP-3; meanwhile the worktree (main moved on) edited RP-2 differently
        (self.root / "table.tsv").write_text(self.tsv(["RP-1\ta\topen", "RP-2\tb\tprimary-edit", "RP-3\tc\topen"]), encoding="utf-8")
        (self.wt / "table.tsv").write_text(self.tsv(["RP-1\ta\topen", "RP-2\tb\tother-edit"]), encoding="utf-8")
        code, out = self.run_cli("run")
        self.assertEqual(code, 1, out)
        self.assertIn("CONFLICT, both sides changed id(s) RP-2", out)
        wt_ids = [l.split("\t")[0] for l in (self.wt / "table.tsv").read_text().splitlines()[1:]]
        self.assertEqual(wt_ids, ["RP-1", "RP-2"])                                                # nothing written: no RP-3 either, no second RP-2
        self.assertIn("primary-edit", (self.root / "table.tsv").read_text())                      # and the primary was not reverted

    def test_an_id_the_primary_sees_as_new_but_main_already_holds_differently_is_a_conflict(self) -> None:
        """The stale-primary case: the root's HEAD lacks the row, so a line-wise carry sees an addition and appends a second copy."""
        self.commit_tsv(["RP-1\ta\topen"])
        (self.root / "table.tsv").write_text(self.tsv(["RP-1\ta\topen", "RP-9\tmine\topen"]), encoding="utf-8")
        (self.wt / "table.tsv").write_text(self.tsv(["RP-1\ta\topen", "RP-9\ttheirs\topen"]), encoding="utf-8")
        code, out = self.run_cli("run")
        self.assertEqual(code, 1, out)
        self.assertEqual((self.wt / "table.tsv").read_text().count("RP-9"), 1)

    def test_an_id_keyed_table_adds_new_ids_and_replaces_an_untouched_base_row_in_place(self) -> None:
        self.commit_tsv(["RP-1\ta\topen", "RP-2\tb\topen"])
        (self.root / "table.tsv").write_text(self.tsv(["RP-1\ta\tclosed", "RP-2\tb\topen", "RP-3\tc\topen"]), encoding="utf-8")
        code, out = self.run_cli("run")
        self.assertEqual(code, 0, out)
        self.assertIn("by id: 1 added, 1 replaced in place", out)
        self.assertEqual((self.wt / "table.tsv").read_text().splitlines(), ["id\ttheme\tstatus", "RP-1\ta\tclosed", "RP-2\tb\topen", "RP-3\tc\topen"])
        self.assertEqual(self.status(), [])

    def test_the_primary_itself_is_not_a_target(self) -> None:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.assertEqual(rc.main(["run", "--to", str(self.root), "--root", str(self.root)]), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
