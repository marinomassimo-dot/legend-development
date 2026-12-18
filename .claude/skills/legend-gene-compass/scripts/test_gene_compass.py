import io
import tempfile
import unittest
from gene_compass import compare, main, INPUT


class CompassTest(unittest.TestCase):
    def test_silencing_reference(self):
        r = compare(-2, 5, 3, 3, 3)
        self.assertEqual((r['treated_gap'], r['interaction'], r['distance_gain']), (0, 2, 0))

    def test_overshoot(self):
        r = compare(-1, 3, 3, 2, 5)
        self.assertEqual((r['distance_gain'], r['crosses']), (-1, 1))

    def test_high_marker_and_opposite_baseline(self):
        self.assertEqual(compare(1, 1, 1, 2, 1.5)['distance_gain'], .5)
        self.assertFalse(compare(1, 2, 2, 1, 2)['concordant'])

    def test_bad_values_and_duplicate_genes(self):
        with self.assertRaises(ValueError):
            compare(1, 1, float('nan'), 2, 1)
        with tempfile.NamedTemporaryFile(mode='w+') as f:
            f.write('\t'.join(INPUT)+'\n'+('X\t1\t1\t1\t1\t1\n'*2))
            f.flush()
            with self.assertRaises(ValueError):
                main(f.name, io.StringIO())



