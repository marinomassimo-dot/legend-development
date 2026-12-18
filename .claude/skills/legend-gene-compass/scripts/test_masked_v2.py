"""Offline unit checks. Set GSE110256_DIR and GSE92742_GENE_INFO for a public replay."""

import os
from pathlib import Path
import unittest
from unittest.mock import patch

import numpy as np

import masked_v2 as masked


class MaskedTests(unittest.TestCase):
    def test_description_index_is_exact_and_order_independent(self):
        rows = [["!Sample_description", "b", "a"], ["!Sample_geo_accession", "GSM2", "GSM1"],
                ["!Sample_title", "Beta [b]", "Alpha [a]"]]
        ids = ["a", "b"]
        self.assertEqual(masked.sample_index(rows, ids), [("GSM1", "Alpha"), ("GSM2", "Beta")])
        for bad in ([rows[0], rows[1], ["!Sample_title", "Beta [a]", "Alpha [b]"]],
                    [rows[0], ["!Sample_geo_accession", "GSM1", "GSM1"], rows[2]],
                    rows + [rows[0]]):
            with self.assertRaises(ValueError):
                masked.sample_index(bad, ids)
        with self.assertRaises(ValueError):
            masked.sample_index(rows, ["a", "B"])

    def test_corrupt_hash(self):
        with patch.object(Path, "read_bytes", return_value=b"changed"):
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                list(masked.checked_rows(Path("input"), masked.MATRIX))

    def test_test_fold_does_not_affect_its_fit(self):
        rng = np.random.default_rng(42)
        x = rng.normal(size=(30, 8))
        y = rng.normal(size=(30, 3))
        split = masked.folds(np.tile(["A", "B", "C"], 10))["prefix"]
        test = split[0]
        self.assertEqual(test.tolist(), list(range(0, 30, 3)))
        expected = masked.ridge(x, y, split)
        y[test] += 1000
        x[test[1:]] -= 1000
        np.testing.assert_allclose(masked.ridge(x, y, split)[test[0]], expected[test[0]])
        with self.assertRaisesRegex(ValueError, "partition"):
            masked.ridge(x, y, split + [test])

    def test_matching_excludes_hidden_genes_and_preserves_bins(self):
        med = dict(EGR1=10, FOS=1, ARC=1, CNP=5, high=8, low=2, x=1, y=3, z=7, w=8)
        measured = ["EGR1", "FOS", "high", "low"]
        panels = list(masked.matched_panels(med, measured, 12))
        self.assertEqual(panels, list(masked.matched_panels(med, measured, 12)))
        for panel in panels:
            self.assertEqual(len(set(panel)), 4)
            self.assertEqual(set(panel) & (set(masked.OUTPUTS) | set(measured)), masked.OBSERVED)
            self.assertEqual(len(set(panel) & {"x", "y"}), 1)
            self.assertEqual(len(set(panel) & {"z", "w"}), 1)
        with self.assertRaisesRegex(ValueError, "Insufficient"):
            list(masked.matched_panels({k: med[k] for k in measured}, measured, 2))

    def test_tied_cutoff(self):
        scores = np.arange(60, dtype=float)
        scores[49] = scores[50]
        result = masked.report(scores, scores)
        self.assertEqual(result["top10_overlap"], 11)
        self.assertEqual(result["spearman"], 1.0)

    @unittest.skipUnless(os.getenv("GSE110256_DIR") and os.getenv("GSE92742_GENE_INFO"),
                         "Provide both local public data paths to replay")
    def test_public_replay(self):
        result = masked.validate(Path(os.environ["GSE110256_DIR"]),
                                 Path(os.environ["GSE92742_GENE_INFO"]))
        self.assertEqual(result["audit"]["effects_checked"], 23326)
        self.assertEqual(result["audit"]["measured_features"], 882)
        self.assertEqual(result["audit"]["observed_targets"], ["EGR1", "FOS"])
        for mode, minimum, margin, controls in (("gsm5", 9, 3, 23), ("prefix", 10, 4, 9),
                                                ("shuffle5", 10, 3, 16)):
            run = result["runs"][mode]
            self.assertEqual(sum(run["test_sizes"]), 218)
            self.assertEqual(run["landmark"]["minimum"]["top10_overlap"], minimum)
            self.assertEqual(run["landmark"]["margin"]["top10_overlap"], margin)
            self.assertEqual(run["matched_controls"]["margin"]["at_least_landmark"], controls)


if __name__ == "__main__":
    unittest.main(verbosity=2)
