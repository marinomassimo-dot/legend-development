"""Small synthetic replays. No scientific data or remote services."""
import hashlib
import json
import math
from pathlib import Path
import subprocess
import tempfile
import unittest

import loop4_checks as checks


class Checks(unittest.TestCase):
    def test_equal_shapes_are_insufficient_and_each_endpoint_is_calibrated(self):
        axes = (("row", 2), ("column", 2))
        ref = dict(axes=axes, reference_axes=axes, settings={"sd": 50},
                   reference_settings={"sd": 50}, atol=.01, observed=1., expected=1.)
        checks.baseline("first", **ref)
        for change in (dict(axes=axes[::-1]), dict(axes=axes[:1]), dict(settings={"sd": 40}),
                       dict(observed=2.35), dict(observed=float("nan"))):
            with self.assertRaises(ValueError):
                checks.baseline("second", **(ref | change))

    def test_feature_scale_rejects_repeated_transform_before_thresholding(self):
        raw = {"a": 0, "b": 3, "c": 15}
        once = {k: math.log1p(v) for k, v in raw.items()}
        twice = {k: math.log1p(v) for k, v in once.items()}
        self.assertEqual([sum(v > 1 for v in m.values()) for m in (once, twice)], [2, 1])
        self.assertEqual(checks.feature_scale(raw, once, transform=math.log1p, atol=0), 3)
        for wrong in (twice, {"b": once["b"]}, once | {"c": math.nan}):
            with self.assertRaises(ValueError):
                checks.feature_scale(raw, wrong, transform=math.log1p, atol=0)

    def test_same_group_label_can_hide_different_weighting(self):
        # Same group and row IDs, but pooling gives the larger unit more weight.
        units = ((0, 0, 0), (8,))
        pooled = sum(map(sum, units)) / sum(map(len, units))
        equal = sum(sum(u) / len(u) for u in units) / len(units)
        self.assertEqual((pooled, equal), (2, 4))
        ref = dict(axes=(("group", 1),), reference_axes=(("group", 1),),
                   settings=("row", "unit", "group"), reference_settings=("row", "unit", "group"),
                   observed=equal, expected=equal, atol=0)
        checks.baseline("contrast", **ref)
        for change in (dict(observed=pooled), dict(settings=("row", "group"))):
            with self.assertRaises(ValueError):
                checks.baseline("contrast", **(ref | change))

    def test_endpoint_preserves_multiplicity_and_flags_only_full_row_repeats(self):
        # Both columns have the same set of values but different counts.
        rows = [(1, 2), (1, 2), (2, 1)]
        result = checks.endpoint_audit([10, 20], rows, [1, 2, 1], label=20)
        self.assertEqual(result, dict(matches=[10], unique_label_match=False,
                                      repeated_rows=[[0, 1]]))
        tied = checks.endpoint_audit([10, 20], [(1, 2), (2, 1)], [2, 1], label=20)
        self.assertEqual(tied, dict(matches=[10, 20], unique_label_match=False, repeated_rows=[]))
        exact = checks.endpoint_audit([10, 20], rows, [2, 1, 2], label=20)
        self.assertTrue(exact["unique_label_match"])
        self.assertEqual(checks.endpoint_audit([10, 20], rows, [1, 2], label=20)["matches"], [])
        for bad in ([(1,)], [(1, float("nan"))], []):
            with self.assertRaises(ValueError):
                checks.endpoint_audit([10, 20], bad, [1], label=20)

    def test_paired_support_requires_both_arms_within_the_same_key(self):
        keys = [("a", 1), ("a", 2)]
        rows = list(zip(keys * 2, [0, 1, 0, 1]))
        self.assertEqual(checks.paired_support(rows, arms=(0, 1)),
                         dict(by_key={keys[0]: (2, 0), keys[1]: (0, 2)}, mixed=[]))
        mixed = list(zip(keys * 2, [0, 1, 1, 0]))
        self.assertEqual(checks.paired_support(mixed, arms=(0, 1))["mixed"], keys)
        for invalid in ([], [(None, 0)], [(keys[0], 2)]):
            with self.assertRaises(ValueError):
                checks.paired_support(invalid, arms=(0, 1))
        with self.assertRaises(ValueError):
            checks.paired_support(rows, arms=(0, 0))

    def test_selection_before_adjustment(self):
        values = dict(before=1.094, restricted=1.003, after=1.)
        d = checks.selection(range(40), range(33), reversed(range(33)), **values)
        self.assertAlmostEqual(d["attrition"], -.091)
        self.assertAlmostEqual(d["adjustment"], -.003)
        for wrong in (range(1, 34), [0]*33):
            with self.assertRaises(ValueError):
                checks.selection(range(40), range(33), wrong, **values)

    def test_group_restriction_can_mask_opposite_profile_selection(self):
        pool = [("a", 1), ("a", 2), ("b", 1), ("c", 1)]
        kept = [("a", 1), ("b", 1)]
        values = dict(before=2, group_only=-1, restricted=1, after=1.5, neutral=0)
        d = checks.selection(pool, kept, reversed(kept), **values)
        self.assertEqual((d["groups"], d["retained_groups"], d["profiles_in_retained_groups"]),
                         (3, 2, 3))
        self.assertEqual((d["group_shift"], d["profile_shift"], d["adjustment"]), (-3, 2, .5))
        self.assertEqual(d["group_shift"] + d["profile_shift"], d["attrition"])
        self.assertEqual(d["reversals"], ["groups", "profiles"])
        with self.assertRaises(ValueError):
            checks.selection("abc", "ab", "ab", **values)
        with self.assertRaises(ValueError):
            checks.selection(pool, kept, kept, **(values | {"group_only": float("nan")}))

    def test_reversal_stage_depends_on_scale_and_ties(self):
        def stages(before, restricted, after, neutral):
            return checks.selection("abc", "ab", "ba", before=before, restricted=restricted,
                                    after=after, neutral=neutral)["reversals"]
        self.assertEqual(stages(1, -2, -1, 0), ["selection"])
        self.assertEqual(stages(.8, .9, 1.1, 1), ["adjustment"])
        self.assertEqual(stages(1, -1, 1, 0), ["selection", "adjustment"])
        self.assertEqual(stages(.8, 1., 1.1, 1), [])
        with self.assertRaises(ValueError):
            stages(1, -2, -1, float("nan"))

    def test_reused_blocks_do_not_establish_fresh_export_coverage(self):
        def digest(data):
            return hashlib.sha256(data).hexdigest()

        expected = {"a": digest(b"first"), "b": digest(b"second")}
        saved = {"input": digest(b"input"), "output": expected["a"]}
        current = {"input": digest(b"input"), "output": digest(b"first")}
        self.assertEqual(checks.replay_blocks(saved, current)["status"], "complete")
        for key in saved:
            altered = current | {key: digest(b"changed")}
            self.assertEqual(checks.replay_blocks(saved, altered)["changed"], [key])
        fresh = {"b": expected["b"]}
        self.assertEqual(checks.replay_blocks(expected, fresh)["missing"], ["a"])
        all_blocks = fresh | {"a": saved["output"]}
        self.assertEqual(checks.replay_blocks(expected, all_blocks)["status"], "complete")
        exports = checks.coverage("exports", ["summary", "audit"], ["summary"],
                                  required=[], available=[])
        self.assertEqual((exports["status"], exports["checked"], exports["total"]),
                         ("partial", 1, 2))

    def test_full_table_can_hide_missing_or_changed_blocks(self):
        table = checks.coverage("summary", [1], [1], required=[], available=[])
        self.assertEqual(table["status"], "complete")
        a, b = (hashlib.sha256(data).hexdigest() for data in (b"first", b"second"))
        expected = {"a": a, "b": b}
        self.assertEqual(checks.replay_blocks(expected, {"a": a}),
                         dict(status="partial", missing=["b"], changed=[]))
        self.assertEqual(checks.replay_blocks(expected, {"a": b}),
                         dict(status="mismatch", missing=["b"], changed=["a"]))
        self.assertEqual(checks.replay_blocks(expected, expected.copy())["status"], "complete")
        for invalid in ({"c": a}, {"a": "truncated"}):
            with self.assertRaises(ValueError):
                checks.replay_blocks(expected, invalid)

    def test_byte_matches_are_not_populated_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = {"data": b"id\tvalue\n1\t0\n", "audit": b"id\tvalue\n\n\t\n",
                    "quoted": b'"two\nlines"\tvalue\n', "empty": b""}
            paths = {key: Path(tmp, key) for key in data}
            expected = {key: hashlib.sha256(raw).hexdigest() for key, raw in data.items()}
            for key, path in paths.items():
                path.write_bytes(data[key])
            result = checks.replay_tables(expected, paths)
            self.assertEqual(result["byte_check"]["status"], "complete")
            self.assertEqual(result["populated"], ["data"])
            self.assertEqual(result["header_only"], ["audit", "quoted"])
            self.assertEqual(result["empty"], ["empty"])
            paths["audit"].write_bytes(b"id\tvalue\r\n")
            paths["empty"] = Path(tmp, "absent")
            result = checks.replay_tables(expected, paths)
            self.assertEqual(result["byte_check"], dict(status="mismatch",
                             changed=["audit"], missing=["empty"]))
            self.assertEqual(result["header_only"], ["quoted"])
            with self.assertRaises(ValueError):
                checks.replay_tables(expected, paths | {"new": paths["data"]})

    def test_coverage_per_table(self):
        def replay(keys, columns):
            return checks.coverage("summary", range(196), keys,
                                   required=["time", "gap"], available=columns)
        self.assertEqual(replay(range(136), []), dict(table="summary", status="partial",
                         checked=136, total=196, missing=["gap", "time"]))
        self.assertEqual(replay(range(196), ["gap"])["status"], "partial")
        self.assertEqual(replay(range(196), ["time", "gap"])["status"], "complete")
        for keys in ([1, 1], [196]):
            with self.assertRaises(ValueError):
                replay(keys, [])

    def test_replay_inventory_stays_fixed_as_outputs_arrive(self):
        outputs = {"a", "b"}
        expected = frozenset(outputs)
        outputs.add("later")
        fresh = {"a"}

        def replay():
            return checks.coverage("files", expected, fresh, required=["cache"], available=["cache"])

        self.assertEqual(replay()["status"], "partial")
        fresh.add("b")
        self.assertEqual(replay()["status"], "complete")
        self.assertEqual(outputs - expected, {"later"})
        fresh.update(outputs)
        with self.assertRaises(ValueError):
            replay()

    def test_finding_ids_before_creation_and_after_collection(self):
        with tempfile.TemporaryDirectory() as tmp:
            old, a, b = [Path(tmp, name + ".finding.json") for name in ("old", "a", "b")]
            old.write_text(json.dumps(dict(id="prior", withdrawn=True)))
            self.assertEqual(checks.check_new_findings([(a, "left"), (b, "right")], [old]), 2)
            for batch in ([(a, " prior ")], [(a, "left"), (b, "left")],
                          [(a, "left"), (a, "right")], [(old, "new")]):
                with self.assertRaises(ValueError):
                    checks.check_new_findings(batch, [old])
            self.assertFalse(a.exists() or b.exists())
            self.assertEqual(checks.check_findings([old]), 0)
            a.write_text(json.dumps(dict(id=" prior ", superseded_by="other")))
            with self.assertRaisesRegex(ValueError, "duplicate finding ID"):
                checks.check_findings([old, a])

    def test_preflight_requires_declared_pmid_anywhere_in_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp, "summary.md")
            path = src.with_suffix(".finding.json")

            def check(citation, pmid="12345678"):
                src.write_text("result\n" + citation, encoding="utf-8")
                blob = subprocess.check_output(["git", "hash-object", src.name], cwd=tmp, text=True)
                row = dict(id="test", source=src.name, source_blob=blob.strip(), line=1, pmid=pmid)
                path.write_text(json.dumps(row), encoding="utf-8")
                return checks.check_findings([path])

            self.assertEqual(check("PMID 99999999, pmid# 12345678"), 1)
            self.assertEqual(check("PMID: 12345678", " 12345678 "), 1)
            for citation in ("DOI: 10.0000/12345678", "12345678", "PMID 99999999", "PMID 123456789"):
                with self.subTest(citation=citation), self.assertRaisesRegex(ValueError, "PMID"):
                    check(citation)
            for invalid in (None, 12345678, ""):
                with self.assertRaisesRegex(ValueError, "PMID"):
                    check("PMID 12345678", invalid)

    def test_preflight_before_git_add(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp, "summary.md")
            src.write_text("row")
            path = Path(tmp, "test.finding.json")
            blob = subprocess.check_output(["git", "hash-object", src.name], cwd=tmp, text=True)
            row = dict(id="test", source=src.name, source_blob=blob.strip(), line=1,
                       evidence_sets=["panel-1"])
            path.write_text(json.dumps(row))
            self.assertEqual(checks.check_findings([path]), 1)
            for change in (dict(evidence_sets=["a.b"]), dict(line=0), dict(source_blob="bad")):
                path.write_text(json.dumps(row | change))
                with self.assertRaises(ValueError):
                    checks.check_findings([path])


if __name__ == "__main__":
    unittest.main(verbosity=2)