class DirectionTest(unittest.TestCase):
    def run_reader(self, *args):
        import csv
        import direction
        buf = io.StringIO()
        direction.main(list(args), buf)
        return list(csv.DictReader(io.StringIO(buf.getvalue()), delimiter="\t"))

    def test_strata(self):
        import direction
        self.assertEqual([direction.directions(c)["NPTX2"] for c in direction.CONTEXTS],
                         [1, 1, 1, -1, 0])
        for context in direction.CONTEXTS:
            rows = direction.report(context)
            self.assertEqual(len(set(x["gene"] for x in rows)), 107)
            self.assertEqual([x["severity"] for x in rows],
                             sorted([x["severity"] for x in rows], reverse=True))
            for r in rows:
                if r["severity"]:
                    self.assertIn(r["role"], ("damage_marker", "harm_hypothesis"))
                    self.assertEqual(r["direction"], -1)
                if r["role"] == "protect_hypothesis":
                    self.assertEqual((r["severity"], r["direction"]), (0, 1))

    def test_protection_not_portable_across_deletions(self):
        for c in ("nestin", "null"):
            row, = self.run_reader("--context", c, "--genes", "NPTX2")
            self.assertEqual(row["role"], "unresolved")

    def test_risk_survives_endpoint_filter(self):
        for goal, gene, true_goal in [("development", "NPTX2", "seizures"),
                                       ("development", "NPY", "seizures"),
                                       ("seizures", "SLC2A4", "development")]:
            row, = self.run_reader("--context", "ctx", "--pioglitazone",
                                   "--endpoint", goal, "--genes", gene)
            self.assertEqual(row["endpoint"], true_goal)
            self.assertIn("check_loss_of_compensation", row["assessment"])
            self.assertIn("no_benefit_direction", row["assessment"])
            self.assertEqual(row["model"], "Ndufs4_transfer")

    def test_mismatch_and_possible_compensation(self):
        import direction
        for anchor, wt, ko, post in [(1, 2, 1, 0), (-1, 2, 3, 1)]:
            flags = direction.interpretation("protect_hypothesis", 1, anchor,
                                             compare(anchor, wt, wt, ko, post))
            self.assertIn("check_loss_of_compensation", flags)
            self.assertIn("no_transfer", flags)
            self.assertNotIn("closer", flags)

    def test_rounding_and_unknown_replication(self):
        import direction
        r = compare(-1, 4, 4, 3.9, 4.1)
        self.assertEqual(r["distance_gain"], 0)
        flags = direction.interpretation("harm_hypothesis", -1, -1, r)
        for word in ("crosses_reference", "unchanged_distance", "aggregate_only"):
            self.assertIn(word, flags)

    def test_mixed_report_schema_and_complete_export(self):
        import direction
        for context in direction.CONTEXTS:
            flags = ["--pioglitazone"] if context in ("ctx", "hip") else []
            rows = self.run_reader("--context", context, *flags)
            self.assertEqual(len({r["gene"] for r in rows}),107)
            self.assertTrue(all(None not in r and "caution" not in r for r in rows))
            self.assertTrue(any("sparse_cell_source" in r["assessment"] for r in rows))
            for goal in ("seizures","development"):
                for r in self.run_reader("--context", context, *flags, "--endpoint", goal):
                    self.assertEqual(set(r), set(rows[0]))
                    self.assertNotIn(None, r.values())

    def test_strong_tissue_hits_do_not_get_functional_credit(self):
        rows = self.run_reader("--context", "ctx", "--endpoint", "seizures",
                               "--pioglitazone", "--genes", "HSPB6", "SETD7", "RAB7B", "GPNMB")
        flags = {r["gene"]: r["assessment"].split("|") for r in rows}
        self.assertIn("check_composition_and_possible_adaptation", flags["RAB7B"])
        self.assertIn("opposing_cell_states", flags["SETD7"])
        self.assertIn("check_loss_of_compensation", flags["HSPB6"])
        self.assertIn("sparse_cell_source", flags["GPNMB"])
        for r in rows:
            self.assertEqual(r["severity"], "0")
            self.assertIn("no_benefit_direction", flags[r["gene"]])
            self.assertNotIn("function_required", flags[r["gene"]])

    def test_control_blocks_false_rescue(self):
        rows = self.run_reader("--context", "ctx", "--four-ap", "--genes", "Arc", "Egr1", "Nptx2")
        self.assertEqual(len(rows), 3)
        for r in rows:
            self.assertGreater(float(r["drug_shift"]), 1)
            self.assertIn("reject_functional_rescue", r["assessment"])
            self.assertEqual(r["distance_gain"], "NA")

    def test_unknown_and_missing(self):
        rows = self.run_reader("--context", "ctx", "--genes", "EXAMPLE", "WWOX", "KCNC2")
        self.assertEqual({r["assessment"] for r in rows},
                         {"no_anchor", "verify_protein", "unstable_low_or_small"})
        self.assertEqual({r["severity"] for r in rows}, {"0"})

    def test_only_effects(self):
        with tempfile.NamedTemporaryFile(mode="w+") as f:
            f.write("gene\tdrug_shift\nARC\t1\nNPTX2\t-0.8\n")
            f.flush()
            rows = self.run_reader("--context", "ctx", "--model", "reference", "--shifts", f.name)
            self.assertTrue(all(r["baseline"] == "NA" and "no_baseline" in r["assessment"] for r in rows))
            self.assertTrue(any("check_loss_of_compensation" in r["assessment"] for r in rows))
            f.write("arc\t3\n")
            f.flush()
            with self.assertRaises(ValueError):
                self.run_reader("--context", "ctx", "--model", "reference", "--shifts", f.name)

    def test_aggregate_input(self):
        with tempfile.NamedTemporaryFile(mode="w+") as f:
            f.write("\t".join(INPUT) + "\nARC\t-1\t5\t5\t4.999999\t5\n")
            f.flush()
            row, = self.run_reader("--context", "ctx", "--model", "wwox", "--means", f.name)
            self.assertIn("aggregate_only", row["assessment"])
            self.assertIn("function_required", row["assessment"])
            f.write("GAMT\t-1\t5\t5\t3\tnan\n")
            f.flush()
            with self.assertRaises(ValueError):
                self.run_reader("--context", "ctx", "--model", "wwox", "--means", f.name)


