"""Offline synthetic Level 5 fixtures. No public downloads or biological conclusions."""
import csv
import gzip
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import lincs_v2

try:
    import h5py
    import numpy as np
except ImportError:
    h5py = None


KEY = "ABCDEFGHIJKLMN-ABCDEFGHIJ-A"


@unittest.skipUnless(h5py, "GCTX fixtures need h5py and numpy")
class ImportTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.out = self.root / "profiles.tsv"
        self.matrix = self.root / "level5.gctx"
        self.panel = self.root / "coverage.tsv"
        self.panel.write_text("gene\tcompass\nAAA\t1\nBBB\t0\nCCC\t0\nDDD\t1\nEEE\t1\n")
        self.gene = self.root / "gene.txt"
        self.gene.write_text("pr_gene_id\tpr_gene_symbol\tpr_is_lm\tpr_is_bing\n"
                             "11\tAAA\t1\t1\n12\tBBB\t0\t1\n13\tCCC\t0\t0\n14\tDDD\t1\t0\n")
        self.sig = self.root / "sig.txt.gz"
        with gzip.open(self.sig, "wt") as f:
            f.write("sig_id\tpert_id\tpert_iname\tcell_id\tpert_type\tpert_idose\tpert_itime\n"
                    "S1\tBRD-1\tshared\tNEU\ttrt_cp\t1 µM\t6 h\n"
                    "S2\tBRD-2\tshared\tNPC\ttrt_cp\t-666\t24 h\n"
                    "S3\tBRD-3\tother\tNEU2\ttrt_cp\t2 µM\t24 h\n"
                    "S4\tBRD-4\tother\tNPC\tctl_vehicle\t3 µM\t6 h\n"
                    "S5\tBRD-1\tshared\tNEU\ttrt_cp\t4 µM\t6 h\n")
        self.pert = self.root / "pert.txt"
        self.pert.write_text(f"pert_id\tinchi_key\nBRD-1\t{KEY}\nBRD-2\trestricted\n")
        self.fixture()

    def fixture(self, transpose=False):
        with h5py.File(self.matrix, "w") as f:
            f["0/META/ROW/id"] = [12, 13, 11]
            f["0/META/COL/id"] = np.array([b"S2", b"S4", b"S3", b"S1", b"S5"])
            z = np.array([[0, 9, -1.5], [2, 9, 3], [4, 9, 5], [0.25, 9, 1],
                          [float("nan"), 9, -666]], dtype="f4")
            f.create_dataset("0/DATA/0/matrix", data=z.T if transpose else z, chunks=(2, 2))

    def run_import(self, source="GSE92742", extra=()):
        with redirect_stdout(io.StringIO()) as output:
            lincs_v2.main(["--source", source, "--gctx", str(self.matrix), "--coverage",
                           str(self.panel), "--gene-info", str(self.gene), "--sig-info",
                           str(self.sig), "--pert-info", str(self.pert), "--out", str(self.out),
                           *extra])
        return json.loads(output.getvalue())

    def read(self, suffix=""):
        with Path(str(self.out) + suffix).open(encoding="utf-8") as f:
            return list(csv.DictReader(f, delimiter="\t"))

    def test_identity_filters_missing_and_guards(self):
        summary = self.run_import()
        self.assertEqual(summary["cells"], {"NEU": 2, "NPC": 1})
        self.assertEqual(summary["compounds"], 2)
        data = self.read()
        self.assertEqual(list(data[0]), "profile_id compound_id compound source context dose time gene effect evidence".split())
        self.assertEqual([(r["profile_id"], r["gene"], float(r["effect"]), r["evidence"]) for r in data],
                         [("S2", "AAA", -1.5, "measured"), ("S2", "BBB", 0, "inferred"),
                          ("S1", "AAA", 1, "measured"), ("S1", "BBB", 0.25, "inferred")])
        self.assertEqual(data[0]["dose"], "UNKNOWN")
        self.assertEqual(data[2]["dose"], "1 µM")
        prov = self.read(".provenance.tsv")
        self.assertEqual([r["inchi_key"] for r in prov], ["", KEY, KEY])
        self.assertEqual(prov[-1]["measured"], "0")
        rows = self.read(".coverage.tsv")
        self.assertEqual([r["status"] for r in rows],
                         ["measured", "inferred", "outside_bing", "absent_matrix", "absent_metadata"])
        self.assertEqual([r["missing"] for r in rows], ["1", "1", "3", "3", "3"])

    def test_gzip_and_transposed_result_identical(self):
        original = self.run_import("GSE70138", ["--cells", "NPC"])
        before = self.out.read_bytes()
        self.fixture(transpose=True)
        self.matrix = self.matrix.with_suffix(".gctx.gz")
        self.matrix.write_bytes(gzip.compress(self.matrix.with_suffix("").read_bytes()))
        self.assertEqual(self.run_import("GSE70138", ["--cells", "NPC"]), original)
        self.assertEqual(self.out.read_bytes(), before)
        self.assertEqual(original["profiles"], 1)

    def test_reject_ambiguous_genes_and_keys(self):
        self.run_import()
        old = self.out.read_bytes()
        with self.gene.open("a") as f:
            f.write("18\tAAA\t0\t1\n")
        with self.assertRaisesRegex(ValueError, "Ambiguous gene"):
            self.run_import()
        self.assertEqual(self.out.read_bytes(), old)
        self.gene.write_text(self.gene.read_text().split("18\t")[0])
        with self.pert.open("a") as f:
            f.write(f"BRD-1\t{KEY[:-1]}B\n")
        with self.assertRaisesRegex(ValueError, "Conflicting InChIKeys"):
            self.run_import()

    def test_reject_duplicate_axis_and_signature(self):
        with h5py.File(self.matrix, "r+") as f:
            f["0/META/COL/id"][1] = b"S2"
        with self.assertRaisesRegex(ValueError, "duplicate GCTX"):
            self.run_import()
        with gzip.open(self.sig, "at") as f:
            f.write("S2\tBRD-1\tshared\tNEU\ttrt_cp\t1 µM\t6 h\n")
        with self.assertRaisesRegex(ValueError, "duplicate sig_id"):
            self.run_import()


if __name__ == "__main__":
    unittest.main(verbosity=2)
