#!/usr/bin/env python3
"""Tests for queue_status_agreement.py (ADV-822). Fixtures reproduce the shapes of FT-067, FT-072 and FT-059."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import queue_status_agreement as q  # noqa: E402

COMPLETE = {"26675548": ["FTR-1"], "20530675": ["FTR-2"], "34268881": ["FTR-3"]}

QUEUE = """# queue

## FT-067 — Abu-Odeh 2016: ⬜ NOT READ, preflight complete

**Paper:** PMID 26675548 / DOI 10.18632/x

**Status update 2026-08-14 — READ AND CLOSED:** receipts.

---

## FT-072 — The supplement that contains the refutation

**Papers:** PMID 20530675 / DOI 10.1038/x — Kurek

**Next action:** retrieve the supplement. **Current status:** ⬜ open.

---

## FT-059 — Steinberg 2021: 🟡 read NOT started

🔴 **THIS HEADING IS SUPERSEDED — see the correction below.**

**Paper:** PMID 34268881

---

## FT-075 — `PMID 18931939` (Nathan 2009) · multi-hop debt from `PMID 20530675`

**Status:** OPEN, declared. Not read.

---

## FT-080 — a paper nobody read

**Paper:** PMID 11111111

**Current status:** ⬜ open.

---

## FT-081 — a paper with work still to do

**Paper:** PMID 26675548

**Next action:** open from a cold session.

---
"""


class StatusAgreement(unittest.TestCase):
    def rows(self):
        return {row["entry"]: row for row in q.examine(QUEUE, COMPLETE)}

    def test_a_heading_that_says_not_read_over_a_complete_read_is_listed(self) -> None:
        self.assertIn("FT-067", self.rows())

    def test_a_status_line_that_says_open_after_a_complete_read_is_listed(self) -> None:
        self.assertEqual("20530675", self.rows()["FT-072"]["pmid"])

    def test_an_entry_with_a_superseded_pointer_is_skipped(self) -> None:
        self.assertNotIn("FT-059", self.rows())

    def test_the_subject_is_the_first_pmid_of_the_heading_not_its_parent(self) -> None:
        self.assertNotIn("FT-075", self.rows())

    def test_open_with_no_complete_read_is_not_listed(self) -> None:
        self.assertNotIn("FT-080", self.rows())

    def test_a_next_action_is_not_a_status(self) -> None:
        self.assertNotIn("FT-081", self.rows())


if __name__ == "__main__":
    unittest.main(verbosity=2)