class MatchingTest(unittest.TestCase):
    def setUp(self):
        import argparse
        import matched_controls as mc
        from pathlib import Path
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        parser = argparse.ArgumentParser()
        mc.add_options(parser)
        self.opt = parser.parse_args([])
        self.opt.background = self.tsv("controls", INPUT[:1]+INPUT[2:], [
            ("B", 5, 5, 4, 4.5),  # tie in both metrics
            ("A", 5, 5.4, 4, 4.6),  # closer, largely due to shared response
            ("C", 5, 5, 4, 3.9),
            ("LARGE", 5, 5, 2, 5), ("RARE", 1, 1, 0, 1),
            ("OPPOSITE", 5, 5, 6, 5), ("SMALL", 5, 5, 4.95, 5),
            ("NPTX2", 5, 5, 4, 4.5), ("Arc", 5, 5, 4, 4.5)])
        self.path = self.tsv("targets", INPUT, [("ARC", -1, 5, 5, 4, 4.5)])

    def tsv(self, name, header, rows):
        import csv
        path = self.root/name
        with path.open("w") as f:
            writer = csv.writer(f, delimiter="\t")
            writer.writerow(header)
            writer.writerows(rows)
        return path

    def result(self):
        import gene_compass as gc
        return gc.controls(self.opt, gc.means(self.path), {"ARC": -1, "NPTX2": 1})["ARC"]

    def test_primary_is_bounded_even_when_more_neighbors_are_requested(self):
        r = self.result()
        self.assertEqual((r["bounded_n"], r["nearest_n"], r["nearest_within_n"]), (3, 5, 3))
        self.assertEqual((r["bounded_closer_n"], r["bounded_gain_ge"], r["bounded_joint_ge"]), (2, 2, 1))
        self.assertEqual((r["match_status"],r["match_mode"]), ("sparse_controls","same_baseline"))
        self.assertEqual(r["bounded_gain_excess"], 0)
        self.opt.neighbors = 1
        self.opt.min_controls = 3
        self.assertEqual(self.result()["nearest_n"],1)
        self.assertEqual(self.result()["bounded_n"],3)
        self.assertEqual(self.result()["match_status"],"matched")

    def test_disjoint_selection_freezes_denominator_and_exposes_regression(self):
        self.opt.background = self.tsv("controls", INPUT[:1]+INPUT[2:],
                                       [("B", 4, 5, 5, 4), ("A", 5, 5, 4, 4.5)])
        self.opt.selection = self.tsv("selection", ("gene", "reference_vehicle", "mutant_vehicle"),
                                      [("B", 5, 4), ("A", 8, 7), ("ARC", 5, 4)])
        r = self.result()
        self.assertEqual((r["bounded_n"], r["bounded_confirmed_n"],r["match_mode"]), (1,0,"separate_baseline"))
        self.path = self.tsv("targets", INPUT, [("ARC", -1, 5, 5, 4.9, 5)])
        self.assertEqual(self.result()["match_status"],"baseline_not_confirmed")

    def test_upregulated_target_and_no_close_controls(self):
        import gene_compass as gc
        self.path = self.tsv("targets", INPUT, [("UP", 1, 5, 5, 6, 5.5)])
        r = gc.controls(self.opt, gc.means(self.path))["UP"]
        self.assertEqual((r["bounded_n"],r["target_oriented"],r["bounded_joint_ge"]), (1,.5,1))
        self.path = self.tsv("targets", INPUT, [("UP", 1, 8, 8, 9, 8.5)])
        r = gc.controls(self.opt, gc.means(self.path))["UP"]
        self.assertEqual((r["match_status"],r["bounded_n"],r["bounded_joint_ge"]),("no_close_controls",0,"NA"))
        self.assertEqual(r["nearest_n"],1)

    def test_direction_preserves_veto_and_excludes_all_anchors(self):
        import csv
        import direction
        buf = io.StringIO()
        direction.main(["--context","ctx","--model","transfer","--means",str(self.path),
                        "--function","adverse","--background",str(self.opt.background),
                        "--pairs-out",str(self.root/"audit")],buf)
        row = next(csv.DictReader(io.StringIO(buf.getvalue()), delimiter="\t"))
        self.assertTrue(row["assessment"].startswith("reject_functional_rescue"))
        self.assertEqual(row["bounded_n"],"3")
        with (self.root/"audit").open() as f:
            ids = [r["control"] for r in csv.DictReader(f, delimiter="\t")]
        self.assertEqual(ids[:3],["A","B","C"])
        self.assertNotIn("NPTX2",ids)

    def test_projection_never_imputes_rescue(self):
        import csv
        import direction
        shifts = self.tsv("shifts",("gene","drug_shift"),[("NPTX2",-.8)])
        bg = self.tsv("peers",("gene","drug_shift"),[("B",-.9)])
        select = self.tsv("start",("gene","reference_vehicle","mutant_vehicle"),[("NPTX2",2,3),("B",2,3)])
        args = ["--context","ctx","--model","reference","--shifts",str(shifts),"--background",str(bg)]
        with self.assertRaises(ValueError):
            direction.main(args,io.StringIO())
        buf = io.StringIO()
        direction.main(args+["--selection",str(select)],buf)
        row = next(csv.DictReader(io.StringIO(buf.getvalue()), delimiter="\t"))
        self.assertEqual((row["match_mode"],row["bounded_oriented_ge"]),("projection","1"))
        self.assertIn("check_loss_of_compensation",row["assessment"])
        for k in ("bounded_joint_ge","target_gain","interaction","distance_gain","bounded_closer_n"):
            self.assertEqual(row[k],"NA")

    def test_complete_matrix_uses_implicit_universe_and_reports_missing_genes(self):
        import csv
        import direction
        buf = io.StringIO()
        direction.main(["--matrix",str(self.opt.background),"--model","transfer","--context","ctx"],buf)
        rows = {r["gene"]: r for r in csv.DictReader(io.StringIO(buf.getvalue()), delimiter="\t")}
        self.assertEqual(len(rows),107)
        self.assertEqual(rows["ARC"]["bounded_n"],"3")
        self.assertEqual(rows["NPTX2"]["match_status"],"discordant_or_small_baseline")
        self.assertEqual(rows["SLC16A7"]["match_status"],"no_exposure_data")

    def test_projection_with_independent_baseline_and_empty_audit(self):
        import csv
        import direction
        matrix = self.tsv("matrix",("gene","drug_shift"),[("ARC",1),("B",.9)])
        select = self.tsv("start",("gene","reference_vehicle","mutant_vehicle"),[("ARC",3,2),("B",2,3)])
        buf = io.StringIO()
        args = ["--shift-matrix",str(matrix),"--context","ctx","--model","reference","--genes","ARC",
                "--selection",str(select),"--pairs-out",str(self.root/"audit")]
        direction.main(args,buf)
        row = next(csv.DictReader(io.StringIO(buf.getvalue()), delimiter="\t"))
        self.assertEqual(row["match_status"],"no_close_controls")
        self.assertEqual(len((self.root/"audit").read_text().splitlines()),1)
        with self.assertRaises(FileExistsError):
            direction.main(args,io.StringIO())

    def test_validation(self):
        self.opt.gap_window = float("nan")
        with self.assertRaises(ValueError):
            self.result()
        self.opt.gap_window = .15
        self.opt.selection = self.tsv("selection",("gene","reference_vehicle","mutant_vehicle"),[("ARC",5,4)])
        with self.assertRaises(ValueError):
            self.result()
        self.opt.selection = None
        for rows in [[("A",1,2,3,4),("a",1,2,3,4)],[("A",1,2,3,"inf")]]:
            self.opt.background = self.tsv("controls",INPUT[:1]+INPUT[2:],rows)
            with self.assertRaises(ValueError):
                self.result()

    def test_mismatch_unanchored_and_no_background(self):
        import gene_compass as gc
        self.path = self.tsv("targets",INPUT,[("ARC",1,5,5,4,4.5),("U",0,5,5,4,4.5),
                                                 ("S",-1,5,5,5.1,5)])
        rows=gc.controls(self.opt,gc.means(self.path),{"ARC":-1,"U":0,"S":-1})
        self.assertEqual([x["match_status"] for x in rows.values()],
                         ["anchor_mismatch","no_stable_anchor","discordant_or_small_baseline"])
        buf = io.StringIO()
        main(self.path,buf)
        self.assertIn("needs_background",buf.getvalue())


