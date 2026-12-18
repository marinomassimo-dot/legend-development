"""Synthetic tests for the pinned Ginkgo reFRAME release extractor."""
import csv
import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import reframe_v2 as rf

try:
    import h5py
    import numpy as np
except ImportError:
    h5py = np = None


def condition(cid):
    return f"{cid}::THP-1::24h::10000.0"


class TestReframe(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.archive = self.root / "profiles.zip"
        self.coverage = self.root / "genes.tsv"
        self.coverage.write_text("gene\tother\nA\t1\nB\t0\n", encoding="utf-8")

    def test_exact_ids_and_metadata(self):
        row = rf.profile(condition(12))
        self.assertEqual(row, (condition(12), "PubChem:12", "CID 12",
                               "Ginkgo-ReFRAME-continuous", "THP-1", "10 µM", "24 h"))
        for bad in (condition("name"), condition("012"), condition("0"),
                    condition(12).replace("24h", "4h"), condition(12).replace("10000", "1000"),
                    condition(12).replace("THP-1", "other"), "drug up"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                rf.profile(bad)

    def test_keep_guards_and_reject_duplicate_symbols(self):
        self.assertEqual(rf.panel(self.coverage), ["A", "B"])
        for bad in ("gene\nA\nA\n", "gene\ngene \n", "gene\tgene\nA\tB\n", "gene\n"):
            self.coverage.write_text(bad, encoding="utf-8")
            with self.assertRaises(ValueError):
                rf.panel(self.coverage)

    def test_hash_before_archive_parsing(self):
        self.archive.write_bytes(b"not a zip")
        with self.assertRaisesRegex(ValueError, "archive SHA-256"), rf.local_h5ad(self.archive):
            self.fail("unexpectedly opened archive")

    def test_member_digest_and_fixed_destination(self):
        payload = b"fixture"
        with zipfile.ZipFile(self.archive, "w") as archive:
            archive.writestr(rf.MEMBER, payload)
            archive.writestr("ignore.txt", "unused")
        checksum = hashlib.sha256(self.archive.read_bytes()).hexdigest()
        with patch.multiple(rf, ARCHIVE_HASH=checksum, MEMBER_SIZE=len(payload)), \
                patch.object(rf.shutil, "disk_usage") as space:
            space.return_value.free = 2 << 30
            with self.assertRaisesRegex(ValueError, "H5AD SHA"), rf.local_h5ad(self.archive):
                self.fail("unexpectedly yielded invalid member")
            with patch.object(rf, "MEMBER_HASH", hashlib.sha256(payload).hexdigest()), \
                    rf.local_h5ad(self.archive) as path:
                self.assertEqual(Path(path).parent, self.root)
                self.assertEqual(Path(path).read_bytes(), payload)
            self.assertFalse(Path(path).exists())
            self.assertFalse((self.root / "ignore.txt").exists())


@unittest.skipUnless(h5py is not None, "optional matrix dependencies")
class TestReframeMatrix(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.table = Path(tmp.name) / "panel.tsv"
        self.file = h5py.File(Path(tmp.name) / "local.h5ad", "w")
        self.addCleanup(self.file.close)
        for group, labels in (("obs", [condition(12), condition(34)]), ("var", ["B", "A", "C"])):
            node = self.file.create_group(group)
            node.attrs["_index"] = "_index"
            node.create_dataset("_index", data=labels, dtype=h5py.string_dtype())
        self.file["X"] = np.array([[0.01, np.nan, 0.02], [0.2, 0.25, 0.2]])
        self.file["layers/logFC"] = np.array([[0.0, -0.02, 2.0], [np.nan, 0.25, 1.0]])
        self.file["layers/pValue"] = np.array([[0.99, 0.8, 0.01], [np.nan, np.nan, 0.01]])
        shape = patch.object(rf, "SHAPE", (2, 3))
        shape.start()
        self.addCleanup(shape.stop)

    def test_exact_symbols_zero_and_unavailable_effects(self):
        result = rf.export(self.file, ["A", "B", "absent"], self.table, np)
        with self.table.open(encoding="utf-8") as stream:
            rows = list(csv.DictReader(stream, delimiter="\t"))
        self.assertEqual(list(rows[0]), rf.FIELDS)
        self.assertEqual([(r["gene"], float(r["effect"])) for r in rows], [("A", -0.02), ("B", 0)])
        self.assertEqual({r["evidence"] for r in rows}, {"measured"})
        self.assertEqual(result["empty_profiles"], [condition(34)])
        self.assertEqual(result["untested_finite_effects"], 1)
        self.assertEqual(result["missing_effects"], 1)
        self.assertIsNone(result["genes"]["absent"]["index"])

    def test_disagreeing_shapes_and_bad_tests(self):
        self.file["layers/pValue"][0, 0] = 1.2
        with self.assertRaisesRegex(ValueError, "p value"):
            rf.export(self.file, ["B"], self.table, np)
        del self.file["layers/pValue"]
        self.file["layers/pValue"] = np.ones((3, 2))
        with self.assertRaisesRegex(ValueError, "matrices"):
            rf.export(self.file, ["B"], self.table, np)

    def test_duplicate_symbol_is_ambiguous(self):
        self.file["var/_index"][0] = "A"
        with self.assertRaisesRegex(ValueError, "duplicate var"):
            rf.export(self.file, ["A"], self.table, np)


if __name__ == "__main__":
    unittest.main(verbosity=2)
