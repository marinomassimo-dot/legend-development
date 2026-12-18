"""Offline unit tests with synthetic drug terms only."""
import csv
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import perturb_gmt as adapter


BODY = "Example Drug::THP-1::::24H::10uM"
UP = f"{BODY} up\tref\tA\tB\r\n"
DOWN = f"{BODY} down\t\tC\n"
PAIR = UP + DOWN
MAP = "label\tcompound_id\nExample Drug\tCID:123\n"


class TestDrugGMT(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir="/tmp")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.gmt = self.root / "sample.gmt"
        self.out = self.root / "table.tsv"
        self.mapping = self.root / "labels.tsv"
        self.audit = self.root / "table.tsv.audit.json"
        self.gmt.write_bytes(PAIR.encode())
        self.mapping.write_text(MAP, encoding="utf-8")

    def read_rows(self, path=None):
        with (path or self.out).open(encoding="utf-8", newline="") as stream:
            return list(csv.DictReader(stream, delimiter="\t"))

    def test_compressed_pair_and_omissions(self):
        # Deliberately separate the matched terms, with a different context in between.
        other = DOWN.replace("THP-1", "K562")
        early = UP.replace("24H", "12H")
        low = UP.replace("10uM", "1uM")
        data = gzip.compress((UP + other + early + low + DOWN).encode())
        archive = self.root / "example.gmt.gz"
        archive.write_bytes(data)
        sha = hashlib.sha256(data).hexdigest()
        result = adapter.convert(archive, "demo/v1", self.out, sha256=sha)
        self.assertEqual((result["pairs"], result["rows"], result["omitted_unpaired"]), (1, 3, 3))
        self.assertEqual(result["omitted_by_reason"], {"missing_up": 1, "missing_down": 2})
        self.assertEqual(result["input_sha256"], sha)
        self.assertEqual(result["output_sha256"], hashlib.sha256(self.out.read_bytes()).hexdigest())
        terms = json.loads(self.audit.read_text(encoding="utf-8"))["terms"]
        by_line = {term["line"]: term for term in terms}
        self.assertEqual(len(by_line), 5)
        self.assertEqual(by_line[1]["description"], "ref")
        self.assertEqual(by_line[1]["line_sha256"], hashlib.sha256(UP.encode()).hexdigest())
        self.assertEqual(by_line[1]["profile_id"], by_line[5]["profile_id"])
        self.assertEqual(by_line[2]["omitted"], "missing_up")
        self.assertNotIn("profile_id", by_line[2])
        rows = self.read_rows()
        self.assertEqual(list(rows[0]), "profile_id compound_id compound source context dose time gene effect evidence".split())
        self.assertEqual([(r["gene"], r["effect"]) for r in rows], [("A", "1"), ("B", "1"), ("C", "-1")])
        self.assertEqual({r["evidence"] for r in rows}, {"membership"})
        self.assertEqual(rows[0]["context"], "drug|line=THP-1|type=")
        self.assertEqual(rows[0]["dose"], "10uM")
        self.assertEqual(rows[0]["time"], "24H")
        self.assertEqual(rows[0]["compound"], "Example Drug")

    def test_identity_by_source_full_context_and_exact_label(self):
        self.gmt.write_text(PAIR + PAIR.replace("24H", "12H") + PAIR.replace("Drug", "drug"), encoding="utf-8")
        adapter.convert(self.gmt, "s1", self.out)
        rows = self.read_rows()
        self.assertEqual(len({r["compound_id"] for r in rows}), 2)
        self.assertEqual(len({r["profile_id"] for r in rows}), 3)
        table = self.root / "other.tsv"
        adapter.convert(self.gmt, "s2", table)
        for key in ("profile_id", "compound_id"):
            self.assertTrue({r[key] for r in rows}.isdisjoint(r[key] for r in self.read_rows(table)))

    def test_verified_map_and_empty_context(self):
        self.gmt.write_text(PAIR.replace("THP-1::::24H::10uM", "::cell type::::"), encoding="utf-8")
        result = adapter.convert(self.gmt, "v1", self.out, mapping=self.mapping)
        self.assertEqual(result["mapping_sha256"], hashlib.sha256(self.mapping.read_bytes()).hexdigest())
        row = self.read_rows()[0]
        self.assertEqual((row["compound_id"], row["time"], row["dose"]), ("CID:123", "", ""))
        self.assertEqual(row["context"], "drug|line=|type=cell%20type")

    def test_pairing_order_independent_of_physical_order(self):
        adapter.convert(self.gmt, "s1", self.out)
        self.gmt.write_bytes((DOWN + UP).encode())
        table = self.root / "reordered.tsv"
        adapter.convert(self.gmt, "s1", table)
        self.assertEqual(self.out.read_bytes(), table.read_bytes())
        original = json.loads(self.audit.read_text(encoding="utf-8"))
        reordered = json.loads((self.root / "reordered.tsv.audit.json").read_text(encoding="utf-8"))
        self.assertNotEqual(original["input_sha256"], reordered["input_sha256"])
        self.assertNotEqual(original["terms"][0]["line"], reordered["terms"][0]["line"])

    def test_truncated_gzip_does_not_publish(self):
        self.gmt.write_bytes(gzip.compress(PAIR.encode())[:-2])
        with self.assertRaises(EOFError):
            adapter.convert(self.gmt, "s1", self.out)
        self.assertFalse(self.out.exists())
        self.assertFalse(self.audit.exists())

    def test_bad_map(self):
        for text in (MAP + "Example Drug\tCID:124\n", MAP + "Alias\tCID:123\n",
                     MAP.replace("Drug", "drug"), MAP.replace("CID:123", ""), ""):
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.mapping.write_text(text, encoding="utf-8")
                adapter.convert(self.gmt, "v1", self.out, mapping=self.mapping)
        self.assertFalse(self.out.exists())
        self.assertFalse(self.audit.exists())

    def test_rejects_invalid_or_unpaired_only_files(self):
        for text, reason in [
            ("", "no complete"), (UP, "missing_down"), (DOWN, "missing_up"),
            (PAIR + UP, "duplicate direction"), (UP + DOWN.replace("\tC", "\ta"), "overlapping"),
            (PAIR.replace("\tB", "\tA"), "duplicate gene"),
            (PAIR.replace("\tB", "\t"), "unweighted"), (PAIR.replace("\tB", "\tB,1"), "unweighted"),
            (PAIR.replace(" up", " up down"), "ambiguous"),
            (PAIR.replace(" down", " dn"), "canonical"),
            (PAIR.replace("::24H", ""), "canonical"),
            ("GENE::K562::::24H::::KD::CRISPRi down\t\tX\n", "canonical"),
        ]:
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, reason):
                self.gmt.write_text(text, encoding="utf-8")
                adapter.convert(self.gmt, "v1", self.out)
        self.assertFalse(self.out.exists())
        self.assertFalse(self.audit.exists())

    def test_hash_and_output_collisions(self):
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            adapter.convert(self.gmt, "v1", self.out, sha256="0" * 64)
        self.assertFalse(self.out.exists())
        with self.assertRaises(FileExistsError):
            adapter.convert(self.gmt, "v1", self.gmt)
        self.assertEqual(self.gmt.read_bytes(), PAIR.encode())
        self.audit.write_text("original", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            adapter.convert(self.gmt, "v1", self.out)
        self.assertFalse(self.out.exists())

    def test_cli_requires_source(self):
        args = [sys.executable, "-B", adapter.__file__, "--gmt", str(self.gmt), "--out", str(self.out)]
        failed = subprocess.run(args, capture_output=True, text=True)
        self.assertEqual(failed.returncode, 2)
        self.assertIn("--source", failed.stderr)
        self.assertFalse(self.out.exists())
        result = subprocess.run(args + ["--source", "demo"], capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(result.stdout)["pairs"], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
