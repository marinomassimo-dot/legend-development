#!/usr/bin/env python3
"""Synthetic FDA name and key tests. No network or public downloads required."""

import contextlib
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

import fda_index as fda


HEADER = b"source\tcompound_id\tcompound\n"
TITLES = b"compound_id\tpubchem_title\n"
PRODUCTS = """Ingredient~Appl_Type~Appl_No~Product_No~Type~Trade_Name
TEST SALT~A~000001~001~RX~TRADE
TEST SALT~A~000001~002~DISCN~OTHER
FORMER~N~000002~001~DISCN~TRADE
MULTI A; MULTI B~N~000003~001~RX~MULTI
TEST SALT~N~000004~001~OTC~OTHER
OTC ONLY~A~000005~001~OTC~TRADE
"""


def archive(products=PRODUCTS, filenames=("products.txt",)):
    stream = io.BytesIO()
    with ZipFile(stream, "w") as data:
        for name in filenames:
            data.writestr(name, products)
    return stream.getvalue()


def read(output):
    return list(csv.DictReader(io.StringIO(output.decode("utf-8")), delimiter="\t"))


class FDAIndex(unittest.TestCase):
    def test_exact_names_only(self):
        names = ["test   Salt ", "Test", "Test-Salt", "TRADE", "Multi A", "Multi B",
                 "MULTI A; MULTI B", "Former", "OTC ONLY", "teſt salt", "(R)-Test Salt"]
        raw = HEADER + "".join(f"A\t{n:02d}\t{name}\n" for n, name in enumerate(names)).encode()
        out, audit = fda.build(raw, archive())
        rows = read(out)
        self.assertEqual(len(rows), len(names))
        self.assertEqual([r["fda_status"] for r in rows], ["rx_or_otc"] + ["no_exact_match"] * 6
                         + ["discontinued_only", "rx_or_otc", "no_exact_match", "no_exact_match"])
        self.assertEqual(rows[0]["product_ids"], "A000001-001:RX|A000001-002:DISCN|N000004-001:OTC")
        for field in ("rx_products", "otc_products", "discontinued_products"):
            self.assertEqual(rows[0][field], "1")
        self.assertEqual(audit["fda"]["combination_rows_excluded"], 1)
        self.assertEqual(audit["fda"]["single_by_type"], {"RX": 1, "DISCN": 2, "OTC": 2})
        self.assertEqual(audit["fda"]["products_sha256"], sha256(PRODUCTS.encode()).hexdigest())

    def test_shared_names_keep_source_and_identity(self):
        entries = [b"B\tx\tTest Salt\n", b"A\tx\tTest salt\n", b"A\ty\tTEST SALT\n"]
        raw = HEADER + b"".join(entries + entries)
        out, audit = fda.build(raw, archive())
        rows = read(out)
        self.assertEqual([(r["source"], r["compound_id"]) for r in rows],
                         [("A", "x"), ("A", "y"), ("B", "x")])
        self.assertTrue(all(r["shared_name_keys"] == "3" for r in rows))
        self.assertEqual((audit["roster_rows"], audit["roster_keys"]), (6, 3))
        self.assertEqual((audit["shared_names"], audit["matched_names"]), (1, 1))
        self.assertEqual(audit["by_source"]["A"]["rx_or_otc"], 2)
        self.assertEqual(fda.build(HEADER + b"".join(reversed(entries)), archive())[0], out)

    def test_titles_only_for_exact_cid(self):
        raw = (HEADER + b"A\tPubChem:17\tCID 17\nA\tPubChem:18\tCID 18\nA\tPubChem:19\tCID 19\n"
               b"A\tPubChem:20\tCID 20\nA\tlabel:a\tCID 17\nA\tother\tBRD-A123\n")
        titles = TITLES + b"PubChem:17\tTest salt\nPubChem:18\t\nPubChem:19\tCID 19\n"
        rows = read(fda.build(raw, archive(), titles)[0])
        self.assertEqual(rows[0]["name_origin"], "pubchem_title")
        self.assertEqual(rows[0]["fda_status"], "rx_or_otc")
        self.assertTrue(all(r["fda_status"] == "unresolved" for r in rows[1:]))
        self.assertTrue(all(not r["product_ids"] for r in rows[1:]))
        _, audit = fda.build(raw, archive())
        self.assertEqual(audit["by_status"]["unresolved"], 6)
        self.assertIsNone(audit["pubchem_sha256"])

    def test_reject_broken_roster_or_title_join(self):
        roster = HEADER + b"S\tPubChem:1\tCID 1\n"
        for raw in (HEADER, HEADER + b"A\tx\n", HEADER + b"\ty\ttest\n",
                    HEADER + b"A\tz\tTest\tExtra\n", HEADER + b"B\tPubChem:1\tCID 2\n",
                    roster + b"S\tPubChem:1\tConflicting\n",
                    b"source\tcompound_id\tcompound\tcompound\nS\tx\tTest\tTest\n"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                fda.build(raw, archive())
        for entries in (b"PubChem:1\tA\nPubChem:1\tB\n", b"Other:1\tA\n"):
            with self.subTest(entries=entries), self.assertRaises(ValueError):
                fda.build(roster, archive(), TITLES + entries)

    def test_reject_invalid_fda_record_or_ambiguous_member(self):
        for bad in (PRODUCTS.replace("~RX~", "~NEW~"), PRODUCTS.replace("000001", "001"),
                    PRODUCTS.replace("~002~", "~001~"), PRODUCTS.replace("Ingredient", "Missing"),
                    PRODUCTS.replace("TEST SALT", ""), PRODUCTS.splitlines()[0]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                fda.ingredients(archive(bad))
        for names in (("Products.txt", "products.txt"), ("patent.txt",)):
            with self.subTest(names=names), self.assertRaises(ValueError):
                fda.ingredients(archive(filenames=names))

    def test_cli_replay_hashes_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            drugs, data, out = (folder / name for name in ("compounds.tsv", "FDA.zip", "fda.tsv"))
            audit = folder / "fda.tsv.audit.json"
            drugs.write_bytes(HEADER + b"A\t1\tTest salt\n")
            data.write_bytes(archive())
            argv = ["--compounds", str(drugs), "--orange-book", str(data), "--out", str(out)]
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                fda.main(argv + ["--compounds-sha256", "0" * 64])
            self.assertFalse(out.exists() or audit.exists())
            expected = sha256(drugs.read_bytes()).hexdigest()
            with contextlib.redirect_stdout(io.StringIO()) as stdout:
                fda.main(argv + ["--compounds-sha256", expected])
            info = json.loads(audit.read_text(encoding="utf-8"))
            self.assertEqual(info["compounds_sha256"], expected)
            self.assertEqual(info["orange_book_sha256"], sha256(data.read_bytes()).hexdigest())
            self.assertEqual(info["output_sha256"], sha256(out.read_bytes()).hexdigest())
            self.assertEqual(info["output_sha256"], stdout.getvalue().strip())
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                fda.main(argv)
            self.assertEqual(info["output_sha256"], sha256(out.read_bytes()).hexdigest())


if __name__ == "__main__":
    unittest.main(verbosity=2)
