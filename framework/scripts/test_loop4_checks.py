"""Small synthetic replays. No scientific data or remote services."""
import json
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

    def test_selection_before_adjustment(self):
        values = dict(before=1.094, restricted=1.003, after=1.)
        d = checks.selection(range(40), range(33), reversed(range(33)), **values)
        self.assertAlmostEqual(d["attrition"], -.091)
        self.assertAlmostEqual(d["adjustment"], -.003)
        for wrong in (range(1, 34), [0]*33):
            with self.assertRaises(ValueError):
                checks.selection(range(40), range(33), wrong, **values)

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