class StabilityTest(unittest.TestCase):
    def setUp(self):
        from pathlib import Path
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def put(self, name, data):
        file = self.root/name
        file.write_text(data)
        return str(file)

    def check(self, table, designs, model="reference", extras=()):
        import stability
        import csv
        args = ["--model",model,"--context","ctx","--units",self.put("units",table)]
        for i, d in enumerate(designs):
            args += ["--design",self.put(str(i),"sample\tunit\tarm\n"+d)]
        if model=="reference":
            args += ["--selection",self.put("selection","gene\treference_vehicle\tmutant_vehicle\n"
                     "ARC\t4\t3\nX\t4\t3\nNPTX2\t4\t5\nEGR1\t4\t3\n")]
        buf = io.StringIO()
        stability.main(args+["--genes","ARC","EGR1","NPTX2",*extras],stream=buf)
        return {r['gene']:r for r in csv.DictReader(buf.getvalue().splitlines(),delimiter="\t")}

    def test_replica_and_alternate_reference(self):
        refs = ["a\tu\treference_vehicle\nb\tv\treference_vehicle\n",
                "c\tw\treference_vehicle\nd\tx\treference_vehicle\n"]
        treatments = "e\tu\treference_drug\nf\tv\treference_drug\n"
        m = ("gene\ta\tb\tc\td\te\tf\nARC\t2\t4\t5\t5\t3\t5\n"
             "X\t2\t4\t5\t5\t4\t6\nNPTX2\t3\t3\t3\t3\t2\t2\n")
        rows=self.check(m,[s+treatments for s in refs])
        a=rows["ARC"]
        self.assertIn("reference_sensitive_drug_shift",a["stability_alerts"])
        self.assertEqual((a["reference_drug_shift_min"],a["reference_drug_shift_max"]),("-1.0","1.0"))
        self.assertEqual(a["sensitivity_excess_max"],"-1.0")
        self.assertEqual(a["computed_omissions"],"6")  # two paired, four independent
        self.assertEqual(a["distance_gain"],"NA")
        self.assertEqual(a["match_status"],"sparse_controls")
        self.assertEqual(rows["EGR1"]["stability_alerts"],"no_exposure_data")
        self.assertIn("check_loss_of_compensation",rows["NPTX2"]["assessment"])

    def test_leave_one_gain_no_local_peer(self):
        design="".join(f"{i}\t{i}\t{a}\n" for i,a in enumerate(
            ("reference_vehicle","reference_drug","mutant_vehicle","mutant_drug")*2))
        d=self.check("gene\t0\t1\t2\t3\t4\t5\t6\t7\nARC\t5\t5\t4\t5\t5\t5\t4\t7\n",
                     [design],"transfer",["--function","adverse"])["ARC"]
        self.assertEqual(d["sensitivity_distance_gain_min"],"-1.0")
        self.assertIn("unit_sensitive_distance_gain",d["stability_alerts"])
        self.assertIn("no_local_comparison",d["stability_alerts"])
        self.assertIn("reject_functional_rescue",d["assessment"])
        self.assertEqual(d["sensitivity_excess_min"],"NA")

    def test_support_uses_untreated_units_not_arm_mean(self):
        table = "gene\ta\tb\tc\td\te\tf\nARC\t4\t0\t0\t0\t0\t0\n"
        mapping = "".join(f"{s}\t{s}\treference_vehicle\n" for s in "abc")
        mapping += "".join(f"{s}\t{s}\treference_drug\n" for s in "def")
        row = self.check(table, [mapping], extras=["--detection-floor","1"])["ARC"]
        self.assertEqual(row["sparse_vehicle_arms"], "1/reference_vehicle")
        self.assertIn("1/reference_drug=0/3", row["detection_by_arm"])
        self.assertIn("sparse_vehicle", row["stability_alerts"])
        with self.assertRaises(ValueError):
            self.check(table, [mapping], extras=["--detection-floor","nan"])

    def test_detected_half_and_alternate_reference(self):
        import stability
        arms=[{"reference_vehicle":[0,1],"reference_drug":[2,3]},
              {"reference_vehicle":[1,4,5],"reference_drug":[2,3]}]
        row=stability.detection([1,0,0,0,1,0],arms,1)
        self.assertEqual(row["sparse_vehicle_arms"], "2/reference_vehicle")
        self.assertIn("1/reference_vehicle=1/2", row["detection_by_arm"])

    def test_capacity_is_blind_to_drug_response(self):
        import stability
        data = {g:dict(direction=-1, measured=True, baseline=None, match_status="matched")
                for g in "ABCDE"}
        def check(missing=()):
            return stability.route_capacity("ABC","DE",data,missing)
        self.assertEqual(check()["capacity"], 1)
        self.assertEqual(check(["synapse"])["capacity"], 0)
        data["A"]["match_status"]="sparse_controls"
        data["D"]["baseline"]=.26
        self.assertEqual(check()["capacity"], 1)
        data["B"]["match_status"]="no_close_controls"
        self.assertEqual(check()["capacity"], 0)
        self.assertEqual(check()["with_guards"], 1)
        data["E"]["measured"]=False
        self.assertEqual(check()["measurable"], 0)
        self.assertIn("E/unmeasured",check()["limitations"])
        with self.assertRaises(ValueError):
            stability.route_capacity("ABC","AC",data,[])

    def test_guard_warning_kept_after_apparent_normalization(self):
        import stability
        self.assertEqual(stability.guard_drop(1.,-.9,.25,.15), "fall_toward_reference")
        self.assertEqual(stability.guard_drop(.25,-.6,.25,.15), "fall_beyond_reference_band")
        self.assertEqual(stability.guard_drop(.05,-.2,.25,.15), "fall_without_clear_excess")
        self.assertEqual(stability.guard_drop(None,-.9,.25,.15), "fall_no_disease_comparison")
        self.assertEqual(stability.guard_drop(1.,-.15,.25,.15), "no_large_fall")
        with self.assertRaises(ValueError):
            stability.guard_drop(float("nan"),-.9,.25,.15)
        labels = [str(n) for n in range(8)]
        design = "".join(f"{n}\tu{n}\t{INPUT[2+n//2]}\n" for n in range(8))
        table = "gene\t"+"\t".join(labels)+"\nNPTX2\t1\t1\t1\t1\t2\t2\t1\t1\n"
        result = self.check(table,[design],"transfer",["--guard-band","0.15"])["NPTX2"]
        self.assertEqual(result["guard_primary"],"fall_toward_reference")
        self.assertEqual(result["reference_fall_any"],"0")
        self.assertIn("check_loss_of_compensation",result["assessment"])

    def test_singleton_is_incomplete(self):
        d=self.check("gene\ta\tb\nARC\t4\t5\n",
                     ["a\tu\treference_vehicle\nb\tv\treference_drug\n"])["ARC"]
        self.assertEqual(d["computed_omissions"],"0")
        self.assertEqual(d["unavailable_omissions"],"2")
        self.assertIn("incomplete_omissions",d["stability_alerts"])

    def test_same_sign_changes_both_decisions(self):
        refs = ["a\tu\treference_vehicle\nb\tv\treference_vehicle\n",
                "c\tw\treference_vehicle\nd\tx\treference_vehicle\n"]
        treatments = "e\ty\treference_drug\nf\tz\treference_drug\n"
        m = ("gene\ta\tb\tc\td\te\tf\nARC\t2\t2\t1.7\t1.7\t2.1\t2.1\n"
             "X\t2\t2\t2\t2\t2.2\t2.2\nEGR1\t2\t2\t2\t2\t2.3\t2.3\n")
        a = self.check(m,[s+treatments for s in refs],extras=[
            "--shift-threshold","0.25","--peer-fraction","0.10"])["ARC"]
        self.assertIn("reference_sensitive_shift_cut",a["stability_alerts"])
        self.assertIn("reference_sensitive_peer_cut",a["stability_alerts"])
        self.assertNotIn("reference_sensitive_drug_shift",a["stability_alerts"])
        self.assertEqual(a["reference_ge_fraction_max"],"1.0")
        self.assertEqual(a["reference_ge_fraction_min"],"0.0")
        self.assertEqual(a["bounded_n"],"1")
        self.assertEqual(a["match_status"],"sparse_controls")

    def test_missing_and_invalid_thresholds(self):
        d="a\tu\treference_vehicle\nb\tv\treference_drug\n"
        for k,v in [("--peer-fraction","nan"),("--peer-fraction","1.1"),
                    ("--shift-threshold","-1"),("--shift-threshold","inf")]:
            with self.assertRaises(ValueError):
                self.check("gene\ta\tb\nARC\t4\t5\n",[d],extras=[k,v])
        r=self.check("gene\ta\tb\nARC\t4\t5\n",[d])["ARC"]
        self.assertEqual(r["reference_shift_cut_max"],"NA")
        self.assertEqual(r["reference_peer_cut_min"],"NA")

    def test_bad_designs(self):
        a="a\tu\treference_vehicle\nb\tv\treference_drug\n"
        for cases in ([a,a],[a,a.replace("b\t","x\t")],[a,a.replace("b\tv","b\tw")],
                      [a+"x\tu\treference_vehicle\n"],[a+"a\tw\treference_drug\n"],
                      [a+"c\tu\n"],[a.replace("a\t","z\t")]):
            with self.subTest(case=cases), self.assertRaises(ValueError):
                self.check("gene\ta\tb\nARC\t4\t5\n",cases)


