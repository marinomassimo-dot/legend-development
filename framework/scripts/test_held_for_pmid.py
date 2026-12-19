#!/usr/bin/env python3
"""Tests for held_for_pmid.py (ADV-671): what is held for a PMID, by class, and its legends, without opening an image."""
from __future__ import annotations

import io
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import held_for_pmid as h  # noqa: E402

XML = """<article><front><article-meta>
<article-id pub-id-type="pmid">{pmid}</article-id><article-id pub-id-type="pmc">777001</article-id>
<article-id pub-id-type="doi">10.1234/abc-1</article-id>
<title-group><article-title>A variant paper</article-title></title-group></article-meta></front>
<body><fig id="f1"><label>Figure 1</label><caption><p>First legend {tail}</p></caption><graphic xlink:href="g005" xmlns:xlink="http://www.w3.org/1999/xlink"/></fig>
<fig id="f2"><label>Figure 2</label><caption><p>Second legend</p></caption><graphic xlink:href="g004" xmlns:xlink="http://www.w3.org/1999/xlink"/></fig></body></article>"""


class Held(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(tempfile.mkdtemp(prefix="held-pmid-"))
        self.addCleanup(lambda: shutil.rmtree(self.root, ignore_errors=True))
        for d in ("fulltext", "figures/PMID111_r2", "supplement/PMID111_r2"):
            (self.root / d).mkdir(parents=True)

    def put(self, rel: str, text: str = "x") -> None:
        (self.root / rel).write_text(text, encoding="utf-8")

    def cli(self, *args: str) -> str:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.assertEqual(h.main([*args, "--files", str(self.root)]), 0)
        return buffer.getvalue()

    def test_a_pmid_only_matches_as_a_whole_number(self) -> None:
        self.put("fulltext/PMID1112_x.xml", XML.format(pmid="1112", tail=""))
        self.put("fulltext/PMC1111_note.txt")
        out = self.cli("--pmid", "111")
        self.assertIn("NOTHING EXAMINED", out)                       # 1112 and PMC1111 are other papers: not the wrong figure

    def test_classes_identity_and_legends_come_from_the_xml_not_the_filename(self) -> None:
        self.put("fulltext/PMID111_a_PMC.xml", XML.format(pmid="111", tail="long " * 120))
        self.put("figures/PMID111_r2/g004.jpg"); self.put("supplement/PMID111_r2/x_MOESM1_ESM.pdf")
        self.put("fulltext/DOI_10.1234_abc-1_peer_review.pdf")
        out = self.cli("--pmid", "111")
        for needle in ("FULLTEXT_XML 1", "FIGURE_IMAGE 1", "SUPPLEMENT 1", "PEER_REVIEW 1", "via DOI", "A variant paper", "Figure 1  [g005]", "Figure 2  [g004]"):
            self.assertIn(needle, out)
        self.assertNotIn("long " * 100, out)                          # captions are cut at 400 characters unless --full
        self.assertIn("long " * 100, self.cli("--pmid", "111", "--full"))

    def test_an_xml_that_declares_another_pmid_is_flagged_and_gives_no_legends(self) -> None:
        self.put("fulltext/PMID111_wrong.xml", XML.format(pmid="999", tail=""))
        out = self.cli("--pmid", "111")
        self.assertIn("MISMATCH", out)
        self.assertNotIn("LEGENDS (", out)                            # the legends of another paper are never printed under this PMID
        self.assertNotIn("via DOI", out)                              # and it lends no identifiers

    def test_a_pdf_without_xml_gives_caption_lines_by_pattern_and_says_it_is_incomplete(self) -> None:
        try:
            import fitz
        except ImportError:
            self.skipTest("PyMuPDF absent: tool_preflight.py reports it")
        if not shutil.which("pdftotext"):
            self.skipTest("pdftotext absent: tool_preflight.py reports it")
        doc = fitz.open(); page = doc.new_page()
        page.insert_text((72, 100), "Figure 3. Western blot of the variant lysates in two cell lines.")
        page.insert_text((72, 130), "Some other sentence about the methods.")
        doc.save(str(self.root / "fulltext/PMID111_main.pdf")); doc.close()
        out = self.cli("--pmid", "111")
        self.assertIn("Figure 3", out)
        self.assertIn("Western blot of the variant lysates", out)
        self.assertIn("incomplete by nature", out)

    def test_a_reviewer_report_tag_with_no_text_is_a_stub_and_one_with_text_is_not(self) -> None:
        stub = XML.format(pmid="111", tail="").replace("</article>", '<sub-article id="r1" article-type="reviewer-report"><title-group><article-title>Reviewer Report</article-title></title-group></sub-article></article>')
        full = XML.format(pmid="112", tail="").replace("</article>", '<sub-article id="r1" article-type="reviewer-report"><body><p>' + "A real review sentence. " * 30 + "</p></body></sub-article></article>")
        self.put("fulltext/PMID111_a.xml", stub); self.put("fulltext/PMID112_a.xml", full)
        out = self.cli("--pmid", "111")
        self.assertIn("holds 15 character(s): STUB", out)
        self.assertIn("NO review text is held", out)
        self.assertIn("review text present", self.cli("--pmid", "112"))

    def test_a_pmid_that_is_not_digits_is_refused(self) -> None:
        self.assertEqual(h.main(["--pmid", "12ab", "--files", str(self.root)]), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
