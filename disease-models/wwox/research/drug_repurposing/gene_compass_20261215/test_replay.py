"""Independent checks on the bundled tables. No local GEO cache required."""
import csv
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
MYELIN = set("MBP PLP1 MOG MAG MOBP CNP".split())


def read(table):
    with (HERE/(table+".tsv")).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


class PublicReplay(unittest.TestCase):
    def test_denominators(self):
        main = read("cross")[1]
        hits = read("stable")
        self.assertEqual((main["eligible"], main["raw"], main["centered"]), ("10288", "282", "95"))
        self.assertEqual(len({r["gene"] for r in hits}), int(main["stable_both"]))
        self.assertEqual(sum(float(r["org"]) < 0 for r in hits), int(main["down"]))
        self.assertEqual(sum(int(r["followed"]) for r in hits), 11)
        for r in hits:
            for column, value in list(r.items())[3:]:
                self.assertGreaterEqual(abs(float(value)), .25, column)
                self.assertGreater(float(value)*float(r["org"]), 0)
        self.assertEqual([x["stable_both"] for x in read("cross")], ["162", "49", "5"])

    def test_local_harm_would_be_missed(self):
        rows = [r for r in read("panel") if r["gene"] in MYELIN]
        self.assertEqual(len(rows), 6)
        for r in rows:
            self.assertEqual((r["mouse_pair"], r["all_three"]), ("1", "0"))
        hip = [r for r in read("hippocampus") if r["gene"] in MYELIN]
        self.assertEqual(len(hip), 18)
        self.assertTrue(all(r["direction"] == "-1" for r in hip))

    def test_composition(self):
        for r in read("composition"):
            self.assertAlmostEqual(float(r["ko_retained"]) - float(r["ctrl_retained"]),
                                   float(r["within"]) + float(r["composition"]), delta=3e-6)
        rows = [r for r in read("pools") if r["gene"] == "SLC1A2"]
        self.assertTrue(any("Slc1a2" in r["markers_removed"] for r in rows))
        self.assertTrue(all(float(r["ko_std"]) > float(r["ctrl_std"]) for r in rows))
        self.assertEqual({r["hip_direction"] for r in read("panel") if r["gene"]=="SLC1A2"}, {"-1"})

    def test_no_protein_or_cell_inference(self):
        r, = (r for r in read("pools") if r["gene"]=="KCNJ10" and r["group"]=="MOL")
        self.assertEqual((r["ko_positive"], r["sparse"]), ("1", "1"))
        r, = (r for r in read("pools") if r["gene"]=="GPNMB" and r["group"]=="microglia")
        self.assertEqual((r["ko_umi"], r["ctrl_umi"], r["sparse"]), ("0", "0", "1"))

    def test_strong_tissue_signals_and_cell_states(self):
        rows = read("strong_pools")
        self.assertEqual(len(rows), 54)
        x = {(r["gene"], r["group"]): r for r in rows}
        self.assertEqual(len(x), len(rows))
        for r in rows:
            if r["gene"] in ("RAB7B", "HSPB6", "GPNMB"):
                self.assertEqual(r["sparse"], "1")
        self.assertEqual(x["RAB7B","MFOL"]["ko_positive"], "6")
        self.assertAlmostEqual(float(x["RAB7B","MFOL"]["ctrl_std"]),
                               float(x["RAB7B","MFOL"]["ko_std"]), delta=.25)
        for group, sign in (("MFOL", 1), ("MOL", -1), ("astro", -1), ("OPC", 1)):
            cell = x["SETD7",group]
            self.assertGreater(sign*(float(cell["ko_std"])-float(cell["ctrl_std"])),0)
        for r in read("strong_composition"):
            self.assertAlmostEqual(float(r["ko_retained"])-float(r["ctrl_retained"]),
                                   float(r["within"])+float(r["composition"]), delta=3e-6)
        strict = {r["gene"]:r for r in read("strong_context")}
        self.assertEqual({g for g,v in strict.items() if v["stable_five"]=="1"},
                         {"ARC","HSPB6","GPNMB","RAB7B","SETD7"})
        for context in ("ctx", "hip", "nestin", "null"):
            self.assertEqual(strict["SIRT5"][context+"_direction"], "-1")
        paired = {r["region"]:r for r in read("transfer") if r["gene"]=="SETD7"}
        self.assertEqual(paired["COR"]["closer_all"],"1")
        self.assertLess(float(paired["HIP"]["distance_gain"]),0)

    def test_transfer(self):
        old = {(r["gene"], r["region"]): r for r in read("../pioglitazone_20261215/transfer")}
        rows = read("transfer")
        self.assertEqual(len(rows), 146)
        overlap = 0
        for r in rows:
            baseline, effect, drift = map(float, [r["baseline"], r["drug_shift"], r["reference_shift"]])
            self.assertAlmostEqual(abs(baseline)-abs(baseline+effect), float(r["distance_gain"]), delta=3e-6)
            self.assertAlmostEqual(effect-drift, float(r["interaction"]), delta=2e-6)
            prior = old.get((r["gene"], r["region"]))
            if prior:
                overlap += 1
                for field in ("baseline", "drug_shift", "reference_shift", "distance_gain", "interaction", "residual"):
                    self.assertEqual(r[field], prior[field])
        self.assertEqual(overlap, 74)
        for region, aligned in (("COR", 0), ("HIP", 1)):
            markers = [r for r in rows if r["region"]==region and r["gene"] in MYELIN]
            self.assertEqual(sum(float(r["drug_shift"]) > 0 for r in markers), 6)
            self.assertEqual(sum(float(r["distance_gain"]) > 0 for r in markers), 3)
            self.assertEqual(sum(r["aligned_all"] == "1" for r in markers), aligned)

    def test_reference_noise_and_missingness(self):
        r = {x["gene"]: x for x in read("reference")}
        self.assertEqual((len(r),sum(int(x["usable"]) for x in r.values())),(73,68))
        self.assertEqual((r["NPTX2"]["below_0_15"],r["NPTX2"]["below_floor"]),("135","29"))
        self.assertEqual(r["PVALB"]["pioglitazone_shift"],"NA")


if __name__ == "__main__":
    unittest.main(verbosity=2)