class PreflightTests(unittest.TestCase):
    def setUp(self):
        import matched_controls as mc
        from types import SimpleNamespace
        self.opt = SimpleNamespace(level_window=.5, gap_window=.15, min_controls=2, min_gap=.25)
        self.panel = {"X": -1, "Y": 1, "Z": 0, "Q": -1}
        self.base = dict(X=mc.Baseline(5, -1), Y=mc.Baseline(5, -1), Z=mc.Baseline(5, -1),
                         A=mc.Baseline(5.5, -.85), B=mc.Baseline(5, -1.30),
                         C=mc.Baseline(7, -1), D=mc.Baseline(5, 1))

    def test_radius_excludes_full_panel_and_opposite(self):
        import preflight
        r = preflight.overlap("X", self.panel, self.base, self.opt)
        self.assertEqual((r["eligible"],r["level_only"],r["gap_only"],r["bounded"]), (3,2,2,1))
        self.assertAlmostEqual(r["radius_at_minimum"], 2)
        self.assertEqual(r["match_status"], "sparse_controls")
        self.opt.min_controls = 4
        self.assertEqual(preflight.overlap("X", self.panel, self.base, self.opt)["radius_at_minimum"], "NA")

    def test_opportunity_is_not_an_effect(self):
        import preflight
        for g, flag in [("Z","no_stable_anchor"),("Q","unmeasured"),("Y","discordant_or_small_baseline")]:
            self.assertEqual(preflight.overlap(g, self.panel, self.base, self.opt)["match_status"], flag)
        self.opt.gap_window = 0
        with self.assertRaises(ValueError):
            preflight.overlap("X", self.panel, self.base, self.opt)

    def test_cli_is_baseline_only(self):
        import preflight
        with tempfile.NamedTemporaryFile(mode="w") as f:
            f.write("gene\treference_vehicle\tmutant_vehicle\nARC\t4\t3\nOTHER\t4\t3\n")
            f.flush()
            stream = io.StringIO()
            preflight.main(["--selection",f.name,"--context","ctx","--genes","ARC","EGR1"], stream)
            self.assertIn("sparse_controls", stream.getvalue())
            self.assertIn("unmeasured", stream.getvalue())


