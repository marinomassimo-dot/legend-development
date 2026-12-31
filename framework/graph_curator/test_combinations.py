"""Small fixtures for the public combination review and read-only access."""
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from agent_access import Atlas
from combinations import DIMENSIONS, DIRECTORY, read_reviews, render, clock_label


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

    def test_ranking_times(self):
        self.assertIn("2026-12-27 00:25:19 CET", clock_label("2026-12-26T23:25:19Z"))
        self.assertIn("2026-06-02 14:30:00 CEST", clock_label("2026-06-02T12:30:00+00:00"))
        with self.assertRaises(ValueError):
            clock_label("2026-06-02T12:30:00")
        self.assertIsNone(read_reviews(self.root, "r", self.nodes)["updated_at"])

    def profiled(self):
        rows = deepcopy(self.rows)
        for r in rows:
            profile = {k: {"basis": "Gap", "note": "Unknown <response>"} for k in DIMENSIONS}
            profile.update(group="Control", timing="Late", comparison="Compare singles")
            r.update(functional_profile=profile, change="Stable", reason="Consistent")
        return rows

    def test_profile_covers_holds_and_exact_omissions(self):
        rows = self.profiled()
        self.write(2, rows)
        report = read_reviews(self.root, "r", self.nodes)
        triple = report["ranking"][2]
        self.assertEqual([x["id"] for x in triple["omissions"]], ["ab", "ac", None])
        page = render(report, self.nodes)
        self.assertEqual(page.count("Timing precision"), 4)
        self.assertIn("Unknown &lt;response&gt;", page)
        self.assertIn("B + C · No separate entry", page)
        self.assertIn("Rank moved up", page)
        for name in (*DIMENSIONS, "comparison", "group", "timing"):
            bad = deepcopy(rows)
            del bad[-1]["functional_profile"][name]
            self.write(2, bad)
            with self.assertRaisesRegex(ValueError, "cd:"):
                read_reviews(self.root, "r", self.nodes)
        self.write(2, rows)
        self.write(3, [dict(r, change="Stable", reason="Unchanged") for r in self.rows])
        with self.assertRaises(ValueError):
            read_reviews(self.root, "r", self.nodes)

    def test_delivery_is_separate_and_matches_source(self):
        folder = self.folder / "delivery"
        folder.mkdir()
        file = folder / "2026-01-01.json"
        part = dict(form="Form", route="Oral", evidence="CSF", exposure="Low",
                    bottleneck="Unknown", pediatric="Unknown", sources=["ref"])
        view = dict(method=dict(version=file.stem, base="Base", rule="Rule", delivery="Limit",
                                ranking="Rank", limitations="Limits", sensitivity="Sensitive"),
                    sources={"ref": dict(url="https://example.org/", locator="Table", note="Context")},
                    components={key: part for key in "ABCD"}, rows=[])
        for i, rank, tier in [(2, 1, "A"), (0, 2, "B"), (1, 2, "B"), (3, None, "H")]:
            row = self.rows[i]
            view["rows"].append(dict(id=row["id"], components=row["components"], base_rank=row["rank"],
                                     rank=rank, tier=tier, reason="Review", delivery="CSF", test="Check"))
        file.write_text(json.dumps(view))
        result = read_reviews(self.root, "r", self.nodes)
        self.assertIn("combo-delivery", render(result, self.nodes))
        stamp = "2026-01-01T22:17:23Z"
        view["method"]["updated_at"] = stamp
        file.write_text(json.dumps(view))
        result = read_reviews(self.root, "r", self.nodes)
        self.assertEqual(result["updated_at"], stamp)
        self.assertIn("Galeno", render(result, self.nodes))
        self.assertIn("23:17:23 CET", render(result, self.nodes))
        for bad in ["2026-01-02T22:17:23Z", "2026-01-01"]:
            view["method"]["updated_at"] = bad
            file.write_text(json.dumps(view))
            with self.assertRaises(ValueError):
                read_reviews(self.root, "r", self.nodes)
        view["method"]["updated_at"] = stamp
        file.write_text(json.dumps(view))
        (self.root / "combinations.json").write_text(json.dumps(result))
        atlas = Atlas(self.root)
        self.assertEqual(atlas.ranks("combinations", 1)["ranking"][0]["id"], "ab")
        record = atlas.ranks("resilience", 1, "delivery")["ranking"][0]
        self.assertEqual((record["id"], record["rank"], record["base_rank"]), ("abc", 1, 3))
        self.assertEqual(atlas.ranks("combinations", 1, "access and feasibility", 3)["ranking"][0]["rank"], None)
        view["rows"][0].update(mechanism_band=0, delivery_penalty=0, mechanism_change="Baseline",
                               impact="Same exposure", delivery_history=[
                                   dict(edition=1, prior=None, rank=1, status="New", impact="Exposure only")])
        file.write_text(json.dumps(view))
        self.assertIn("Exposure only", render(read_reviews(self.root, "r", self.nodes), self.nodes))
        for i, delta in [(0, dict(mechanism_change="Weakened")), (0, dict(delivery_penalty=1)),
                         (0, dict(id="ab")), (1, dict(rank=3)), (0, dict(components=["A","B"])),
                         (3, dict(rank=4, tier="C")), (0, dict(base_rank=2))]:
            bad = deepcopy(view)
            bad["rows"][i].update(delta)
            file.write_text(json.dumps(bad))
            with self.assertRaises(ValueError):
                read_reviews(self.root, "r", self.nodes)

    def test_delivery_uses_its_own_predecessor_and_the_same_profile(self):
        folder = self.folder / "delivery"
        folder.mkdir()
        part = dict(form="Form", route="Oral", evidence="CSF", exposure="Low",
                    bottleneck="Unknown", pediatric="Unknown", sources=["ref"])
        view = dict(method={}, sources={"ref": dict(url="https://example.org/", locator="Fig", note="Context")},
                    components={key: part for key in "ABCD"}, rows=[])
        for i, rank, tier in [(2, 1, "A"), (0, 2, "B"), (1, 2, "B"), (3, None, "H")]:
            row = self.rows[i]
            view["rows"].append(dict(id=row["id"], components=row["components"], base_rank=row["rank"],
                                     rank=rank, tier=tier, reason="Review", delivery="CSF", test="Check"))
        for day in (1, 2):
            f = folder / f"2026-01-0{day}.json"
            if day == 2:
                self.write(day, self.profiled())
                for item in view["rows"]:
                    item.update(previous_delivery_rank=item["rank"], previous_tier=item["tier"])
            view["method"]["version"] = f.stem
            f.write_text(json.dumps(view))
        result = read_reviews(self.root, "r", self.nodes)
        (self.root / "combinations.json").write_text(json.dumps(result))
        a = Atlas(self.root)
        base = a.ranks("combinations", 4)["ranking"][2]
        adjusted = a.ranks("combinations", 1, "delivery")["ranking"][0]
        self.assertEqual(base["functional_profile"], adjusted["functional_profile"])
        self.assertEqual((adjusted["previous_rank"], adjusted["previous_base_rank"]), (1, 3))
        view["rows"][0]["previous_delivery_rank"] = 3
        f.write_text(json.dumps(view))
        with self.assertRaisesRegex(ValueError, "previous delivery rank"):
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
