"""Synthetic release comparisons. No downloaded data are required."""

import argparse
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

import compass_v2 as gc
import concordance_v2 as qc


A, B = qc.SOURCES
KEY = "ABCDEFGHIJKLMN-ABCDEFGHIJ-A"
OTHER = "ABCDEFGHIJKLMN-ABCDEFGHIJ-B"


def signature(source, pid="one", label="test", key=KEY, profile="p", **extra):
    row = dict(profile_id=profile, compound_id=pid, compound=label, source=source,
               context="NPC", dose="10 um", time="24 h", inchi_key=key, measured="3", inferred="0")
    row.update(extra)
    return row


class Concordance(unittest.TestCase):
    def test_micro_alias_only(self):
        x = ("key", "NEU", "10.0 um", "24 h", "inhibition", "measured", "mmm")
        y = (*x[:2], "10 µM", *x[3:])
        z = (*x[:2], "10 mM", *x[3:])
        original = {A: {x: [1]}, B: {y: [-1], z: [3]}}
        self.assertEqual(qc.summarize(original)["matched_conditions"], 0)
        converted = qc.summarize(qc.harmonized(original))
        self.assertEqual(converted["matched_conditions"], 1)
        self.assertEqual(converted["strata"][0]["opposite"], 1)

    def test_exact_conditions_and_duplicate_weight(self):
        k = (KEY, "NPC", "10 um", "24 h", "inhibition", "measured", "mmm")
        extra = (OTHER,) + k[1:]
        values = {A: {k: [-3, 1, 2], extra: [100]}, B: {k: [-2]}}
        result = qc.summarize(values)
        row, = result["strata"]
        self.assertEqual(row["profiles"], {A: 3, B: 1})
        self.assertEqual(row["medians"], {A: 1, B: -2})
        self.assertEqual(row["within_condition_sign_conflicts"], {A: 1, B: 0})
        self.assertEqual(row["sign_concordance"], 0)
        self.assertIsNone(row["spearman"])
        self.assertIsNone(row["top10"])
        self.assertEqual(result["unmatched_conditions"], {A: 1, B: 0})
        for i, change in enumerate([OTHER, "NEU", "10 nM", "24.0 h", "axonal", "inferred_input", "mim"]):
            with self.subTest(field=i):
                other = k[:i] + (change,) + k[i+1:]
                comparison = qc.summarize({A: {k: [1]}, B: {other: [-1]}})
                self.assertEqual(comparison["matched_conditions"], 0)
                self.assertIn(("inchi_key", *qc.STRATUM)[i], comparison["no_match_reason"])

    def test_ambiguity_and_unknowns(self):
        rows = [signature(A, "alt", profile="p2"), signature(A), signature(B, "foreign"),
                signature(B, "no", key="", profile="p3"),
                signature(B, "bad", key=KEY[:14], profile="p4"),
                signature(B, "time", key=OTHER, profile="p5", time="UNKNOWN")]
        keep, exclusions = qc.eligibility({(r["source"], r["profile_id"]): r for r in rows})
        self.assertEqual(keep, {(B, "p")})
        self.assertEqual(exclusions[A]["multiple_ids_for_key_in_release"], 2)
        self.assertEqual(exclusions[B]["missing_key"], 1)
        self.assertEqual(exclusions[B]["invalid_full_key"], 1)
        self.assertEqual(exclusions[B]["unknown_or_unitless_time"], 1)
        for override in (dict(key=OTHER), dict(label="different")):
            keep, _ = qc.eligibility({(A, "p"): signature(A), (B, "p"): signature(B, **override)})
            self.assertFalse(keep)
        for dose in ("0 uM", "10", "NA", "-666", "1e309 um"):
            self.assertFalse(qc.known(dose, "dose"))
        for dose in ("10 uM", "10.0 um", "1e-2 µM"):
            self.assertTrue(qc.known(dose, "dose"))

    def test_tied_spearman_zeros_and_ccc(self):
        result = qc.metrics([1, 1, 2], [1, 2, 3])
        self.assertAlmostEqual(result["spearman"], 3**.5 / 2)
        self.assertAlmostEqual(result["lin_concordance"], .5)
        result = qc.metrics([0, 0], [1, 2])
        self.assertEqual(result["either_zero"], 2)
        self.assertIsNone(result["sign_concordance"])
        self.assertIsNone(result["spearman"])
        self.assertIsNone(qc.metrics([1, 1], [1, 1])["lin_concordance"])
        x = list(range(12))
        y = x[::-1]
        x[1] = x[2]
        self.assertEqual(qc.metrics(x, y)["top10"],
                         dict(overlap=9, sizes={A: 11, B: 10}, all_included_by_ties=False))

    def test_profile_binding_and_no_scores(self):
        sig = signature(A)
        row = dict(sig, score="", program="p", basis="incomplete_core", coverage="m--")
        token = A, "p"
        def collect(rows):
            return qc.collect(rows, {token: sig}, {token}, {"p"})
        for rows in ([], [row, row], [dict(row, context="NEU")], [dict(row, score="NaN")]):
            with self.assertRaises(ValueError):
                collect(rows)
        values, missing = collect([row])
        self.assertEqual(missing[A], 1)
        self.assertIn("no eligible", qc.summarize(values)["no_match_reason"])

    def test_verified_run_and_tamper(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            paths = [folder / f"{s}.tsv" for s in qc.SOURCES]
            sidecars = [Path(str(p) + ".provenance.tsv") for p in paths]
            for i, source in enumerate(qc.SOURCES):
                sig = signature(source, pid="id" + str(i))
                with sidecars[i].open("w") as stream:
                    gc.writer(stream, list(sig)).writerow(sig)
                with paths[i].open("w") as stream:
                    writer = gc.writer(stream, gc.LONG)
                    for g in ("KCNC1", "GAD1", "SLC32A1"):
                        writer.writerow(dict({k: sig[k] for k in gc.META}, gene=g,
                                             effect=i+1, evidence="measured"))
            args = argparse.Namespace(cortex=None, input=paths, plan=gc.CONFIG, lock=folder/"plan",
                                      out=folder/"output")
            gc.save(args.lock, gc.manifest(args))
            expected = gc.run(args)
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                qc.main(["--out", str(args.out), "--sha256", expected,
                         "--provenance", str(sidecars[1]), "--provenance", str(sidecars[0])])
            result = json.loads(output.getvalue())
            self.assertEqual(result["matched_conditions"], 1)
            self.assertEqual(result["eligible_unscored_program_rows"], {A: 2, B: 2})
            with self.assertRaisesRegex(ValueError, "Receipt"):
                qc.compare(args.out, "0"*64, sidecars)
            with self.assertRaisesRegex(ValueError, "Both"):
                qc.compare(args.out, expected, sidecars[:1])
            sidecars[0].write_text("tampered")
            with self.assertRaisesRegex(ValueError, "Unverified provenance"):
                qc.compare(args.out, expected, sidecars)


if __name__ == "__main__":
    unittest.main(verbosity=2)
