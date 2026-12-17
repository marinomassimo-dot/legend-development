"""Synthetic assays. Symbols below are test keys, not biological evidence."""
import csv
import io
import json
import math
import tempfile
import unittest
from pathlib import Path

import direction
import gene_compass
import isoforms
import preflight
import stability
from assay import GROUPS, INPUT


class SequenceTests(unittest.TestCase):
    def test_require_in_frame_ordered_segments_and_stop(self):
        def hit(dna):
            return isoforms.contains_orfs(dna, "MAK", ["A", "K"])

        self.assertEqual(hit("ATGGCTAAATAG"), (True, True))
        self.assertEqual(hit("ATGGCTGGTAAATAG"), (False, True))
        for dna in ("ATGGCTAAA", "ATGAAAGCTTAG", "ATGGCTTAAATGAAATAG",
                    "ATGGCTNNNAAATAG", "GCTAAATAG"):
            self.assertEqual(hit(dna), (False, False))

    def test_known_start_constrains_internal_orf(self):
        dna = "ATGATGGCTAAATAG"
        self.assertTrue(isoforms.contains_orfs(dna, "MAK", [])[0])
        self.assertEqual(isoforms.contains_orfs(dna, "MAK", [], 1), (False, False))
        with self.assertRaises(ValueError):
            isoforms.contains_orfs(dna, "MAK", [], 2)


class AssayTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.spec = dict(gene_id="G.1", protein="ref.fa", accession="P.1",
                         segments=[[2, 2], [3, 3]], rationale="synthetic profile")
        self.cfg = dict(cdna="models.fa", tpm="linear.tsv", design="design.tsv",
                        model="wwox", source="simulation", release="test1", context="ctx",
                        species="mouse", floor_tpm=.1, genes={"ARC": self.spec})
        self.write("ref.fa", ">P.1\nMAK\n")
        self.tx = {"T.1": ("protein_coding", "ATGGCTAAATGA"),
                   "B.1": ("protein_coding", "ATGGCTGGTAAATGA"),
                   "C.1": ("protein_coding", "ATGGCT"),
                   "N.1": ("nonsense_mediated_decay", "ATGGCTAAATGA"),
                   "R.1": ("retained_intron", "ATGGCTAAATGA")}
        self.prepare("four")

    def write(self, name, content):
        path = self.root / name
        path.write_text(content)
        return str(path)

    def prepare(self, mode):
        self.cfg["mode"] = mode
        self.cfg["model"] = "reference" if mode == "reference" else "wwox"
        self.names = [f"s{i}" for i in range(len(GROUPS[mode])*2)]
        self.design = self.write("design.tsv", "sample\tunit\tarm\n"+"".join(
            f"{s}\t{s}\t{GROUPS[mode][i//2]}\n" for i, s in enumerate(self.names)))
        self.vals = {k: [0]*len(self.names) for k in self.tx}
        self.vals["T.1"] = [5, 5, 2, 2] if mode != "four" else [5, 5, 5, 5, 2, 2, 1, 1]
        if mode == "four":
            self.vals["N.1"][-2:] = [4, 4]

    def manifest(self):
        self.write("models.fa", "".join(
            f">{t} gene:G.1 gene_symbol:Arc transcript_biotype:{bio}\n{dna}\n"
            for t, (bio, dna) in self.tx.items()))
        self.write("linear.tsv", "transcript\t"+"\t".join(self.names)+"\n"+"".join(
            t+"\t"+"\t".join(map(str, vals))+"\n" for t, vals in self.vals.items()))
        return self.write("manifest.json", json.dumps(self.cfg))

    def get(self):
        return next(isoforms.audit(self.manifest()))[1]

    def output(self, fn, args):
        out = io.StringIO()
        fn(args, out)
        return list(csv.DictReader(io.StringIO(out.getvalue()), delimiter="\t"))

    def test_reversal_from_decay_species_only(self):
        row = self.get()
        self.assertEqual((row["total_models"], row["exact_models"], row["compatible_models"]), (5, 1, 2))
        self.assertAlmostEqual(row["total_distance_gain"], 1)
        self.assertLess(row["compatible_distance_gain"], 0)
        self.assertEqual(row["isoform_status"], "discordant")
        self.assertIn("total_vs_exact_distance_gain", row["isoform_flags"])
        self.assertIn("assignment_unverified", row["isoform_flags"])
        rows = self.output(isoforms.main, [self.manifest(), "--view", "transcripts"])
        self.assertEqual([r["sequence_class"] for r in rows],
                         ["exact", "segments", "unresolved_coding", "excluded_biotype", "excluded_biotype"])
        units = self.output(isoforms.main, [self.manifest(), "--view", "units"])
        self.assertEqual(len(units), 8)
        self.assertEqual(float(units[-1]["compatible_tpm"]), 1)

    def test_opposing_coding_isoforms_and_stability(self):
        self.prepare("baseline")
        self.vals["B.1"] = [0, 0, 0, 8]
        row = self.get()
        self.assertIn("compatible_baseline_scale_sensitive", row["isoform_flags"])
        self.assertIn("opposing_compatible_baseline", row["isoform_flags"])
        self.assertIn("compatible_baseline_unstable", row["isoform_flags"])
        self.assertAlmostEqual(row["compatible_baseline"], (math.log2(3)+math.log2(11))/2-math.log2(6))
        self.assertEqual(row["compatible_mutant_vehicle_tpm"], 6)
        self.assertEqual(row["compatible_drug_shift"], "NA")
        self.vals["B.1"][-1] = 10
        self.assertIn("exact_vs_compatible_baseline", self.get()["isoform_flags"])

    def test_no_model_is_distinct_from_undetected(self):
        self.prepare("baseline")
        self.vals["T.1"] = [0]*4
        self.vals["C.1"] = [1]*4
        r = self.get()
        self.assertEqual(r["isoform_status"], "unresolved")
        self.assertEqual(r["compatible_reference_vehicle_tpm"], 0)
        self.assertEqual(r["compatible_baseline"], "NA")
        self.assertIn("compatible_undetected", r["isoform_flags"])
        self.spec["segments"] = []
        self.write("ref.fa", ">P.1\nMPK\n")
        row = self.get()
        self.assertIn("no_compatible_model", row["isoform_flags"])
        self.assertEqual(row["compatible_reference_vehicle_tpm"], "NA")

    def test_annotated_start_and_assignment(self):
        self.prepare("baseline")
        self.spec.update(cds_starts={"T.1": 1, "B.1": 1}, resolved=["T.1"])
        with self.assertRaises(ValueError):
            self.get()
        self.spec.update(cds_source="test CDS", assignment_source="test junction")
        self.assertEqual(self.get()["isoform_status"], "sequence_concordant")

    def test_shared_sequence_cannot_be_assigned_by_a_short_window(self):
        self.cfg["read_length"] = 6
        # The decay model contains every window of the exact coding sequence.
        row = self.get()
        self.assertIn("exact_no_distinct_window", row["isoform_flags"])
        tx = self.output(isoforms.main, [self.manifest(), "--view", "transcripts"])
        self.assertEqual(tx[0]["compatible_distinct_windows"], "0")
        self.assertGreater(int(tx[1]["compatible_distinct_windows"]), 0)
        self.assertEqual(tx[1]["exact_distinct_windows"], "NA")

    def test_missing_and_invalid_quantification(self):
        del self.vals["B.1"]
        with self.assertRaisesRegex(ValueError, "Missing 1"):
            self.get()
        for bad in (float("nan"), -1, float("inf")):
            self.vals["B.1"] = [bad]*8
            with self.assertRaises(ValueError):
                self.get()
        self.vals["B.1"] = [0]*8
        self.spec["segments"] = [[2, 3], [3, 4]]
        with self.assertRaises(ValueError):
            self.get()
        self.spec["segments"] = []
        self.spec["gene_id"] = "G.2"
        with self.assertRaises(ValueError):
            self.get()

    def test_mismatch_refused_before_integration(self):
        path = self.manifest()
        for kwargs in (dict(mode="baseline"), dict(context="hip"), dict(model="transfer")):
            with self.assertRaises(ValueError):
                list(isoforms.audit(path, **kwargs))
        with self.assertRaisesRegex(ValueError, "levels disagree"):
            isoforms.attach([{"gene": "ARC"}], path, "four", levels={"ARC": [0]*4})
        with self.assertRaisesRegex(ValueError, "No isoform profile"):
            isoforms.attach([{"gene": "X"}], path, "four")
        self.cfg["species"] = "human"
        with self.assertRaisesRegex(ValueError, "Expected mouse"):
            self.get()

    def test_preflight_and_baseline_reader(self):
        self.prepare("baseline")
        a, b = math.log2(6), math.log2(3)
        p = self.write("baseline.tsv", f"gene\treference_vehicle\tmutant_vehicle\nARC\t{a}\t{b}\nX\t2\t1\n")
        args = ["--context", "ctx", "--genes", "ARC", "--isoforms", self.manifest()]
        self.assertEqual(self.output(preflight.main, args+["--selection", p])[0]["isoform_mode"], "baseline")
        row = self.output(direction.main, args)[0]
        self.assertEqual(float(row["exact_baseline"]), -1)
        self.assertEqual(row["exact_distance_gain"], "NA")
        self.assertEqual(self.output(direction.main, args[:-2])[0]["isoform_status"], "unassessed")

    def test_reference_only_never_returns_gain(self):
        self.prepare("reference")
        p = self.write("shifts.tsv", "gene\tdrug_shift\nARC\t-1\n")
        row = self.output(direction.main, ["--context", "ctx", "--shifts", p, "--model", "reference",
                                           "--isoforms", self.manifest()])[0]
        self.assertEqual(float(row["compatible_drug_shift"]), -1)
        self.assertEqual(row["compatible_distance_gain"], "NA")

    def test_four_arm_entry_points(self):
        a, b = math.log2(6), math.log2(3)
        p = self.write("means.tsv", "\t".join(INPUT)+f"\nARC\t-1\t{a}\t{a}\t{b}\t{a}\n")
        flags = ["--context", "ctx", "--model", "wwox", "--isoforms", self.manifest()]
        row = self.output(direction.main, flags+["--means", p, "--function", "adverse"])[0]
        self.assertIn("reject_functional_rescue", row["assessment"])
        self.assertEqual(row["isoform_status"], "discordant")
        self.assertAlmostEqual(float(row["distance_gain"]), 1)
        self.assertLess(float(row["compatible_distance_gain"]), 0)
        self.assertEqual(self.output(gene_compass.main, p)[0]["isoform_status"], "unassessed")
        values = [a, a, a, a, b, b, a, a]
        def units():
            return self.write("log.tsv", "gene\t"+"\t".join(self.names)+"\nARC\t"+"\t".join(map(str, values))+"\n")
        args = flags+["--units", units(), "--design", self.design, "--genes", "ARC"]
        self.assertEqual(self.output(stability.main, args)[0]["isoform_status"], "discordant")
        values[1] += 1
        units()
        with self.assertRaisesRegex(ValueError, "unit data disagree"):
            self.output(stability.main, args)


if __name__ == "__main__":
    unittest.main(verbosity=2)
