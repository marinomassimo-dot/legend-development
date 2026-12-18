#!/usr/bin/env python3
"""Regressions for framework/scripts/hypothesis_package.py (the reader that carries physiological hypotheses to a consumer).

Pinned: rows are carried verbatim and none is lost; rivals, experiments and matrix columns are reached by literal
ids only; a link that needs interpretation is a committed row validated against real ids; a physiological
hypothesis is never a gene arc; a missing link or experiment is UNLINKED / NO_EXPERIMENT, not evidence against;
a CARRIED_IN_TEXT claim fails when the text it names is gone; the reader writes nothing.
"""
from __future__ import annotations

import copy
import hashlib
import sys
import csv
import tempfile
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hypothesis_package as hp  # noqa: E402


def _digest(root: Path) -> str:
    h = hashlib.sha256()
    for f in sorted(root.rglob("*")):
        if f.is_file():
            h.update(f.read_bytes())
    return h.hexdigest()


class Committed(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pkgs = hp.load_all()
        cls.phys = [p for p in cls.pkgs if p["role"] == "physiological_hypotheses"]

    def rec(self, inv):
        return hp.record_for(self.pkgs, inv)

    def test_a_passing_check_names_the_downstream_readers_of_the_registry(self):
        """2026-11-16: the HB1 package passed `check` and went red in five reader suites for 14 CI runs; the check now says which suites to run next (found by what they read, not from a list)."""
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(hp.main(["check"]), 0)
        out = buf.getvalue()
        self.assertIn("NEXT before the push", out)
        for suite in ("test_design_rows_he50.py", "test_stage_it47.py", "test_stage_it50.py"):
            self.assertIn(suite, out)

    def test_committed_links_validate(self):
        self.assertEqual(hp.validate_manifest(), [])
        self.assertEqual([e for p in self.pkgs for e in hp.validate(p)], [])

    def test_every_hypothesis_is_linked_and_verbatim(self):
        for p in self.phys:
            linked = {l["hyp_id"] for l in p["links"]}
            self.assertEqual(linked, set(p["hyps"]), "a hypothesis with no link row would be silently dropped")
        got = {h["hyp_id"]: h for i in ("INV-05", "INV-18") for h in self.rec(i)["hypotheses"]}
        for p in self.phys:
            for hid, row in p["hyps"].items():
                self.assertEqual(got[hid]["hypothesis"], row)

    def test_experiments_are_not_lost(self):
        # independent count: an experiment belongs to a hypothesis when its cell names the id as a whole word
        import re
        for p in self.phys:
            for hid in p["hyps"]:
                want = sorted(e for e, r in p["exps"].items() if re.search(rf"\b{hid}\b", r["hypothesis"]))
                inv = next(l["inv_id"] for l in p["links"] if l["hyp_id"] == hid)
                h = next(x for x in self.rec(inv)["hypotheses"] if x["hyp_id"] == hid)
                self.assertEqual(sorted(e["row"]["exp_id"] for e in h["experiments"]), want)

    def test_physiological_without_gene_pair(self):
        for h in self.rec("INV-18")["hypotheses"]:
            self.assertIs(h["gene_arc"], False)
            self.assertEqual(h["kind"], "physiological_hypothesis")
            self.assertFalse([k for k in h if "hgnc" in k.lower() or k in ("gene_a", "gene_b", "relation")])
        mh1 = next(h for h in self.rec("INV-18")["hypotheses"] if h["hyp_id"] == "MH1")
        self.assertTrue({"A04", "A05", "A06"} <= {a["alt_id"] for a in mh1["alternatives"]})

    def test_ampa_nmda_keeps_rivals_and_matrix(self):
        bh2 = next(h for h in self.rec("INV-05")["hypotheses"] if h["hyp_id"] == "BH2")
        self.assertTrue({"AB04", "AB05"} <= {a["alt_id"] for a in bh2["alternatives"]})
        arms = {a["arm_id"] for e in bh2["experiments"] for a in e["arms"]}
        self.assertTrue({"M04", "M05", "M06"} <= arms)
        a = next(x for e in bh2["experiments"] for x in e["arms"] if x["arm_id"] == "M05")
        self.assertIn("INFERENZA", a["prediction_label"])  # the label that says no cell is a measured result survives

    def test_unresolved_rival_link_is_reported_not_guessed(self):
        # BH1 cites no alternative id in any cell; its rivals are matrix columns only. The reader must not map them.
        bh1 = next(h for h in self.rec("INV-05")["hypotheses"] if h["hyp_id"] == "BH1")
        self.assertEqual(bh1["alternatives"], [])
        self.assertIn("H1_AMPA_dependent_drive", bh1["matrix_columns_cited"].values())

    def test_carried_case_stays_carried(self):
        for inv, hid in (("INV-18", "MH2"), ("INV-05", "BH2")):
            h = next(x for x in self.rec(inv)["hypotheses"] if x["hyp_id"] == hid)
            self.assertEqual(h["link_state"], "CARRIED_IN_TEXT")

    def test_absent_link_is_unlinked_not_negative(self):
        r = self.rec("INV-01")
        self.assertEqual((r["state"], r["hypotheses"]), ("UNLINKED", []))
        self.assertIn("not evidence against", hp._brief(r))

    def test_reader_writes_nothing(self):
        before = _digest(hp.DR)
        hp.record_for(self.pkgs, "INV-05")
        hp.main(["check"])
        self.assertEqual(before, _digest(hp.DR))


class Synthetic(unittest.TestCase):
    def pkg(self, tmp: Path, links: str, exps: str = "exp_id\thypothesis\tcomparison_arms\nE1\tX1\tnone\n") -> dict:
        o = tmp / "p" / "output"
        o.mkdir(parents=True)
        (o / "hypotheses.tsv").write_text("hyp_id\tstatus\tchain\tcompeting_explanation\tcounter_evidence\tweakening_result\tdiscriminating_experiment\twhat_would_change_the_decision\nX1\ts\tc\tA01 and Q9\t\t\t\t\nX2\ts\tc\t\t\t\t\t\n")
        (o / "alternatives.tsv").write_text("alt_id\texplanation\nA01\trival\n")
        (o / "experiments.tsv").write_text(exps)
        (o / "consumer_links.tsv").write_text(links)
        return hp.load_package(tmp / "p")

    def test_physiological_keys_and_links_cannot_hide_or_duplicate_rows(self):
        with tempfile.TemporaryDirectory() as t:
            folder = Path(t)
            p = self.pkg(folder, self.L)
            tab = p["dir"] / "hypotheses.tsv"
            tab.write_text("hyp_id\tstatus\nX1\tfirst\nX1\tsecond\n")
            with self.assertRaisesRegex(hp.PackageError, "duplicate hyp_id X1"):
                hp.load_package(folder / "p")
            tab.write_text("hyp_id\twithdrawn\nX1\ttrue\n")
            with self.assertRaisesRegex(hp.PackageError, "current rows"):
                hp.load_package(folder / "p")
            p["links"] = [dict(hyp_id="X1", inv_id="INV-9")] * 2
            with self.assertRaisesRegex(hp.PackageError, "duplicate consumer link"):
                hp.record_for([p], "INV-9")

    L = "hyp_id\tkind\tneed_id\tinv_id\tcard_ids\tlink_state\tcarried_check\tsource\n"
    INVS = {"INV-9": {"next_test": "a d-APV arm", "intervention": "tool"}}

    def test_missing_experiment_is_no_experiment(self):
        with tempfile.TemporaryDirectory() as t:
            p = self.pkg(Path(t), self.L + "X2\tphysiological_hypothesis\tN1\tINV-9\t\tPROPOSED_NOT_APPLIED\t\ts\n")
            h = hp.record_for([p], "INV-9")["hypotheses"][0]
            self.assertEqual((h["experiment_state"], h["experiments"]), ("NO_EXPERIMENT", []))

    def test_unknown_token_is_unresolved(self):
        with tempfile.TemporaryDirectory() as t:
            p = self.pkg(Path(t), self.L + "X1\tphysiological_hypothesis\tN1\tINV-9\t\tPROPOSED_NOT_APPLIED\t\ts\n")
            h = hp.record_for([p], "INV-9")["hypotheses"][0]
            self.assertEqual([a["alt_id"] for a in h["alternatives"]], ["A01"])
            self.assertEqual(h["unresolved_refs"], ["Q9"])

    def test_validation_refuses_bad_rows(self):
        bad = ("X9\tphysiological_hypothesis\tN1\tINV-9\t\tPROPOSED_NOT_APPLIED\t\ts\n"      # unknown hypothesis
               "X1\tgene_bridge\tN1\tINV-9\t\tPROPOSED_NOT_APPLIED\t\ts\n"                       # not a physiological hypothesis
               "X1\tphysiological_hypothesis\tNOPE\tINV-0\tNOCARD\tAPPLIED\t\ts\n"               # need, inv, card, state
               "X1\tphysiological_hypothesis\tN1\tINV-9\t\tCARRIED_IN_TEXT\t\ts\n"               # no check
               "X1\tphysiological_hypothesis\tN1\tINV-9\t\tCARRIED_IN_TEXT\tnext_test:gone\ts\n")  # check not in text
        with tempfile.TemporaryDirectory() as t:
            errs = hp.validate(self.pkg(Path(t), self.L + bad), needs={"N1"}, invs=self.INVS, cards=Path(t))
        for frag in ("hypothesis id not in", "kind 'gene_bridge'", "need 'NOPE'", "investigation 'INV-0'", "card 'NOCARD'",
                     "link_state 'APPLIED'", "without a carried_check", "carried_check 'next_test:gone'"):
            self.assertTrue(any(frag in e for e in errs), frag)

    def test_good_carried_row_passes(self):
        with tempfile.TemporaryDirectory() as t:
            p = self.pkg(Path(t), self.L + "X1\tphysiological_hypothesis\tN1\tINV-9\t\tCARRIED_IN_TEXT\tnext_test:d-APV\ts\n")
            self.assertEqual(hp.validate(p, needs={"N1"}, invs=self.INVS, cards=Path(t)), [])


class Reader(unittest.TestCase):
    """The H3/H4 paths on a small synthetic package: rows, references, matrix_column, classes, comparison, manifest."""
    HY = "hyp_id\tstatus\tchain\tcompeting_explanation\tcounter_evidence\tweakening_result\tdiscriminating_experiment\twhat_would_change_the_decision\n"
    AL = "alt_id\texplanation\tmatrix_column\n"
    EX = "exp_id\thypothesis\tcomparison_arms\nE1\tX1\tM01 and M09\n"
    MX = "arm_id\tH1_first\tH2_second\tprediction_label\nM01\tfalls\tstays\tINFERENZA\n"

    def make(self, tmp, alt_rows, links=None, comp=False):
        o = Path(tmp) / "p" / "output"
        o.mkdir(parents=True)
        (o / "hypotheses.tsv").write_text(self.HY + "X1\ts\tc\tH1 rivals A01 and A09 at P13, F04, Z944 and A77\t\t\t\t\n")
        (o / "alternatives.tsv").write_text(self.AL + alt_rows)
        (o / "experiments.tsv").write_text(self.EX)
        (o / "prediction_matrix.tsv").write_text(self.MX)
        (o / "probes.tsv").write_text("probe\nZ944\n")
        (o / "consumer_links.tsv").write_text("hyp_id\tkind\tneed_id\tinv_id\tcard_ids\tlink_state\tcarried_check\tsource\nX1\tphysiological_hypothesis\tN1\tINV-9\t\tPROPOSED_NOT_APPLIED\t\ts\n")
        return hp.load_package(Path(tmp) / "p")

    def test_matrix_column_reaches_the_alternative_and_the_expected_result(self):
        with tempfile.TemporaryDirectory() as t:
            p = self.make(t, "A01\tfirst rival\tH1_first\nA02\tcolumn rival\tH1_first\nA03\tunmapped\t\n")
            h = hp.record_for([p], "INV-9")["hypotheses"][0]
            self.assertEqual([a["alt_id"] for a in h["alternatives"]], ["A01"])                    # cited by id
            self.assertEqual([a["alt_id"] for a in h["alternatives_via_matrix_column"]], ["A02"])  # reached by its column
            exp = h["experiments"][0]["expected_results"]
            self.assertEqual([(e["arm_id"], e["column"], e["predicted"], e["prediction_label"]) for e in exp], [("M01", "H1_first", "falls", "INFERENZA")])
            self.assertEqual(hp.validate(p, needs={"N1"}, invs={"INV-9": {}}, cards=Path(t)), [])

    def test_blank_matrix_column_stays_unmapped_and_a_wrong_one_is_refused(self):
        with tempfile.TemporaryDirectory() as t:
            p = self.make(t, "A01\tr\t\n")
            self.assertEqual(hp.alt_columns(p), {})
        with tempfile.TemporaryDirectory() as t:
            p = self.make(t, "A01\tr\tH9_nothing\n")
            self.assertTrue(any("H9_nothing" in e for e in hp.validate(p, needs={"N1"}, invs={"INV-9": {}}, cards=Path(t))))

    def test_rows_carry_their_file_and_line(self):
        with tempfile.TemporaryDirectory() as t:
            p = self.make(t, "A01\tr\tH1_first\nA02\tr\t\n")
            refs = hp.record_for([p], "INV-9")["hypotheses"][0]["source_refs"]
            self.assertTrue(refs["hyp:X1"].endswith("hypotheses.tsv:2"))
            self.assertTrue(refs["alt:A01"].endswith("alternatives.tsv:2"))
            self.assertTrue(refs["arm:M01"].endswith("prediction_matrix.tsv:2"))

    def test_unresolved_tokens_are_classified_and_only_broken_is_a_defect(self):
        with tempfile.TemporaryDirectory() as t:
            p = self.make(t, "A01\tr\t\n")
            (Path(t) / "cards").mkdir()
            (Path(t) / "cards" / "F04_x.card.json").write_text("{}")
            known = set(p["alts"]) | set(p["hyps"]) | set(p["arms"]) | set(p["exps"])
            cl = {tok: hp.classify_ref(tok, known, p["probe_text"], Path(t) / "cards") for tok in ("P13", "F04", "Z944", "A77", "X9z".upper(), "S1")}
            self.assertEqual(cl["P13"], "AGE")
            self.assertEqual(cl["F04"], "CARD_ID")
            self.assertEqual(cl["Z944"], "PROBE_NAME")
            self.assertEqual(cl["A77"], "BROKEN_REFERENCE")   # the A family exists, that number does not
            self.assertEqual(cl["S1"], "UNCLASSIFIED")        # no rule applies: not guessed, not a defect

    def test_comparison_is_a_separate_record_and_keeps_its_qualifiers(self):
        with tempfile.TemporaryDirectory() as t:
            o = Path(t) / "c" / "output"
            o.mkdir(parents=True)
            (o / "comparison.tsv").write_text("hyp_id\tcompound_or_probe_qualified_or_identity_unresolved\toutcome_weakens\nH_a (first)\tidentity unresolved; see D01 and D77\tw1\nH_b (second)\tq2\tw2\n")
            (o / "new_measurements.tsv").write_text("meas_id\tmeasurement\tblocks_which_comparison_row\nM-1\tm1\tH_a; H_b\nM-2\tm2\tall rows\nM-3\tm3\tH_zzz\n")
            (o / "decisive.tsv").write_text("prop_id\tstatement\nD01\ts1\n")
            c = hp.load_comparison(Path(t) / "c")
            c.update({"inv_id": "INV-9"})
            rec = hp.comparison_for([c], "INV-9")
            rows = {r["key"]: r for r in rec["rows"]}
            self.assertEqual(rec["state"], "COMPARISON_PRESENT")
            self.assertEqual([m["meas_id"] for m in rows["H_a"]["new_measurements"]], ["M-1", "M-2"])   # 'all rows' reaches every key
            self.assertEqual([m["meas_id"] for m in rows["H_b"]["new_measurements"]], ["M-1", "M-2"])
            self.assertEqual([d["prop_id"] for d in rows["H_a"]["decisive_cited"]], ["D01"])
            self.assertEqual(rows["H_a"]["broken_decisive_refs"], ["D77"])
            self.assertIn("identity unresolved", rows["H_a"]["qualifier_cells"]["compound_or_probe_qualified_or_identity_unresolved"])
            self.assertIs(rows["H_a"]["gene_arc"], False)
            self.assertEqual(rows["H_a"]["kind"], "pharmacological_comparison")
            self.assertTrue(any("H_zzz" in e for e in hp.validate(c, invs={"INV-9": {}})))             # a block on no key is refused
            self.assertEqual(hp.comparison_for([c], "INV-0")["state"], "NO_COMPARISON_LISTED")

    def test_comparison_key_column_may_be_row_id(self):
        with tempfile.TemporaryDirectory() as t:
            o = Path(t) / "c" / "output"
            o.mkdir(parents=True)
            (o / "comparison.tsv").write_text("row_id\tcompound_or_probe\tidentity_status\nC1\tNBQX\tunresolved\nC2\tGYKI 53655\tname_mismatch\n")
            (o / "new_measurements.tsv").write_text("meas_id\tmeasurement\tblocks_which_comparison_row\nM-A1\tm\tC1; C2\n")
            c = hp.load_comparison(Path(t) / "c")
            c["inv_id"] = "INV-9"
            rows = {r["key"]: r for r in hp.comparison_for([c], "INV-9")["rows"]}
            self.assertEqual(sorted(rows), ["C1", "C2"])
            self.assertEqual(rows["C2"]["row"]["identity_status"], "name_mismatch")   # the qualifier survives verbatim
            self.assertEqual([m["meas_id"] for m in rows["C2"]["new_measurements"]], ["M-A1"])
            self.assertEqual(hp.validate(c, invs={"INV-9": {}}), [])

    def test_only_manifest_packages_are_read(self):
        listed = {m["dir"] for m in hp.read_manifest()}
        self.assertEqual({hp._rel_name(p["dir"].parent) for p in hp.load_all()}, listed)
        self.assertTrue(set(hp.unlisted_packages()).isdisjoint(listed))

    def test_manifest_validation_refuses_a_missing_reason_or_inv(self):
        with tempfile.TemporaryDirectory() as t:
            m = Path(t) / "m.tsv"
            m.write_text("package\tdir\trole\tinv_id\twhy\nx\tno_such_dir\tpharmacological_comparison\t\t\n")
            errs = hp.validate_manifest(m)
            for frag in ("required", "not found", "names the investigation"):
                self.assertTrue(any(frag in e for e in errs), frag)

    def test_public_evidence_stays_in_its_table_and_retains_corrections(self):
        packages = hp.load_all()
        dca = next(row for row in hp.comparison_for(packages, "INV-07")["rows"] if row["key"] == "C-PDK1")
        self.assertEqual(["D07", "D08"], [r["prop_id"] for r in dca["decisive_cited"]])
        self.assertEqual(["A3D09", "A3D10"], [r["source_prop_id"] for r in dca["source_mappings"]])
        result = hp.comparison_for(packages, "INV-08")
        rows = {r["key"]: r for r in result["rows"]}
        for key in ["C-K1", "C-K6"]:
            self.assertNotIn("dec:D20", rows[key]["source_refs"])
            self.assertEqual(rows[key]["supersessions"][0]["prop_id"], "D20")
            self.assertIn("SCI48", rows[key]["supersessions"][0]["reason"])
        self.assertIn("D20 superseded", hp._brief_cmp(result))
        self.assertTrue(any("supersedes SCI46 row D20" in source["why"] for source in result["sources"]))
        self.assertEqual([r["prop_id"] for r in rows["C-K1"]["decisive_cited"]],
                         [f"D{i:02}" for i in range(1, 12)] + ["D21"])

    def test_current_measurement_wording_is_scoped_and_traced(self):
        packages = hp.load_all()
        result = hp.comparison_for(packages, "INV-08")
        rows = {r["key"]: r for r in result["rows"]}
        k6 = rows["C-K6"]
        self.assertIn("comparator", k6["row"]["compound_or_probe"])
        self.assertIn("two genes", k6["row"]["documented_action_and_limits"])
        self.assertEqual(set(k6["correction_refs"]), {"cmp:C-K6", "meas:M-K4"})
        self.assertEqual(set(rows["C-K2"]["correction_refs"]), {"meas:M-K4"})
        self.assertFalse(rows["C-K1"]["correction_refs"])
        self.assertNotIn("2 of 105", str(result))
        self.assertIn("comparison_corrections.tsv", hp._brief_cmp(result))
        with self.assertRaisesRegex(hp.PackageError, "stale comparison correction"):
            hp._apply_corrections(packages, hp._tsv_lined(hp.MANIFEST.with_name("comparison_corrections.tsv")))

    def test_revision_inventory_detects_missing_truncated_or_changed_corrections(self):
        with tempfile.TemporaryDirectory() as t:
            manifest = Path(t) / hp.MANIFEST.name
            manifest.write_bytes(hp.MANIFEST.read_bytes())
            corrections = manifest.with_name("comparison_corrections.tsv")
            supersessions = manifest.with_name("comparison_supersessions.tsv")
            with self.assertRaisesRegex(hp.PackageError, "incomplete or changed"):
                hp.load_all(manifest)
            supersessions.write_bytes(hp.MANIFEST.with_name(supersessions.name).read_bytes())
            lines = hp.MANIFEST.with_name(corrections.name).read_text().splitlines()
            for end in range(len(lines)):
                with self.subTest(end=end):
                    if end:
                        corrections.write_text("\n".join(lines[:end]) + "\n")
                    with self.assertRaisesRegex(hp.PackageError, "incomplete or changed"):
                        hp.load_all(manifest)
            corrections.write_text("\n".join(lines) + " altered\n")
            with self.assertRaisesRegex(hp.PackageError, "incomplete or changed"):
                hp.load_all(manifest)
            corrections.write_text("\n".join([lines[0], *reversed(lines[1:])]) + "\n")
            self.assertEqual(len(hp.load_all(manifest)), len(hp.read_manifest()))
            supersessions.unlink()
            with self.assertRaisesRegex(hp.PackageError, "incomplete or changed"):
                hp.load_all(manifest)

    def test_supersession_cycle_cannot_remove_all_evidence(self):
        pkgs = [dict(name=n, inv_id="INV", role="pharmacological_comparison", state="OK",
                     dec={"D01": {}}, refs={"dec:D01": n}) for n in "ABC"]
        with tempfile.TemporaryDirectory() as t:
            path = Path(t) / "comparison_supersessions.tsv"
            path.write_text("package\tprop_id\treplacement_package\treason\n"
                            "A\tD01\tB\tchange\nB\tD01\tC\tchange\nC\tD01\tA\tchange\n")
            with self.assertRaisesRegex(hp.PackageError, "circular supersession"):
                hp._apply_supersessions(pkgs, hp._tsv_lined(path))

    def test_padded_proposition_cannot_shadow_an_id(self):
        with tempfile.TemporaryDirectory() as t:
            out = Path(t) / "engine"
            out.mkdir()
            (out / "comparison.tsv").write_text("row_id\tname\nA\t1\n")
            (out / "decisive.tsv").write_text("prop_id\tstatement\nD01\tx\nD01 \ty\n")
            with self.assertRaisesRegex(hp.PackageError, "padded identifier"):
                hp.load_comparison(Path(t))

    def test_only_unique_scoped_deterministic_proposition_ids_resolve(self):
        pkg = {"dec": {"D01": {}, "D02": {}}, "id_map": {
            "D01": {"source_prop_id": "A3D04", "source_table": "a3"},
            "D02": {"source_prop_id": "A3D04", "source_table": "a4"}}}
        row = {"source_locator_depth": "A3D04; D01-D02", "note": "D02"}
        self.assertEqual(hp._comparison_citations(pkg, row), ([], [], ["A3D04", "D01-D02"]))
        pkg["id_map"]["D02"]["source_prop_id"] = "A4D04"
        self.assertEqual(hp._comparison_citations(pkg, row), (["D01"], [], ["D01-D02"]))

    def test_repeated_comparison_ids_never_overwrite_an_earlier_row(self):
        with tempfile.TemporaryDirectory() as t:
            out = Path(t) / "engine"
            out.mkdir()
            (out / "comparison.tsv").write_text("row_id\tname\nA (first)\t1\nA (second)\t2\n")
            with self.assertRaisesRegex(hp.PackageError, "duplicate cmp"):
                hp.load_comparison(Path(t))

    def test_comparison_on_real_data_stays_apart_from_hypotheses(self):
        pkgs = hp.load_all()
        rec = hp.record_for(pkgs, "INV-05")
        cmp_ = hp.comparison_for(pkgs, "INV-05")
        self.assertEqual({h["kind"] for h in rec["hypotheses"]}, {"physiological_hypothesis"})
        self.assertEqual({r["kind"] for r in cmp_["rows"]}, {"pharmacological_comparison"})
        # a reference must point at the row it names: line 2 is the first data row after the header
        first = cmp_["rows"][0]
        path, _, line = first["source_refs"]["cmp:" + first["key"]].rpartition(":")
        self.assertEqual(Path(hp.REPO / path).read_text(encoding="utf-8").split("\n")[int(line) - 1].split("\t")[0], first["row"]["hyp_id"])


class ComparisonSource(unittest.TestCase):
    """HE45 H3: which folder holds a package's comparison rows is declared, and a read that finds nothing says why."""
    H = "row_id\tcompound_or_probe\tneeds_new_experiment\n"
    M = "meas_id\tmeasurement\twhy_no_literature_can_substitute\tblocks_which_comparison_row\n"

    def pkg(self, files):
        d = Path(tempfile.mkdtemp(prefix="hp_cmp_"))
        self.addCleanup(lambda: __import__("shutil").rmtree(d, ignore_errors=True))
        for sub, name, text in files:
            (d / sub).mkdir(parents=True, exist_ok=True)
            (d / sub / name).write_text(text, encoding="utf-8")
        return d

    def test_historical_package_reads_output_as_before(self):
        p = hp.load_comparison(self.pkg([("output", "comparison.tsv", self.H + "R1\talpha\tno\n"), ("output", "new_measurements.tsv", self.M)]))
        self.assertEqual((p["source"], p["state"], list(p["cmp"])), ("output", "OK", ["R1"]))

    def test_comparison_kept_in_engine_is_read_and_declared(self):
        p = hp.load_comparison(self.pkg([("engine", "comparison.tsv", self.H + "R1\talpha\tno\n"), ("engine", "new_measurements.tsv", self.M),
                                         ("output", "decisive.tsv", "prop_id\tstatement\nD01\tx\n")]))
        self.assertEqual((p["source"], p["state"], p["candidates"]), ("engine", "OK", ["engine"]))

    def test_missing_comparison_is_a_state_with_a_diagnosis_not_a_crash(self):
        p = hp.load_comparison(self.pkg([("output", "new_measurements.tsv", self.M)]))
        self.assertEqual((p["state"], p["cmp"]), ("COMPARISON_FILE_MISSING", {}))
        self.assertIn("no comparison.tsv", p["diagnosis"])

    def test_missing_measurements_is_a_state(self):
        p = hp.load_comparison(self.pkg([("output", "comparison.tsv", self.H + "R1\talpha\tno\n")]))
        self.assertEqual((p["state"], list(p["cmp"])), ("MEASUREMENTS_FILE_MISSING", ["R1"]))

    def test_empty_file_is_empty_comparison_never_no_comparisons(self):
        for text in ("", self.H):
            p = hp.load_comparison(self.pkg([("engine", "comparison.tsv", text), ("engine", "new_measurements.tsv", self.M)]))
            self.assertEqual(p["state"], "EMPTY_COMPARISON")
            self.assertIn("not evidence", p["diagnosis"])

    def test_identical_copies_in_output_and_engine_are_named(self):
        text = self.H + "R1\talpha\tno\n"
        p = hp.load_comparison(self.pkg([("output", "comparison.tsv", text), ("engine", "comparison.tsv", text), ("output", "new_measurements.tsv", self.M)]))
        self.assertEqual((p["state"], p["source"]), ("OK", "output"))
        self.assertIn("identical copies in engine", p["diagnosis"])

    def test_differing_copies_are_ambiguous_and_read_nothing(self):
        p = hp.load_comparison(self.pkg([("output", "comparison.tsv", self.H + "R1\talpha\tno\n"), ("engine", "comparison.tsv", self.H + "R1\tbeta\tyes\nR2\tgamma\tno\n"),
                                         ("output", "new_measurements.tsv", self.M)]))
        self.assertEqual((p["state"], p["cmp"]), ("AMBIGUOUS_SOURCE", {}))
        self.assertIn("name the folder in the manifest", p["diagnosis"])

    def test_output_empty_and_engine_full_is_ambiguous_not_silently_empty(self):
        p = hp.load_comparison(self.pkg([("output", "comparison.tsv", self.H), ("engine", "comparison.tsv", self.H + "R1\tbeta\tyes\n"), ("engine", "new_measurements.tsv", self.M)]))
        self.assertEqual(p["state"], "AMBIGUOUS_SOURCE")

    def test_check_fails_on_an_unreadable_package_and_the_consumer_sees_not_read(self):
        p = hp.load_comparison(self.pkg([("output", "new_measurements.tsv", self.M)]))
        p.update({"name": "x", "inv_id": "INV-05"})
        errs = hp.validate(p, needs=set(), invs={"INV-05": {}}, cards=Path("."))
        self.assertTrue(any("COMPARISON_FILE_MISSING" in e for e in errs))
        self.assertEqual(hp.comparison_for([p], "INV-05")["state"], "COMPARISON_NOT_READ")


class HypothesesOwnLayout(unittest.TestCase):
    """role hypotheses_only: a package that keeps its own hypotheses layout is reachable, verbatim, without a mapping."""

    def pkg(self, root, name, header, rows):
        o = Path(root) / name / "output"
        o.mkdir(parents=True)
        (o / "hypotheses.tsv").write_text("\t".join(header) + "\n" + "".join("\t".join(r) + "\n" for r in rows))
        p = hp.load_hypotheses_only(Path(root) / name)
        p["inv_id"] = "INV-9"
        return p

    def test_real_packages_reach_their_investigation_in_their_own_layout(self):
        pk = hp.load_all()
        own = hp.hypotheses_for(pk, "INV-18")
        self.assertEqual(own["state"], "HYPOTHESES_PRESENT")
        by_pkg = {}
        for r in own["rows"]:
            by_pkg.setdefault(r["package"], set()).add(r["key_column"])
        self.assertEqual(by_pkg["ph_k2p_sci45_20261111"], {"id"})                 # three producers, three key columns
        self.assertEqual(by_pkg["hcn_20261107"], {"hypothesis_id"})
        self.assertEqual(by_pkg["potassium_conductances_sci43_20261110"], {"hyp_id"})
        self.assertTrue(all(r["gene_arc"] is False and r["kind"] == "hypothesis_row_verbatim" for r in own["rows"]))
        self.assertEqual(hp.validate_manifest(), [])
        first = own["rows"][0]
        path, _, line = first["source_ref"].rpartition(":")
        self.assertEqual(Path(hp.REPO / path).read_text(encoding="utf-8").split("\n")[int(line) - 1].split("\t")[0], first["key"])
        linked = {h["hyp_id"] for h in hp.record_for(pk, "INV-18")["hypotheses"]}
        self.assertTrue(linked and linked.isdisjoint({r["key"] for r in own["rows"]}))   # the two records are not merged

    def test_a_second_input_with_other_ids_and_other_names_reaches_the_same_path(self):
        with tempfile.TemporaryDirectory() as t:
            a = self.pkg(t, "a", ["hypothesis_id", "claim", "probe"], [["ZQ1", "x lowers y", "tool-alpha"], ["ZQ2", "y needs z", "tool-beta"]])
            b = self.pkg(t, "b", ["id", "statement"], [["ZQ1", "a different claim with the same local id"]])
            own = hp.hypotheses_for([a, b], "INV-9")
            self.assertEqual([r["id"] for r in own["rows"]], ["a::ZQ1", "a::ZQ2", "b::ZQ1"])      # local ids repeat across packages: the qualified id does not
            self.assertEqual(own["rows"][2]["row"], {"id": "ZQ1", "statement": "a different claim with the same local id"})
            self.assertEqual(hp.hypotheses_for([a, b], "INV-7")["state"], "NO_HYPOTHESES_LISTED")

    def test_a_table_that_cannot_be_read_is_not_an_empty_one(self):
        with tempfile.TemporaryDirectory() as t:
            nokey = self.pkg(t, "nokey", ["statement"], [["only text"]])
            empty = self.pkg(t, "empty", ["hyp_id", "statement"], [])
            dup = self.pkg(t, "dup", ["hyp_id", "statement"], [["H1", "first"], ["H1", "second"]])
            self.assertEqual((nokey["state"], empty["state"]), ("NO_KEY_COLUMN", "EMPTY"))
            self.assertEqual(hp.hypotheses_for([nokey], "INV-9")["state"], "HYPOTHESES_NOT_READ")
            invs = {"INV-9": {}}
            self.assertTrue(any("NO_KEY_COLUMN" in e for e in hp.validate(nokey, invs=invs)))
            self.assertTrue(any("more than once" in e for e in hp.validate(dup, invs=invs)))
            self.assertEqual(hp.validate(self.pkg(t, "ok", ["hyp_id", "x"], [["H1", "a"]]), invs=invs), [])

    def test_unreachable_hypotheses_are_counted_where_they_sit(self):
        counts = hp.unlisted_hypothesis_counts()
        for d, n in counts.items():
            with open(hp.DR / d / "output/hypotheses.tsv", newline="", encoding="utf-8") as f:
                self.assertEqual(n, sum(1 for _ in csv.DictReader(f, delimiter="\t")), d)


class PropositionFacets(unittest.TestCase):
    """HE47 H1: relation and direction are optional cells of decisive.tsv, read as written; a blank is `unclassified`, a stray value is
    reported, and nothing is taken from the statement text."""
    D = "prop_id\tstatement\trelation\tdirection\n"
    H, M, pkg = ComparisonSource.H, ComparisonSource.M, ComparisonSource.pkg

    def test_cells_are_read_as_written(self):
        self.assertEqual(hp.prop_facets({"relation": "other_route", "direction": "null"}), {"relation": "other_route", "direction": "null"})

    def test_not_applicable_is_stated_and_differs_from_nothing_said_and_from_a_measured_null(self):
        f = [hp.prop_facets({"direction": v})["direction"] for v in ("not_applicable", "", "null")]
        self.assertEqual(f, ["not_applicable", "unclassified", "null"])

    def test_blank_or_absent_is_unclassified_and_not_an_error(self):
        self.assertEqual(hp.prop_facets({"relation": " ", "direction": ""}), {"relation": "unclassified", "direction": "unclassified"})
        self.assertEqual(hp.prop_facets({"prop_id": "D01"}), {"relation": "unclassified", "direction": "unclassified"})

    def test_statement_wording_is_never_consulted(self):
        row = {"statement": "An NRF2-independent route exists for monomethyl fumarate"}
        self.assertEqual(hp.prop_facets(row)["relation"], "unclassified")

    def test_value_outside_the_vocabulary_is_kept_visible_and_validated(self):
        self.assertEqual(hp.prop_facets({"relation": "off-target"})["relation"], "unrecognised:off-target")
        d = self.pkg([("output", "comparison.tsv", self.H + "R1\talpha\tno\n"), ("output", "new_measurements.tsv", self.M),
                      ("output", "decisive.tsv", self.D + "D01\tx\toff-target\t\nD02\ty\tother_route\tsupports\n")])
        pkg = dict(hp.load_comparison(d), role="pharmacological_comparison", inv_id="INV-05")
        errs = hp.validate(pkg, needs=set(), invs={"INV-05": {}}, cards=d)
        bad = [e for e in errs if "vocabulary" in e]
        self.assertEqual(len(bad), 1)
        self.assertTrue(bad[0].endswith("proposition D01 relation 'off-target' is not in the vocabulary"), bad)

    def test_package_without_the_columns_is_unchanged(self):
        d = self.pkg([("output", "comparison.tsv", self.H + "R1\talpha\tno\n"), ("output", "new_measurements.tsv", self.M),
                      ("output", "decisive.tsv", "prop_id\tstatement\nD01\tx\n")])
        pkg = dict(hp.load_comparison(d), role="pharmacological_comparison", inv_id="INV-05")
        self.assertEqual([e for e in hp.validate(pkg, needs=set(), invs={"INV-05": {}}, cards=d) if "vocabulary" in e], [])
        self.assertEqual(hp.prop_facets(pkg["dec"]["D01"]), {"relation": "unclassified", "direction": "unclassified"})

    def test_committed_packages_use_only_the_vocabulary(self):
        for p in hp.load_all():
            if p["role"] == "pharmacological_comparison":
                for k, r in p["dec"].items():
                    self.assertFalse(any(v.startswith("unrecognised") for v in hp.prop_facets(r).values()), (p["dir"].parent.name, k))


class HypothesisSign(unittest.TestCase):
    """HE65 H3: an optional `sign` cell on a hypothesis row, read as written. `aggravation` is a sign of its own: not `neutral`, not `unknown`, not a negative `direction`, and never netted."""
    pkg = HypothesesOwnLayout.pkg

    def test_cells_are_read_as_written(self):
        self.assertEqual([hp.hyp_sign({"sign": v}) for v in hp.HYP_SIGNS], list(hp.HYP_SIGNS))
        self.assertEqual(len(set(hp.HYP_SIGNS)), 4)

    def test_blank_or_absent_is_unclassified_and_not_an_error(self):
        self.assertEqual((hp.hyp_sign({"sign": " "}), hp.hyp_sign({"hyp_id": "H1"})), ("unclassified", "unclassified"))

    def test_the_statement_text_is_never_consulted(self):
        self.assertEqual(hp.hyp_sign({"statement": "this class worsens seizures (aggravation)"}), "unclassified")

    def test_value_outside_the_vocabulary_is_kept_visible_and_validated(self):
        self.assertEqual(hp.hyp_sign({"sign": "worsens"}), "unrecognised:worsens")
        with tempfile.TemporaryDirectory() as t:
            own = self.pkg(t, "a", ["hyp_id", "statement", "sign"], [["H1", "x", "worsens"], ["H2", "y", "aggravation"]])
            errs = [e for e in hp.validate(own, invs={"INV-9": {}}) if "vocabulary" in e]
            self.assertEqual(len(errs), 1)
            self.assertIn("hypothesis H1 sign 'worsens'", errs[0])

    def test_hypotheses_only_rows_carry_their_sign_next_to_the_verbatim_row(self):
        with tempfile.TemporaryDirectory() as t:
            own = self.pkg(t, "a", ["hyp_id", "statement", "sign"], [["H1", "x", "aggravation"], ["H2", "y", "match"], ["H3", "z", ""]])
            rec = hp.hypotheses_for([own], "INV-9")
            self.assertEqual({r["key"]: r["sign"] for r in rec["rows"]}, {"H1": "aggravation", "H2": "match", "H3": "unclassified"})
            self.assertEqual(rec["rows"][0]["row"]["sign"], "aggravation")                      # the row itself is still verbatim
            self.assertIn("sign=aggravation", hp._brief_hyp(rec))
            self.assertNotIn("sign=unclassified", hp._brief_hyp(rec))                           # nothing printed for a package that says nothing

    def test_a_package_without_the_column_is_unchanged(self):
        with tempfile.TemporaryDirectory() as t:
            own = self.pkg(t, "a", ["hyp_id", "statement"], [["H1", "x"]])
            self.assertEqual(hp.hypotheses_for([own], "INV-9")["rows"][0]["sign"], "unclassified")
            self.assertEqual([e for e in hp.validate(own, invs={"INV-9": {}}) if "vocabulary" in e], [])
            self.assertNotIn("sign=", hp._brief_hyp(hp.hypotheses_for([own], "INV-9")))

    def test_committed_packages_are_all_unclassified_or_in_the_vocabulary(self):
        for p in hp.load_all():
            if p["role"] in ("hypotheses_only", "physiological_hypotheses"):
                for k, r in p["hyps"].items():
                    self.assertFalse(hp.hyp_sign(r).startswith("unrecognised"), (p["dir"].parent.name, k))
        for h in hp.record_for(hp.load_all(), "INV-05")["hypotheses"]:
            self.assertIn(h["sign"], ("unclassified",) + hp.HYP_SIGNS)


class HypothesesTwoInvestigations(unittest.TestCase):
    """HE47 H2: one hypotheses folder serves several investigations by one manifest row each (the current format); an ambiguous key is a state, not a pick."""
    def setUp(self):
        self.d = Path(tempfile.mkdtemp(prefix="hp_multi_"))
        self.addCleanup(lambda: __import__("shutil").rmtree(self.d, ignore_errors=True))

    def folder(self, name, header, rows):
        out = self.d / name / "output"
        out.mkdir(parents=True)
        (out / "hypotheses.tsv").write_text(header + "\n" + "\n".join(rows) + "\n", encoding="utf-8")
        return self.d / name

    def test_the_same_folder_listed_for_two_investigations_is_read_for_each(self):
        f = self.folder("shared", "hyp_id\tstatement", ["H1\tx", "H2\ty"])
        pk = [dict(hp.load_hypotheses_only(f), name=f"shared_{i}", inv_id=i) for i in ("INV-01", "INV-02")]
        a, b = hp.hypotheses_for(pk, "INV-01"), hp.hypotheses_for(pk, "INV-02")
        self.assertEqual(([r["id"] for r in a["rows"]], [r["inv_id"] for r in a["rows"]]), (["shared::H1", "shared::H2"], ["INV-01"] * 2))
        self.assertEqual([r["id"] for r in b["rows"]], ["shared::H1", "shared::H2"])
        self.assertEqual(hp.hypotheses_for(pk, "INV-03")["state"], "NO_HYPOTHESES_LISTED")

    def test_two_id_like_columns_make_the_key_ambiguous_and_nothing_is_picked(self):
        p = hp.load_hypotheses_only(self.folder("amb", "id\thyp_id\tstatement", ["1\tH1\tx"]))
        self.assertTrue(p["state"].startswith("AMBIGUOUS_KEY"))
        self.assertEqual((p["hyps"], p["key_column"]), ({}, ""))

    def test_an_empty_table_an_absent_table_and_a_table_without_a_key_are_three_states(self):
        e = hp.load_hypotheses_only(self.folder("empty", "hyp_id\tstatement", []))
        n = hp.load_hypotheses_only(self.folder("nokey", "name\tstatement", ["a\tb"]))
        a = hp.load_hypotheses_only(self.d / "absent")
        self.assertEqual((e["state"], n["state"], a["state"]), ("EMPTY", "NO_KEY_COLUMN", "MISSING"))


class DesignOnly(unittest.TestCase):
    """role design_only (HE50): a package whose knowledge is steps, controls and decision branches is reachable verbatim; design is never read as result."""
    ISR = hp.DR / "isrib_discrim_20261108"

    def setUp(self):
        self.d = Path(tempfile.mkdtemp(prefix="hp_design_"))
        self.addCleanup(lambda: __import__("shutil").rmtree(self.d, ignore_errors=True))

    def folder(self, name, files):
        out = self.d / name / "output"
        out.mkdir(parents=True)
        for fname, (header, rows) in files.items():
            (out / fname).write_text(header + "\n" + "".join(r + "\n" for r in rows), encoding="utf-8")
        return self.d / name

    def test_the_isr_design_is_read_verbatim_with_every_branch_and_an_unlisted_design_is_counted_where_it_sits(self):
        f = self.folder("unlisted_design", {"design.tsv": ("step\tquestion", ["S1\ta", "S2\tb"])})
        with mock.patch.object(hp, "DR", self.d), mock.patch.object(hp, "read_manifest", return_value=[]):
            self.assertEqual(hp.unlisted_design_counts(), {"unlisted_design": 2})                # steps nobody could reach, counted where they sit
        p = dict(hp.load_design_only(self.ISR), name="isr", inv_id="INV-02")
        rec = hp.design_for([p], "INV-02")
        steps = {r["key"].split(" ")[0]: r for r in rec["rows"] if r["table"] == "design.tsv"}
        self.assertEqual(sorted(steps), ["0", "1", "2", "3", "3b", "4"])
        first_fork = steps["1"]["row"]["if_result_X_then"]
        for branch in ("(a) phospho-eIF2alpha raised and ISRIB restores translation", "(b) phospho-eIF2alpha not raised and translation lowered: go to step 2",
                       "(c) translation not lowered: stop", "(d) engagement control fails: uninformative"):
            self.assertIn(branch, first_fork)                                                    # the contrary and the uninformative branches travel with the favourable one
        on_disk = (self.ISR / "output/design.tsv").read_text(encoding="utf-8").split("\n")
        path, _, line = steps["1"]["source_ref"].rpartition(":")
        self.assertEqual(Path(hp.REPO / path).read_text(encoding="utf-8").split("\n")[int(line) - 1], on_disk[int(line) - 1])
        self.assertEqual(steps["1"]["row"]["condition_on"], "step 0 passed")                    # the premise stays the package's own words
        self.assertTrue(all(r["gene_arc"] is False and r["kind"] == "design_row_verbatim" for r in rec["rows"]))

    def test_design_is_not_merged_into_hypotheses_comparison_or_observation(self):
        p = dict(hp.load_design_only(self.ISR), name="isr", inv_id="INV-02")
        self.assertEqual(hp.hypotheses_for([p], "INV-02")["state"], "NO_HYPOTHESES_LISTED")
        self.assertEqual(hp.comparison_for([p], "INV-02")["state"], "NO_COMPARISON_LISTED")
        self.assertEqual(hp.record_for([p], "INV-02")["state"], "UNLINKED")
        row = hp.design_for([p], "INV-02")["rows"][0]["row"]
        self.assertFalse({"observation", "result", "observed", "hypothesis"} & set(row))         # no observed-result field is invented for a design

    def test_a_column_the_package_lacks_is_absent_not_filled(self):
        f = self.folder("lean", {"design.tsv": ("step\tquestion\tif_result_X_then", ["S1\tdoes A change B?\tif yes go on; if no stop"])})
        p = dict(hp.load_design_only(f), name="lean", inv_id="INV-9")
        row = hp.design_for([p], "INV-9")["rows"][0]["row"]
        self.assertEqual(list(row), ["step", "question", "if_result_X_then"])                   # no controls column: none appears, none is invented
        self.assertEqual(hp.validate(p, invs={"INV-9": {}}), [])

    def test_a_second_design_layout_with_other_key_and_columns_reaches_the_same_path(self):
        f = self.folder("other", {"experiments.tsv": ("exp_id\thyp_id\tdesign\tmechanism_control\tdecision_it_changes\tweakened_by",
                                                       ["EX1\tH1\tplate A\tvehicle arm\twhether lever B is worth a plate\tno shift in the marker"])})
        p = dict(hp.load_design_only(f), name="other", inv_id="INV-9")
        rec = hp.design_for([p], "INV-9")
        self.assertEqual([r["id"] for r in rec["rows"]], ["other::experiments.tsv::EX1"])
        self.assertEqual(rec["rows"][0]["row"]["weakened_by"], "no shift in the marker")        # the contrary condition is a cell of its own and is kept

    def test_the_reconciled_measurement_package_is_read_as_two_keyed_tables_with_package_local_ids(self):
        pkg = hp.load_design_only(hp.DR / "measurement_reconciliation_adv006_20261114")
        self.assertEqual({n: (t["state"], t["key_column"], t["duplicates"]) for n, t in pkg["tables"].items()},
                         {"measurements.tsv": ("OK", "m_id", []), "conflicts.tsv": ("OK", "conflict_id", [])})
        rec = hp.design_for([dict(pkg, name="m", inv_id="INV-05")], "INV-05")
        self.assertTrue(all(r["id"].startswith("measurement_reconciliation_adv006_20261114::") and r["kind"] == "design_row_verbatim" for r in rec["rows"]))   # the id is package-qualified, never the bare M01

    def test_a_table_that_cannot_be_read_is_not_an_empty_design(self):
        nokey = dict(hp.load_design_only(self.folder("nokey", {"design.tsv": ("question\tarms", ["x\ty"])})), name="nokey", inv_id="INV-9")
        empty = dict(hp.load_design_only(self.folder("empty", {"design.tsv": ("step\tquestion", [])})), name="empty", inv_id="INV-9")
        dup = dict(hp.load_design_only(self.folder("dup", {"design.tsv": ("step\tquestion", ["S1\ta", "S1\tb"])})), name="dup", inv_id="INV-9")
        none = hp.load_design_only(self.d / "absent")
        self.assertEqual((nokey["state"], empty["state"], none["state"]), ("NO_KEY_COLUMN (step)", "EMPTY", "MISSING"))
        self.assertEqual(hp.design_for([dict(nokey, inv_id="INV-9")], "INV-9")["state"], "DESIGN_NOT_READ")
        invs = {"INV-9": {}}
        self.assertTrue(any("NO_KEY_COLUMN" in e for e in hp.validate(nokey, invs=invs)))
        self.assertTrue(any("more than once" in e for e in hp.validate(dup, invs=invs)))
        self.assertEqual(hp.design_for([], "INV-9")["state"], "NO_DESIGN_LISTED")

    def test_a_package_already_readable_in_another_role_is_unchanged(self):
        pk = hp.load_all()
        self.assertEqual(hp.validate_manifest(), [])
        self.assertEqual(hp.hypotheses_for(pk, "INV-18")["state"], "HYPOTHESES_PRESENT")
        self.assertEqual(hp.design_for(pk, "INV-18")["state"], "NO_DESIGN_LISTED")                # listing nothing as design leaves every earlier answer as it was


if __name__ == "__main__":
    unittest.main(verbosity=2)
