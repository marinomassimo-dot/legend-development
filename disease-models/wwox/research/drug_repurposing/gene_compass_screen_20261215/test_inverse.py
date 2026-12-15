"""Audit the frozen results without NumPy, network or GEO caches."""
import csv
from pathlib import Path
from statistics import median
import unittest

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE/name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def num(r, *keys):
    return [float(r[k]) for k in keys]


class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = read("screen.tsv")
        cls.effects = {r["compound"]:r for r in read("effects.tsv")}
        cls.screen = {(r["compound"],r["route"]):r for r in cls.rows}
        cls.controls = read("vehicles.tsv")

    def test_denominators(self):
        self.assertEqual(len(self.rows),654)
        self.assertEqual(len(self.screen),654)
        self.assertEqual(len(self.controls),27)
        self.assertEqual(len({r["gsm"] for r in self.controls}),9)
        self.assertEqual(len(self.effects),218)
        self.assertEqual(len({r["gsm"] for r in self.effects.values()}),218)
        self.assertEqual(sum(r["block_n"]!="0" for r in self.rows),174*3)
        self.assertEqual((HERE/"all_218.md").read_text().count("https://www.ncbi.nlm.nih.gov/geo/"),218)
        self.assertEqual(sum(r["robust"]=="1" or r["robust_core"]=="1" for r in self.rows),0)

    def test_same_reference_and_panel_as_before(self):
        previous=read("../arc_egr1_screen_20261214/profiles.tsv")
        self.assertEqual(len(previous),218)
        for p in previous:
            n=p["compound"]
            self.assertEqual(self.effects[n]["gsm"],p["gsm"])
            self.assertEqual(float(p["nominal_uM"]),float(self.effects[n]["nominal_uM"]))
            for g in ("ARC","EGR1","NPTX2"):
                self.assertAlmostEqual(float(self.effects[n][g]),float(p[g]),delta=1.1e-6)
            for k in ["glycolysis","respiration","synapse","other_IEG","ISR","heat"]:
                self.assertAlmostEqual(float(p[k]),float(self.screen[n,"inhibition"][k]),delta=1.1e-6)

    def test_coverage(self):
        data = {r["gene"]:r for r in read("coverage.tsv") if r["compass"]=="1"}
        self.assertEqual(len(data),107)
        self.assertEqual(sum(r["usable"]=="1" for r in data.values()),100)
        self.assertEqual({g for g,r in data.items() if r["use"]=="guard"},{"NPY","NPTX2","HSPB6","SLC2A4"})
        self.assertEqual(data["KCNC2"]["direction"],"0")
        for g in ("GPNMB","MOG","MOBP","PVALB"):
            self.assertEqual((data[g]["usable"],data[g]["use"]),("0","audit"))

    def test_reconstruct_without_reader(self):
        cores={"inhibition":"KCNC1 SLC32A1 GAD1","axonal":"MYRF PLP1 MAG CNP MBP","plasticity":"ARC EGR1"}
        support={"inhibition":"ATP1A2 ARFGEF1","axonal":"CMTM5","plasticity":"SLC16A7 GAMT"}
        for r in self.rows:
            route=r["route"]
            x=self.effects[r["compound"]]
            v=num(x,*cores[route].split())
            w=num(x,*support[route].split())
            k=min(v) if route=="plasticity" else median(v)
            self.assertAlmostEqual(k,float(r["core_value"]),delta=1.1e-6)
            self.assertAlmostEqual(max(w),float(r["support_best"]),delta=1.1e-6)
            early=float(r["other_IEG"])
            valid=(k>=.25 and min(v)>=-.15 and (route!="plasticity" or k-early>=.15))
            self.assertEqual(int(valid),int(r["through_core"]))
            safe=(min(num(x,"NPTX2","SLC2A4","NPY","HSPB6"))>=-.15
                  and min(num(r,"synapse","respiration","glycolysis"))>=-.15
                  and -.25<=early<=.5 and max(num(x,"ARC","EGR1"))>=-.25
                  and max(num(r,"heat","ISR"))<=.25)
            self.assertEqual(int(valid and safe),int(r["core_guarded"]))
            self.assertEqual(int(valid and safe and min(w)>=-.15 and max(w)>=.15),int(r["passes"]))

    def test_progression_and_stability(self):
        counts=[(r["route"],r["through_core"],r["through_support"],r["through_stress"]) for r in read("funnel.tsv") if r["unit"]=="drug"]
        self.assertEqual(counts,[("inhibition","5","3","0"),("axonal","39","3","0"),("plasticity","13","6","1")])
        r,=[r for r in self.rows if r["passes"]=="1"]
        self.assertEqual((r["compound"],r["ratio"],r["omit"],r["block"]),("Tadalafil","0","3","0"))
        self.assertEqual(self.screen["Finasteride","inhibition"]["fail"],"activity")
        self.assertEqual(self.screen["Letrozole","axonal"]["fail"],"support")
        self.assertEqual(sum(int(r["guards"]) for r in read("mechanisms.tsv")),12)
        self.assertFalse(any(int(r["guards_with_kcnc1"]) for r in read("mechanisms.tsv")))
        for r in read("followup.tsv"):
            if r["vehicle"]=="0":
                self.assertEqual(r["individual_n"],"9")
                self.assertEqual(r["omissions_pass"],self.screen[r["compound"],r["route"]]["omit"])
                self.assertLessEqual(int(r["individual_pass"]),1)

    def test_reference_noise_and_selection(self):
        self.assertEqual(len(read("matched.tsv")),654)
        for r in read("matched.tsv"):
            self.assertLessEqual(float(r["same_drug_ge"]),float(r["any_drug_ge"]))
        for r in self.controls:
            self.assertTrue({"compensation","physiology","activity","stress"}.intersection(r["fail"].split(",")))
        self.assertEqual(sum(r["noise_floor_pass"]=="1" for r in read("followup.tsv") if r["vehicle"]=="0"),1)

    def test_letrozole_alternative(self):
        extra=[r["gene"] for r in read("extra_genes.tsv") if r["include"]=="1"]
        self.assertEqual(len(extra),6)
        both=extra+"MBP MAG PLP1 CNP MYRF".split()
        a=self.effects["Letrozole"]
        b=self.effects["Anastrozole"]
        self.assertEqual(a["nominal_uM"],b["nominal_uM"])
        chosen={r["compound"]:r for r in read("focus.tsv") if r["route"]=="axonal" and r["method"]=="primary"}
        a,b=chosen["Letrozole"],chosen["Anastrozole"]
        self.assertEqual(a["block_id"],b["block_id"])
        self.assertTrue(all(float(a[g])>0 and float(a[g])>float(b[g]) for g in both))
        self.assertLess(float(a["CMTM5"]),0)
        x,=[r for r in read("glial_check.tsv") if r["compound"]=="Letrozole"]
        self.assertEqual((x["primary_rank"],x["additional_rank"]),("1","2"))
        self.assertEqual(x["primary_vehicle_within_range"],"0")

    def test_cell_assignment_sensitivity(self):
        l=read("lineage.tsv")
        self.assertEqual(len(l),180)
        for group,counts in [("MOL",[12,12,12]),("MFOL",[6,11,12])]:
            self.assertEqual([sum(r["group"]==group and r["omit"]==m and float(r["ctrl_std"])>float(r["ko_std"]) for r in l)
                              for m in ("none","Mag,Enpp6","Mag,Enpp6,Mog,Opalin")],counts)
        self.assertTrue(all(r["sparse"]=="1" for r in l if r["group"]=="MOL" and r["gene"]=="CMTM5"))


if __name__=="__main__":
    unittest.main(verbosity=2)
