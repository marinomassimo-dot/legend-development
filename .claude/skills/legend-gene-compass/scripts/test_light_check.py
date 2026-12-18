"""Synthetic tests for the GSE102827 light-control replay. No downloads."""
from io import StringIO
import unittest

import light_check as light


def sample_records():
    for i in range(1, 13):
        gsm, title = f"GSM{2816594 + i}", f"4-99-{i}"
        yield f"^SAMPLE = {gsm}"
        yield f"!Sample_geo_accession = {gsm}"
        yield f"!Sample_title = {title}"
        yield "!Sample_source_name_ch1 = visual cortex"
        yield "!Sample_organism_ch1 = Mus musculus"
        yield "!Sample_characteristics_ch1 = age: 6-8wk"
        stimulus = "unstimulated" if i <= 8 else "1 hour light exposure"
        treatment = "control" if i <= 4 else "inhibitor cocktail"
        yield f"!Sample_characteristics_ch1 = stimulus: {stimulus}"
        yield f"!Sample_characteristics_ch1 = treatment: {treatment}"
        if i > 4:
            yield ("!Sample_supplementary_file_1 = ftp://ftp.ncbi.nlm.nih.gov/geo/samples/"
                   f"GSM2816nnn/{gsm}/suppl/{gsm}_{title}_counts.txt.gz")


class TestLightCheck(unittest.TestCase):
    def test_matched_treatment_only(self):
        groups = light.sample_groups(sample_records())
        self.assertEqual(list(groups["dark"].values()), [f"GSM{x}" for x in range(2816599, 2816603)])
        self.assertEqual(list(groups["light"].values()), [f"GSM{x}" for x in range(2816603, 2816607)])
        self.assertEqual(len(groups["excluded"]), 4)
        names = {path.rsplit("/", 1)[-1] for path, _ in light.files()}
        self.assertEqual(len(names), 10)
        for group in ("dark", "light"):
            for title, gsm in groups[group].items():
                self.assertIn(f"{gsm}_{title}_counts.txt.gz", names)

    def test_rejects_mislabelling_or_conflicts(self):
        records = list(sample_records())
        for original, replacement in [("treatment: inhibitor cocktail", "treatment: control"),
                                      ("title = 4-99-9", "title = 4-99-8"),
                                      ("1 hour light exposure", "unstimulated")]:
            with self.subTest(field=original), self.assertRaises(ValueError):
                light.sample_groups(line.replace(original, replacement) for line in records)
        with self.assertRaises(ValueError):
            light.sample_groups(records + ["!Sample_characteristics_ch1 = stimulus: unstimulated"])

    def test_join_by_title_and_detect_duplicates(self):
        titles = [f"4-99-{i}" for i in range(1, 13)]
        header = "ORF," + ",".join(reversed(titles)) + "\n"
        row = "Arc," + ",".join(str(i) for i in range(12)) + "\n"
        columns, _ = light.read_matrix(StringIO(header + row), titles)
        self.assertEqual(columns["4-99-12"]["Arc"], 0)
        self.assertEqual(columns["4-99-1"]["Arc"], 11)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            light.read_matrix(StringIO(header + row + row), titles)
        with self.assertRaisesRegex(ValueError, "titles"):
            light.read_matrix(StringIO(header.replace("4-99-12", "4-99-11") + row), titles)

    def test_count_identity_and_coverage(self):
        text = ("# featureCounts\nGeneid\tChr\tStart\tEnd\tStrand\tLength\tbatch_4-99-6/accepted_hits.bam\n"
                "Egr3\t14\t0\t10\t+\t10\t23\n")
        self.assertEqual(light.read_counts(StringIO(text), "4-99-6"), {"Egr3": 23})
        with self.assertRaisesRegex(ValueError, "mismatch"):
            light.read_counts(StringIO(text), "4-99-5")
        with self.assertRaisesRegex(ValueError, "duplicate"):
            light.read_counts(StringIO(text + "Egr3\t14\t0\t10\t+\t10\t3\n"), "4-99-6")

    def test_scale_excludes_panel_and_validates_every_shared_row(self):
        counts = dict.fromkeys(light.PANEL, 4)
        counts.update(A=1, B=3, C=0)
        normalized = {g: 0.125 * n for g, n in counts.items() if g != "Egr3"}
        normalized["2-Mar"] = 20.0
        result = light.calibrate(counts, normalized)
        self.assertEqual(result["cpm_per_count"], 0.125)
        self.assertEqual(result["reference_genes"], 2)
        self.assertEqual(result["shared"], 13)
        with self.assertRaisesRegex(ValueError, "disagree"):
            light.calibrate(counts, dict(normalized, Arc=0.25))
        with self.assertRaisesRegex(ValueError, "coverage"):
            light.calibrate({g: n for g, n in counts.items() if g != "Egr3"}, normalized)

    def test_minimum_and_margin_use_all_nine(self):
        dark = {f"d{i}": dict.fromkeys(light.PANEL, 1) for i in range(4)}
        lit = {f"l{i}": dict.fromkeys(light.PANEL, 7) for i in range(4)}
        for row in lit.values():
            row.update(Arc=3, Egr1=15, Egr3=15)
        result = light.contrast(dark | lit, dark, lit)
        self.assertEqual(result["minimum"], 1)
        self.assertAlmostEqual(result["comparator_mean"], 19 / 9)
        self.assertAlmostEqual(result["margin"], -10 / 9)
        sensitivity = light.sensitivity(dark | lit, dark, lit)
        self.assertEqual(sensitivity["omit_one"]["combinations"], 8)
        self.assertEqual(sensitivity["omit_one_per_arm"]["combinations"], 16)
        self.assertAlmostEqual(sensitivity["omit_one_per_arm"]["maximum"], -10 / 9)

    def test_log_before_averaging(self):
        values = {k: dict.fromkeys(light.PANEL, v) for k, v in zip("abcd", (1, 1, 1, 7))}
        result = light.contrast(values, "ab", "cd")
        alt = light.contrast(values, "ab", "cd", log_ratio=True)
        self.assertEqual(result["minimum"], 1)
        self.assertEqual(alt["minimum"], 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