class MarkerTests(unittest.TestCase):
    def fixture(self, mode, data, design, extra=None):
        import csv
        import marker_axes
        with tempfile.TemporaryDirectory() as d:
            units = d+"/counts.tsv"
            arms = d+"/design.tsv"
            with open(units,"w") as f:
                f.write(data)
            with open(arms,"w") as f:
                f.write("sample\tunit\tarm\n"+design)
            out=io.StringIO()
            args=["--units",units,"--design",arms,"--mode",mode]
            marker_axes.main(args+(extra or ["--target","M","--lineage","L","--state","S"]),out)
            out.seek(0)
            return list(csv.DictReader(out,delimiter="\t"))

    def test_axis_is_not_a_correction(self):
        data="gene\ta\tb\tc\td\nM\t3\t5\t5\t7\nL\t1\t3\t3\t5\nS\t1\t1\t1\t1\n"
        design=("a\t1\treference_vehicle\nb\t2\treference_vehicle\n"
                "c\t1\treference_drug\nd\t2\treference_drug\n")
        rows=self.fixture("reference",data,design)
        self.assertEqual([float(r['drug_shift']) for r in rows],[2,0,2])
        self.assertEqual(rows[1]["valid_omissions"],"2")
        self.assertEqual(float(rows[0]["drug_shift_hi"]),2)

    def test_axis_incomplete_and_singletons(self):
        data="gene\ta\tb\nM\t4\t3\nL\t2\t1\n"
        design="a\t1\treference_vehicle\nb\t2\tmutant_vehicle\n"
        rows=self.fixture("baseline",data,design)
        self.assertEqual(float(rows[0]["baseline"]),-1)
        self.assertEqual(rows[0]["status"],"incomplete_omissions")
        self.assertEqual(rows[2]["status"],"low_axis_coverage")
        partial=self.fixture("baseline",data,design,["--target","M","X","--lineage","L","--state","S"])
        self.assertTrue(all(r["status"]=="incomplete_target" for r in partial))

    def test_axis_four_arms(self):
        data="gene\ta\tb\tc\td\nM\t6\t5\t4\t5\nL\t2\t2\t2\t2\nS\t4\t3\t2\t3\n"
        design="".join(f"{c}\t{c}\t{a}\n" for c,a in zip("abcd",INPUT[2:]))
        rows=self.fixture("four",data,design)
        self.assertEqual(float(rows[0]["distance_gain"]),1)
        self.assertEqual(float(rows[1]["interaction"]),2)
        self.assertEqual(float(rows[2]["distance_gain"]),0)

    def test_coordinated_paired_and_gene_omissions(self):
        import marker_axes as ma
        sets = ma.panels(["X"], ["A", "B"], ["C", "D"])
        columns = {s:i for i,s in enumerate("abcd")}
        rows = [(s,s.lower(),a) for a,items in zip(ma.TWO, ["ab","cd"]) for s in items]
        rows = [(s,str(i % 2),a) for i,(s,u,a) in enumerate(rows)]
        data = {"A":[0,0,1,1], "B":[0,0,1,1], "C":[0,0,1,3], "D":[0,0,1,1]}
        raw,relative = ma.coordinated(data,columns,rows,"reference",sets)
        self.assertEqual(raw["valid_configurations"],9)
        self.assertEqual(relative["valid_configurations"],27)
        self.assertEqual((raw["drug_shift"],relative["drug_shift"]), (1.5,.5))
        self.assertEqual((relative["drug_shift_lo"],relative["drug_shift_hi"]), (0,2))
        del data["B"]
        raw,relative = ma.coordinated(data,columns,rows,"reference",sets)
        self.assertEqual(raw["status"],"observed")
        self.assertEqual(relative["status"],"incomplete_markers")
        self.assertNotIn("drug_shift", relative)

    def test_coordinated_interaction_checks_every_gene_and_unit(self):
        import marker_axes as ma
        sets = ma.panels(["X"], ["A", "B"], ["C", "D"])
        columns = {str(i):i for i in range(8)}
        rows = [(s,s,ma.FOUR[i//2]) for s,i in columns.items()]
        data = {"A":[1]*8, "B":[1]*8,"C":[5,5,5,5,3,3,4,4],"D":[5,5,5,5,3,3,4,4]}
        _,r = ma.coordinated(data,columns,rows,"four",sets)
        self.assertEqual((r["baseline"],r["distance_gain_lo"],r["interaction_hi"]), (-2,1,1))
        self.assertEqual(r["valid_configurations"],81)
        _,r = ma.coordinated(data,columns,rows[1:],"four",sets)
        self.assertEqual(r["status"],"incomplete_omissions")
        self.assertEqual(r["invalid_configurations"],9)

    def test_axis_collision(self):
        import marker_axes
        for lists in [(["g"],["h"],["G"]),(["x","X"],["h"],["g"]),([],["h"],["g"])]:
            with self.assertRaises(ValueError):
                marker_axes.panels(*lists)


if __name__ == '__main__':
    unittest.main(verbosity=2)
