#!/usr/bin/env python3
"""Regression tests for the separate public pharmacology assessment."""
import csv
from pathlib import Path
import tempfile
import unittest

import pharmacology_v21 as p


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.data = p.gc.read(p.CARDS)
        self.sha = self.data["receipt_sha256"]
        self.control = self.data["reviews"][0]
        self.candidate = dict(self.control, role="candidate", form="confirmed", exposure="bridged",
                              mechanism="transferred_function", safety="reviewed")
        self.row = dict(source="GSE110256", status="direction_only", rank="10", weakest_rank="12",
                        coverage="mmm", basis="measured", preserve_fall_profiles="0",
                        compound=self.control["compound"], sign_conflict="0",
                        within_condition_conflict="0", omit_flip="0")

    def test_reference_dispositions(self):
        cards = p.index_cards(self.data, self.sha)
        self.assertEqual(p.Counter(p.decision(c, "study_id_only") for c in cards.values()),
                         {"comparator_only": 2, "do_not_advance": 2, "test_mechanism": 2})
        self.assertEqual(p.decision(None, "single_id"), "unassessed")

    def test_binding_fails_closed(self):
        with self.assertRaises(ValueError):
            p.index_cards(self.data, "stale")
        for bad in ([self.control, self.control], [dict(self.control, sources=[])],
                    [dict(self.control, next_check=" ")], [dict(self.control, role="approved")],
                    [dict(self.control, extra=True)]):
            with self.assertRaises(ValueError):
                p.index_cards(dict(self.data, reviews=bad), self.sha)
        with self.assertRaises(ValueError):
            p.annotate(dict(self.row, compound="Other"), 218, "single_id", None, self.control)
        with self.assertRaises(ValueError):
            p.annotate(dict(self.row, status="membership_only"), 218, "single_id", None, self.control)

    def test_decisions_never_use_rank_or_product(self):
        self.assertEqual(p.decision(self.candidate, "single_id"), "preclinical_review")
        for change, decision in [
                ({"form": "unresolved"}, "identity_review"),
                ({"form": "label_only"}, "identity_review"),
                ({"mechanism": "hypothesis"}, "test_mechanism"),
                ({"mechanism": "opposed"}, "do_not_advance"),
                ({"exposure": "infeasible"}, "do_not_advance"),
                ({"exposure": "unresolved"}, "test_exposure"),
                ({"safety": "exclude"}, "do_not_advance"),
                ({"safety": "unresolved"}, "specialist_review"),
                ({"pediatric": "unresolved"}, "specialist_review")]:
            for rank in ("1", "210"):
                row = dict(self.row, rank=rank, weakest_rank="218", fda_status="rx_or_otc")
                self.assertEqual(p.annotate(row, 218, "single_id", None,
                                            dict(self.candidate, **change))["decision"], decision)
        for flag in p.DANGER:
            self.assertEqual(p.decision(self.candidate, flag), "identity_review")

    def test_top_ten_is_not_top_decile(self):
        result = p.annotate(self.row, 99, "study_id_only", ("0", "activity"), None)
        self.assertEqual((result["top_ten"], result["top_decile"]), (1, 0))
        result = p.annotate(self.row, 110, "study_id_only", ("0", "activity"), None)
        self.assertEqual((result["top_decile"], result["worst_in_decile"]), (1, 0))
        self.assertIn("cortical_checks_failed", result["rna_limits"])
        self.assertEqual(result["cortical_failed_checks"], "activity")

    def test_unscored_keeps_warnings(self):
        unscored = dict(self.row, basis="incomplete_core", coverage="ii-", status="incomplete_core",
                        source="GSE92742", rank="")
        outcome = p.annotate(unscored, 0, "conflicting_structure", None, None)
        self.assertEqual(outcome["top_ten"], "")
        self.assertEqual(set(outcome["rna_limits"].split("|")),
                         {"identity_hold", "inferred", "incomplete_core"})
        member = dict(unscored, source="Ginkgo-ReFRAME", coverage="thresholded", status="membership_only")
        self.assertEqual(set(p.limits(member, "study_id_only", None)), {"non_neural", "membership_only"})

    def test_exact_context_and_unique_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = dict(self.row, **{k: self.control[k] for k in p.SCOPE})
            data.update(context="wrong", program=self.control["program"])
            cards = {p.row_key(self.control): self.control}
            header = list(data)
            fda = b"source\tcompound_id\tcompound\tfda_status\tlookup_name\tname_origin\tshared_name_keys\n"
            fda += b"GSE110256\tGSM2983423\tPregabalin\trx_or_otc\tPREGABALIN\tliteral\t2\n"
            for context in ("wrong", "DIV21"):
                data.update(context=context, rank="1", weakest_rank="1")
                dest = root / context
                dest.mkdir()
                with (root / "compounds.tsv").open("w") as f:
                    writer = csv.DictWriter(f, fieldnames=header, delimiter="\t")
                    writer.writeheader()
                    writer.writerow(data)
                with (root / "profiles.tsv").open("w") as f:
                    keys = list(p.SCOPE) + ["unit_type", "v1_robust", "v1_fail"]
                    writer = csv.DictWriter(f, fieldnames=keys, delimiter="\t", extrasaction="ignore")
                    writer.writeheader()
                    writer.writerow(dict(data, unit_type="exposure", v1_robust="0", v1_fail="activity"))
                if context == "wrong":
                    with self.assertRaises(ValueError):
                        p.overlay(root, dest, {}, fda, cards)
                else:
                    p.overlay(root, dest, {}, fda, cards)
                    self.assertEqual(p.gc.read(dest / "decisions.json")[0]["rna"], data)

    def test_receipt_detects_output_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in p.OUTPUTS:
                (root / name).write_text("original")
            receipt = root / "receipt.json"
            p.gc.save(receipt, dict(outputs={name: p.gc.digest(root / name) for name in p.OUTPUTS}))
            trusted = p.gc.digest(receipt)
            p.verify(root, trusted)
            (root / "decisions.json").write_text("changed")
            with self.assertRaises(ValueError):
                p.verify(root, trusted)


if __name__ == "__main__":
    unittest.main(verbosity=2)
