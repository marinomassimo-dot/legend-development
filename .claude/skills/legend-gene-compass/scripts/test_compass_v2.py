"""Synthetic fixtures only. No comparisons with external rankings."""
import argparse
import csv
from pathlib import Path
import tempfile
import unittest

import compass_v2 as gc


class Projections(unittest.TestCase):
    def setUp(self):
        self.plan = gc.read(gc.CONFIG)
        self.meta = dict(zip(gc.META, ["p", "id", "sample", "test", "cells", "1", "8h"]))
        self.genes = {g: (1, "measured") for g in ("KCNC1", "GAD1", "SLC32A1")}
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        self.path = self.folder / "screen.tsv"

    def profile(self, genes=None, program="inhibition", **meta):
        return gc.evaluate(dict(self.meta, **meta), genes or self.genes, self.plan, program, {})

    def write(self, records):
        with self.path.open("w", newline="") as f:
            w = gc.writer(f, gc.LONG)
            for gene, value in records:
                w.writerow(dict(self.meta, gene=gene, effect=value, evidence="measured"))

    def test_down_and_conflict(self):
        program = self.plan["programs"]["inhibition"]
        program.update(up=["KCNC1"], down=["GAD1"])
        gc.check(self.plan)
        self.assertEqual(self.profile()["score"], 0)
        program["up"].append("GAD1")
        with self.assertRaises(ValueError):
            gc.check(self.plan)
        program["up"] = ["NPY"]
        with self.assertRaises(ValueError):
            gc.check(self.plan)

    def test_sparse_and_missing(self):
        genes = {g: (1, "membership") for g in self.genes}
        self.assertIsNone(self.profile(genes)["score"])
        del self.genes["GAD1"]
        self.assertEqual(self.profile()["basis"], "incomplete_core")
        self.assertIsNone(self.profile()["score"])
        self.assertIn("GAD1", self.profile()["missing"])

    def test_margin_cannot_reward_suppression(self):
        background = self.plan["programs"]["plasticity"]["background"]
        shifts = {g: (-9, "measured") for g in background}
        shifts.update(ARC=(-1, "inferred"), EGR1=(-1, "measured"))
        row = self.profile(shifts, "plasticity")
        self.assertEqual((row["margin"], row["score"]), (8, -1))
        del shifts["NPAS4"]
        self.assertEqual(self.profile(shifts, "plasticity")["basis"],
                         "inferred_input_partial_background")
        del shifts["EGR3"]
        self.assertIsNone(self.profile(shifts, "plasticity")["score"])

    def test_repeats_are_not_extra_votes(self):
        low = {g: (-3, "measured") for g in self.genes}
        primary, repeat, other = self.profile(), self.profile(low), self.profile(low, dose="2")
        row = gc.collapse([primary, primary, primary, repeat, other])
        self.assertEqual((row["conditions"], row["score"]), (2, -1))
        self.assertEqual((row["sign_conflict"], row["within_condition_conflict"], row["omit_flip"]),
                         (1, 1, 1))
        self.assertIsNone(gc.collapse([primary])["omit_flip"])

    def test_ties_and_worst_rank(self):
        groups = {}
        for name, effect in [("A", 2), ("B", 2), ("C", -1)]:
            row = self.profile({g: (effect, "measured") for g in self.genes}, compound_id=name)
            groups[("test", name)] = [row]
        groups[("test", "C")].append(self.profile(
            {g: (3, "measured") for g in self.genes}, dose="other", compound_id="C"))
        _, ordered = next(gc.ordered(groups))
        self.assertEqual([(x["rank"], x["weakest_rank"]) for x in ordered],
                         [(1, 2), (1, 2), (3, 3)])

    def test_input_rejection(self):
        for bad in ([("A", 0), ("A", 1)], [("A", "nan")], [("A", -666)], [("A", "inf")]):
            self.write(bad)
            with self.assertRaises(ValueError):
                list(gc.long_profiles(self.path))
        self.meta["source"] = "GSE110256"
        self.write([("B", 1)])
        with self.assertRaises(ValueError):
            list(gc.long_profiles(self.path))

    def test_provenance(self):
        self.meta["source"] = "GSE70138"
        self.write([("B", 1)])
        with self.assertRaises(ValueError):
            list(gc.long_profiles(self.path))
        prov = Path(str(self.path) + ".provenance.tsv")
        with prov.open("w") as stream:
            w = gc.writer(stream, gc.META + ["measured", "inferred"])
            w.writerow(dict(self.meta, measured=1, inferred=0))
            w.writerow(dict(self.meta, profile_id="missing", measured=0, inferred=0))
        with self.assertRaisesRegex(ValueError, "coverage"):
            list(gc.long_profiles(self.path))

    def test_lock_replay_and_tamper(self):
        self.write([(g, 1) for g in self.genes])
        args = argparse.Namespace(cortex=None, input=[self.path], plan=gc.CONFIG,
                                  lock=self.folder / "plan.json", out=self.folder / "one")
        gc.save(args.lock, gc.manifest(args))
        pinned = gc.run(args)
        with self.assertRaises(ValueError):
            gc.run(args)
        gc.verify(args.out, pinned)
        with (args.out / "compounds.tsv").open() as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        self.assertEqual([x["rank"] for x in rows if x["rank"]], ["1"])
        (args.out / "audit.json").write_text("{}")
        with self.assertRaises(ValueError):
            gc.verify(args.out, pinned)
        args.out = self.folder / "two"
        self.assertEqual(gc.run(args), pinned)
        self.write([("A", 2)])
        with self.assertRaisesRegex(ValueError, "changed"):
            gc.run(args)


if __name__ == "__main__":
    unittest.main(verbosity=2)
