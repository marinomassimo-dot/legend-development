"""Synthetic tests for the offline LINCS identity audit. No downloads required."""

import argparse
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

import compass_v2 as gc
import identity_v21 as audit


A, B = audit.SOURCES
KEY = "ABCDEFGHIJKLMN-ABCDEFGHIJ-A"
OTHER = "ZYXWVUTSRQPONM-ABCDEFGHIJ-A"


def signature(profile, pid, key=KEY, label="example", source=A, **changes):
    row = dict(profile_id=profile, compound_id=pid, compound=label, source=source,
               context="NPC", dose="10 um", time="24 h", inchi_key=key, measured="3", inferred="0")
    row.update(changes)
    return row


def profile(sig, value, **changes):
    row = dict(sig, program="inhibition", basis="measured", coverage="mmm", score=str(value))
    row.update(changes)
    return row


def index(*rows):
    return {(r["source"], r["profile_id"]): r for r in rows}


class Identity(unittest.TestCase):
    def test_exact_name_within_release_and_flag_precedence(self):
        signatures = index(
            signature("1", "a"), signature("2", "b", KEY[:-1] + "B"),
            signature("3", "c", ""), signature("4", "d", label="Example"),
            signature("5", "e", label="two"), signature("6", "f", label="two"),
            signature("7", "g", KEY[:14], "bad"), signature("8", "h", OTHER, "bad"),
            signature("9", "i", "", "missing"), signature("1", "a", OTHER, source=B))
        _, flags, counts = audit._identities(signatures)
        self.assertEqual(flags[A, "a"], "conflicting_structure")
        self.assertEqual(flags[A, "c"], "conflicting_structure")
        self.assertEqual(flags[B, "a"], "single_id")
        self.assertEqual(flags[A, "d"], "single_id")
        self.assertEqual(flags[A, "e"], "same_key_multiple_ids")
        for pid in "ghi":
            self.assertEqual(flags[A, pid], "incomplete_key")
        self.assertEqual(counts[A]["labels"], 5)
        self.assertEqual(counts[A]["multiple_ids"], 3)
        self.assertEqual(counts[A]["multiple_known_full_keys"], 1)
        self.assertEqual(counts[A]["multiple_known_first_blocks"], 0)
        self.assertEqual(counts[A]["ids_without_valid_key"], 3)

    def test_contradictory_metadata_for_one_id(self):
        for other in (signature("2", "a", OTHER), signature("2", "a", label="other")):
            with self.assertRaisesRegex(ValueError, "Inconsistent"):
                audit._identities(index(signature("1", "a"), other))

    def test_comparison_units_zeros_and_medians(self):
        # One name has two IDs in one block with a zero median and a third in another.
        # A second name contributes one strict opposite pair under the same exposure.
        signatures = index(signature("1", "a"), signature("2", "b"), signature("3", "c", OTHER),
                           signature("4", "d", label="two"), signature("5", "e", OTHER, "two"),
                           signature("6", "f", "", "third"), signature("7", "f", "", "third"),
                           signature("8", "g", "", "third", dose="UNKNOWN"), signature("9", "h"))
        rows = [profile(sig, value) for sig, value in zip(signatures.values(), (-1, 1, 1, -3, 1, 2, -2, 1, ""))]
        labels, _, _ = audit._identities(signatures)
        scores, coverage = audit._collect(reversed(rows), signatures, ["inhibition"])
        stats = audit._comparisons(labels[A], scores[A], ["inhibition"])
        self.assertEqual(coverage[A], dict(scored_known_exposure=7, unknown_exposure=1, unscored=1))
        self.assertEqual(stats["first_block_conditions"]["by_program"]["inhibition"],
                         dict(total=2, opposite=1, any_zero=1))
        self.assertEqual(stats["first_block_conditions"]["opposite_labels"], 1)
        for group in ("two_id_first_block_pairs", "same_id_repeat_pairs"):
            self.assertEqual(stats[group]["inhibition"], dict(total=1, opposite=1, any_zero=0))

    def test_strata_must_match(self):
        a = signature("1", "a")
        for change in (dict(context="NEU"), dict(time="24.0 h"), dict(dose="10 µM"),
                       dict(basis="inferred_input"), dict(coverage="mim")):
            with self.subTest(change=change):
                b = signature("2", "b", OTHER, **change)
                sigs = index(a, b)
                labels, _, _ = audit._identities(sigs)
                scores, _ = audit._collect([profile(a, 1), profile(b, -1, **change)], sigs, ["inhibition"])
                result = audit._comparisons(labels[A], scores[A], ["inhibition"])
                self.assertEqual(result["first_block_conditions"]["total"], 0)

    def test_profile_binding(self):
        sig = signature("1", "a")
        row = profile(sig, 1)
        for rows in ([], [row, row], [dict(row, compound_id="x")], [dict(row, program="unplanned")],
                     [dict(row, score="-666")], [dict(row, score="NaN")]):
            with self.assertRaises(ValueError):
                audit._collect(rows, index(sig), ["inhibition"])

    def test_verified_cli_and_api(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            files, sidecars = [], []
            for source in (A, B):
                sig = signature("1", "a", source=source)
                files.append(folder / f"{source}.tsv")
                sidecars.append(folder / f"{source}.tsv.provenance.tsv")
                with sidecars[-1].open("w") as stream:
                    gc.writer(stream, list(sig)).writerow(sig)
                with files[-1].open("w") as stream:
                    writer = gc.writer(stream, gc.LONG)
                    for gene in ("KCNC1", "GAD1", "SLC32A1"):
                        writer.writerow(dict({k: sig[k] for k in gc.META}, gene=gene,
                                             effect=1, evidence="measured"))
            args = argparse.Namespace(cortex=None, input=files, plan=gc.CONFIG, lock=folder/"plan",
                                      out=folder/"run")
            gc.save(args.lock, gc.manifest(args))
            expected = gc.run(args)
            self.assertEqual(audit.identity_flags(args.out, expected, reversed(sidecars)),
                             {(A, "a"): "single_id", (B, "a"): "single_id"})
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                audit.main(["--out", str(args.out), "--sha256", expected,
                            "--provenance", str(sidecars[0]), "--provenance", str(sidecars[1])])
            report = json.loads(output.getvalue())
            self.assertEqual(report["sources"][A]["program_rows"]["unscored"], 2)
            self.assertEqual(report["provenance_sha256"][B], gc.digest(sidecars[1]))
            with self.assertRaisesRegex(ValueError, "Receipt"):
                audit.identity_flags(args.out, "0"*64, sidecars)
            with self.assertRaisesRegex(ValueError, "Both"):
                audit.identity_flags(args.out, expected, sidecars[:1])
            sidecars[0].write_text("tampered")
            with self.assertRaisesRegex(ValueError, "Unverified provenance"):
                audit.identity_flags(args.out, expected, sidecars)
            (args.out/"profiles.tsv").write_text("tampered")
            with self.assertRaisesRegex(ValueError, "Receipt"):
                audit.identity_flags(args.out, expected, sidecars)


if __name__ == "__main__":
    unittest.main(verbosity=2)
