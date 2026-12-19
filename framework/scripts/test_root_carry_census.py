#!/usr/bin/env python3
"""Tests for root_carry_census.py — each one drives the tool over a real temporary checkout.

The tool exists because two carries failed silently on 2026-12-18; a test suite that only
imported it would repeat the defect it was written to catch, so every case here builds a git
repository, changes it, and reads what the census actually prints.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import root_carry_census as rcc  # noqa: E402


def _run(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def _repo(tmp: Path) -> Path:
    repo = tmp / "root"
    repo.mkdir()
    _run(repo, "init", "-q", "-b", "main")
    _run(repo, "config", "user.email", "carry@example.invalid")
    _run(repo, "config", "user.name", "t")
    (repo / "seed.txt").write_text("seed\n")
    _run(repo, "add", "-A")
    _run(repo, "commit", "-qm", "seed")
    return repo


class RootCarryCensus(unittest.TestCase):
    def test_a_clean_checkout_says_nothing_examined_rather_than_printing_an_empty_list(self):
        with tempfile.TemporaryDirectory() as td:
            repo = _repo(Path(td))
            n, lines = rcc.census(repo, ref="HEAD")
            self.assertEqual(n, 0)
            text = "\n".join(lines)
            self.assertIn("NOTHING EXAMINED", text)
            self.assertIn("destroy nothing", text)

    def test_an_untracked_file_is_named_and_marked_as_on_no_branch(self):
        with tempfile.TemporaryDirectory() as td:
            repo = _repo(Path(td))
            (repo / "new_result.md").write_text("a\nb\nc\n")
            n, lines = rcc.census(repo, ref="HEAD")
            self.assertEqual(n, 1)
            text = "\n".join(lines)
            self.assertIn("UNTRACKED", text)
            self.assertIn("new_result.md", text)
            self.assertIn("on no branch at all", text)

    def test_a_modified_tsv_names_the_rows_whose_content_differs(self):
        with tempfile.TemporaryDirectory() as td:
            repo = _repo(Path(td))
            p = repo / "portfolio.tsv"
            p.write_text("id\tnote\nRP-1\tone\nRP-2\ttwo\n")
            _run(repo, "add", "-A")
            _run(repo, "commit", "-qm", "portfolio")
            p.write_text("id\tnote\nRP-1\tone\nRP-2\tCHANGED\nRP-3\tthree\n")
            n, lines = rcc.census(repo, ref="HEAD")
            text = "\n".join(lines)
            self.assertEqual(n, 1)
            self.assertIn("differing content: RP-2", text)
            self.assertIn("only in the root, lost by a revert: RP-3", text)
            self.assertNotIn("RP-1", text.split("differing content:")[1].split("\n")[0])

    def test_an_edit_that_replaces_a_line_is_not_reported_as_zero_lines(self):
        """A net figure reads "+0 line(s)" for one line replaced by another, which is exactly the change a revert destroys."""
        with tempfile.TemporaryDirectory() as td:
            repo = _repo(Path(td))
            p = repo / "notes.md"
            p.write_text("one\ntwo\n")
            _run(repo, "add", "-A")
            _run(repo, "commit", "-qm", "notes")
            p.write_text("one\nTWO\n")
            _, lines = rcc.census(repo, ref="HEAD")
            self.assertIn("1 line(s) here and not on HEAD, 1 line(s) on HEAD and not here", "\n".join(lines))

    def test_a_jsonl_ledger_distinguishes_two_states_of_one_id(self):
        with tempfile.TemporaryDirectory() as td:
            repo = _repo(Path(td))
            p = repo / "assignments.jsonl"
            p.write_text(json.dumps({"id": "ADV-1", "state": "DRAFTED"}) + "\n")
            _run(repo, "add", "-A")
            _run(repo, "commit", "-qm", "ledger")
            with p.open("a") as f:
                f.write(json.dumps({"id": "ADV-1", "state": "SENT"}) + "\n")
            n, lines = rcc.census(repo, ref="HEAD")
            text = "\n".join(lines)
            self.assertEqual(n, 1)
            self.assertIn("ADV-1::SENT", text)
            self.assertNotIn("ADV-1::DRAFTED", text.split("only in the root")[1])

    def test_a_file_whose_rows_all_match_says_a_revert_would_lose_nothing(self):
        with tempfile.TemporaryDirectory() as td:
            repo = _repo(Path(td))
            p = repo / "portfolio.tsv"
            p.write_text("id\tnote\nRP-1\tone\n")
            _run(repo, "add", "-A")
            _run(repo, "commit", "-qm", "portfolio")
            p.write_text("id\tnote\nRP-1\tone\n\n")  # whitespace only
            n, lines = rcc.census(repo, ref="HEAD")
            self.assertEqual(n, 1)
            self.assertIn("no row differs", "\n".join(lines))

    def test_the_path_filter_restricts_the_population_and_says_so(self):
        with tempfile.TemporaryDirectory() as td:
            repo = _repo(Path(td))
            (repo / "sub").mkdir()
            (repo / "sub" / "kept.md").write_text("x\n")
            (repo / "elsewhere.md").write_text("y\n")
            n, lines = rcc.census(repo, ref="HEAD", path_filter="sub/")
            text = "\n".join(lines)
            self.assertEqual(n, 1)
            self.assertIn("under sub/", text)
            self.assertIn("kept.md", text)
            self.assertNotIn("elsewhere.md", text)

    def test_it_refuses_a_directory_that_is_not_a_checkout(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(rcc.main(["--root", td]), 2)


if __name__ == "__main__":
    # verbosity=2 so that a skip of this suite reaches the release verdict with its reason
    # attached (scripts/test_release_runner_verdict.py). A silent skip is the shape this whole
    # tool was written against.
    unittest.main(verbosity=2)
