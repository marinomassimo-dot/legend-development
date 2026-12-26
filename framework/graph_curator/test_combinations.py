"""Small fixtures for the public combination review and read-only access."""
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from agent_access import Atlas
from combinations import DIRECTORY, read_reviews, render


class CombinationReviewTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / DIRECTORY
        self.folder.mkdir(parents=True)
        self.nodes = {"finding:a": {"label": "A < B"}}
        self.rows = [
            dict(id=key, components=names, rank=rank, evidence="Proposed combination",
                 mechanism="A & B", assessment="Initial case", limit="Uncertain", test="Compare",
                 findings=["a"], papers=["123456"])
            for key, names, rank in (("ab", ["A","B"], 1), ("ac", ["A","C"], 1),
                                     ("abc", ["A","B","C"], 3), ("cd", ["C","D"], None))
        ]
        self.write(1, self.rows)

    def write(self, day, rows):
        (self.folder / f"2026-01-{day:02d}.json").write_text(json.dumps(rows))

    def test_baseline_ties_hold_links(self):
        report = read_reviews(self.root, "r", self.nodes)
        self.assertEqual([r["rank"] for r in report["ranking"]], [1,1,3,None])
        self.assertEqual({r["change"] for r in report["ranking"]}, {"Baseline"})
        page = render(report, self.nodes)
        self.assertIn("A &lt; B", page)
        self.assertIn("finding%3Aa", page)
        self.assertIn("3 ranked · 1 on hold", page)
        self.assertNotIn("COMBINATION_ROWS", page)

    def test_reassessment_independent_of_rank_movement(self):
        second = [dict(r, change="Stable", reason="No new comparator") for r in self.rows]
        second[1]["rank"] = 2
        second[0].update(change="Strengthened", reason="New independent comparison")
        second.insert(0,dict(self.rows[3], id="ad", components=["A","D"]))
        self.write(2, second)
        review = read_reviews(self.root, "r", self.nodes)
        a,b,_,new,held = review["ranking"]
        self.assertEqual((a["change"], a["previous_rank"], a["rank"]), ("Strengthened",1,1))
        self.assertEqual((b["change"], b["previous_rank"], b["rank"]), ("Stable",1,2))
        self.assertEqual(new["change"], "New")
        self.assertEqual(held["history"][0]["reviewed"], "2026-01-01")
        (self.root / "combinations.json").write_text(json.dumps(review))
        reader = Atlas(self.root)
        result = reader.ranks("combinations", 2, offset=1)
        self.assertEqual(result["ranking"][0]["id"], "ac")
        self.assertEqual(result["total"], 5)
        with self.assertRaises(ValueError):
            reader.ranks("resilience", 1, "access and feasibility")

    def test_exclude_single_duplicate_gap_and_missing_evidence(self):
        for delta in [dict(components=["A"]), dict(components=["A","A"]),
                      dict(components=["C","A"]), dict(findings=["missing"]),
                      dict(id="abc"), dict(rank=8), dict(papers=[]), dict(test=" ")]:
            with self.subTest(delta=delta):
                rows = deepcopy(self.rows)
                rows[0].update(delta)
                self.write(1, rows)
                with self.assertRaises(ValueError):
                    read_reviews(self.root, "r", self.nodes)

    def test_intraday_sequence_and_types_keep_identity(self):
        rows = [dict(r, change="Carried forward", reason="Outside review",
                     component_types=["experimental probe"] * len(r["components"])) for r in self.rows]
        path = self.folder / "2026-01-01.02.json"
        path.write_text(json.dumps(rows))
        result = read_reviews(self.root, "r", self.nodes)
        row = result["ranking"][0]
        self.assertEqual(row["label"], "A (experimental probe) + B (experimental probe)")
        self.assertEqual((row["edition"], row["history"][0]["edition"]), (2,1))
        self.assertIn("review 2", render(result, self.nodes))
        rows[0]["component_types"].pop()
        path.write_text(json.dumps(rows))
        with self.assertRaises(ValueError):
            read_reviews(self.root, "r", self.nodes)

    def test_history_cannot_be_silently_removed_or_inferred(self):
        self.write(2, self.rows)
        with self.assertRaises(ValueError):
            read_reviews(self.root, "r", self.nodes)
        self.write(2, [dict(r,change="Stable",reason="No new test") for r in self.rows[:3]])
        with self.assertRaises(ValueError):
            read_reviews(self.root, "r", self.nodes)


if __name__ == "__main__":
    unittest.main(verbosity=2)
