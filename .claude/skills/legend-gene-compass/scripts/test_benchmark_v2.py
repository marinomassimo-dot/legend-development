"""Public replay and synthetic edge cases for the plasticity benchmark."""

import io
import json
import unittest
from unittest.mock import patch

import benchmark_v2 as screen


def example(gsm="GSM1"):
    meta = dict(compound="example", nominal_uM="1", gsm=gsm)
    effects = dict.fromkeys(screen.EFFECTS, "0")
    effects.update(meta, ARC="0.250", EGR1="0.30", GAMT="0.15", SLC16A7="-0.15")
    row = dict.fromkeys(screen.SCREEN, "1")
    row.update(meta, route="plasticity", core_value="0.25", other_IEG="0.10",
               ISR="0", heat="0", block_n="1", omit="9")
    return row, effects


class BenchmarkTests(unittest.TestCase):
    def test_public_funnel_and_alternate_references(self):
        result = screen.benchmark()
        self.assertEqual(list(result["funnel"].values()), [218, 41, 13, 6, 1, 0])
        self.assertEqual(list(result["through"].values()), [13, 6, 1, 1, 1, 1])
        self.assertEqual(result["all"], dict(n=218, primary=1, ratio_pass=0, omit_any=3,
                                             omit_all=0, block_available=174, block_missing=44,
                                             block_pass=0, robust=0))
        candidate, = result["primary_passes"]
        self.assertEqual(candidate["gsm"], "GSM2983438")
        self.assertEqual((candidate["minimum_rank"], candidate["margin_rank"]), (21, 33))
        self.assertEqual((candidate["ratio"], candidate["omit"], candidate["block"]),
                         (False, 3, False))
        self.assertEqual(result["top"]["overlap"], 2)
        self.assertAlmostEqual(result["spearman"], 0.440867937)

    def test_cli_and_order(self):
        output = io.StringIO()
        screen.main(["--details", "--top", "218"], output)
        result = json.loads(output.getvalue())
        self.assertEqual(result["top"]["minimum"], result["all"])
        self.assertEqual(result["top"]["margin"], result["all"])
        ids = [row["gsm"] for row in result["rows"]]
        self.assertEqual(ids, sorted(set(ids)))
        self.assertEqual(sum(r["block"] is None for r in result["rows"]), 44)

    def test_exact_thresholds_and_missing_reference(self):
        row, effects = example()
        self.assertTrue(screen.evaluate(row, effects)["robust"])
        row.update(block_n="0", block="NA", robust="0")
        result = screen.evaluate(row, effects)
        self.assertIsNone(result["block"])
        self.assertFalse(result["robust"])
        row.update(block="0")
        with self.assertRaisesRegex(ValueError, "block"):
            screen.evaluate(row, effects)

    def test_ties_and_independent_row_order(self):
        self.assertEqual(screen.midranks([1, 2, 1, -3, 5, 5]), [4.5, 3, 4.5, 6, 1.5, 1.5])
        a, x = example("A")
        b, y = example("B")
        b["other_IEG"] = "0.05"
        with patch.object(screen, "read_table", side_effect=[({"A": a, "B": b}, "s"),
                                                            ({"B": y, "A": x}, "e")]):
            result = screen.benchmark(top=1, details=True)
        self.assertEqual(result["top"]["minimum"]["n"], 2)
        self.assertEqual(result["top"]["margin"]["n"], 1)
        self.assertEqual(result["top"]["overlap"], 1)
        self.assertIsNone(result["spearman"])
        self.assertEqual([r["margin_rank"] for r in result["rows"]], [2, 1])

    def test_inconsistent_flags_and_bad_inputs(self):
        for field, value in (("robust", "0"), ("through_core", "0"), ("passes", "0"),
                             ("omit", "10"), ("ratio", "NA"), ("other_IEG", "NaN"),
                             ("compound", "swapped"), ("core_value", "0.24")):
            row, effects = example()
            row[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                screen.evaluate(row, effects)

    def test_unmatched_and_duplicate_accessions(self):
        with patch.object(screen, "read_table", side_effect=[({"A": {}}, "s"), ({"B": {}}, "e")]):
            with self.assertRaisesRegex(ValueError, "GSM sets"):
                screen.benchmark(top=1)
        with patch.object(screen.Path, "read_bytes", return_value=b"gsm\nA\nA\n"):
            with self.assertRaisesRegex(ValueError, "duplicate gsm"):
                screen.read_table(screen.Path("test.tsv"), {"gsm"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
