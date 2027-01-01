"""Focused regressions for the decision history of combination reviews."""
import json
from pathlib import Path
import unittest

from memory_turns import turning_points


def event(edition, rank=3, **changes):
    return dict({"reviewed": "2026-12-31", "edition": edition, "rank": rank,
                 "change": "Stable", "reason": "Same question", "assessment": "Open",
                 "test": "Compare both singles", "limit": "Unknown uptake"}, **changes)


class TurningPoints(unittest.TestCase):
    def test_glutamine_pyruvate(self):
        folder = Path(__file__).resolve().parents[2] / "disease-models/wwox/research/resilience_combinations"
        key = "gln-pyruvate"
        events = []
        for version in ("2026-12-30.04", "2026-12-30.05", "2026-12-31.18", "2026-12-31.19"):
            science = json.loads((folder / (version + ".json")).read_text())
            delivery = json.loads((folder / "delivery" / (version + ".json")).read_text())
            row = next(item for item in science if item["id"] == key)
            day, number = version.split(".")
            events.append(dict(row, reviewed=day, edition=int(number),
                               updated_at=delivery["method"]["updated_at"]))
        row = dict(events[-1], history=events[:-1])
        result = turning_points(dict(ranking=[row], delivery=delivery), row, 0, 30)
        moves = [item for item in result["items"] if item.get("rank_changed")]
        self.assertEqual([(i["previous_rank"], i["rank"], i["change"]) for i in moves],
                         [(24, 3, "Strengthened"), (23, 24, "Carried forward")])
        self.assertIn("during-train failure", moves[0]["reason"])
        self.assertIn("cycle 282", moves[1]["reason"])
        self.assertEqual(moves[1]["history_offset"], 2)
        self.assertIn("delivery", moves[1]["missing"])
        self.assertEqual(moves[1]["previous_edition"]["edition"], 4)
        self.assertEqual(moves[0]["delivery"]["tier"], "C")
        self.assertIn("same exposure constraint", moves[0]["delivery"]["impact"])
        self.assertIn("uptake", moves[0]["limit"])
        self.assertIn("both singles", moves[0]["test"])

    def test_exact_delivery_at_move_and_preview(self):
        import tempfile
        from combinations import DIRECTORY, review_changes
        from consultation import history_limits
        folder = Path(__file__).resolve().parents[2] / DIRECTORY
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/"delivery").mkdir()
            events = []
            for version in ("2026-12-30.04", "2026-12-30.05", "2026-12-31.18", "2026-12-31.19"):
                name = version + ".json"
                row, = [r for r in json.loads((folder/name).read_text()) if r["id"] == "gln-pyruvate"]
                (root/name).write_text(json.dumps([row]))
                source = json.loads((folder/"delivery"/name).read_text())
                source["rows"] = [r for r in source["rows"] if r["id"] == row["id"]]
                (root/"delivery"/name).write_text(json.dumps(source))
                day, n = version.split(".")
                events.append(dict(row, reviewed=day, edition=int(n), updated_at=source["method"]["updated_at"]))
            row = dict(events[-1], history=events[:-1])
            report = dict(ranking=[row], delivery=source)
            report["consultation_history"] = history_limits(root, report)
            points = turning_points(report, row, 0, 1)
            latest, earlier = points["recent_rank_changes"]
            before, after = earlier["delivery"], latest["delivery"]
            self.assertEqual((before["previous_rank"], before["rank"], before["previous_tier"], before["tier"]),
                             (16, 17, "D", "D"))
            self.assertEqual((after["previous_rank"], after["rank"], after["previous_tier"], after["tier"]),
                             (17, 7, "D", "C"))
            self.assertEqual(before["delivery_penalty"], after["delivery_penalty"])
            self.assertEqual(before["source"], (DIRECTORY/"delivery/2026-12-30.05.json").as_posix())
            self.assertIn("preceding tie", earlier["delivery_impact"])
            self.assertIn("same exposure constraint", latest["delivery_impact"])
            preview = review_changes(report, row)
            for summary in (earlier, latest):
                self.assertEqual(preview.count(summary["delivery_impact"]), 1)
            self.assertIn("16 → 17", preview)
            self.assertTrue(all(x.count("Delivery · ") <= 1 for x in preview.split("<li>")))

    def test_both_orders_and_delivery_only_turns_from_original_editions(self):
        import tempfile
        from collections import Counter
        from combinations import DIRECTORY, review_changes
        from consultation import history_limits
        folder = Path(__file__).resolve().parents[2] / DIRECTORY
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "delivery").mkdir()
            history = {}
            for n in (4, 5, 6):
                name = f"2026-12-30.{n:02}.json"
                for sub in (Path(), Path("delivery")):
                    (root / sub / name).write_bytes((folder / sub / name).read_bytes())
                source = json.loads((root / "delivery" / name).read_text())
                stamp = source["method"]["updated_at"]
                for r in json.loads((root / name).read_text()):
                    history.setdefault(r["id"], []).append(dict(
                        r, reviewed="2026-12-30", edition=n, updated_at=stamp))
                if n == 5:
                    expected = {r["id"]: r for r in source["rows"]}
                    target = stamp
            rows = [dict(series[-1], history=series[:-1]) for series in history.values()]
            report = dict(ranking=rows)
            report["consultation_history"] = history_limits(root, report)
            counts = Counter()
            for row in rows:
                points = turning_points(report, row, 0, 1)
                changes = points["recent_rank_changes"] + points.get("recent_delivery_only_changes", [])
                turns = [r for r in changes if r["updated_at"] == target]
                if not turns:
                    continue
                turn, = turns
                d = turn["delivery"]
                raw = expected[row["id"]]
                self.assertEqual(d["impact"], raw["impact"])
                self.assertEqual(d["previous_rank"], raw["previous_delivery_rank"])
                self.assertEqual(d["rank"], raw["rank"])
                counts[turn["rank_changed"], d["rank_changed"]] += 1
                block, = [e for e in review_changes(report, row).split("<li>") if target in e]
                self.assertEqual(block.count("Delivery · "), 1)
                self.assertIn(raw["impact"], block)
                self.assertEqual("16 → 17" in block.split("Delivery · ")[1], d["rank_changed"])
                self.assertEqual("Mechanism " in block, turn["rank_changed"])
            self.assertEqual(counts, {(True, True): 18, (True, False): 6, (False, True): 3})

    def test_no_inheritance_from_wrong_or_ambiguous_delivery_edition(self):
        from consultation import _delivery_at_move
        from combinations import DIRECTORY
        from memory_turns import _at_move
        stamp = "2026-12-30T00:50:35Z"
        path = DIRECTORY/"2026-12-30.05.json"
        base = dict(id="ab", components=["A", "B"], rank=2, updated_at=stamp, edition=5)
        method = dict(source=path.as_posix(), version=path.stem, updated_at=stamp)
        side = dict(id="ab", components=base["components"], base_rank=2, rank=7, tier="C")
        def join(rows, meta=method, current=base):
            archived = _delivery_at_move(path, dict(rows=rows, method=meta), base, stamp)
            return _at_move(archived, current, None)
        self.assertEqual(join([side])[1], "absent")
        self.assertEqual(join([dict(side, impact=None)])[1], "null")
        self.assertEqual(join([dict(side, impact="Same input")])[1], "recorded")
        self.assertEqual(join([side], dict(method, updated_at="2026-12-30T00:51:35Z")), (None,"conflict"))
        self.assertEqual(join([side], dict(method, version="2026-12-30.06")), (None,"conflict"))
        self.assertEqual(join([side], current=dict(base, updated_at=None)), (None,"conflict"))
        for rows in ([side, dict(side, impact="Conflicting assessment")], [dict(side, id="ac")], [dict(side, components=["A","C"])],
                     [dict(side, base_rank=3)]):
            self.assertEqual(join(rows), (None,"conflict"))
        self.assertEqual(_delivery_at_move(path, None, base, stamp), {"match":"unavailable"})

    def test_preview_keeps_rank_changes_beyond_the_first_page(self):
        from combinations import review_changes
        row = dict(event(11, rank=1), id="ab", components=["A", "B"],
                   history=[event(1, rank=2), event(2, change="Carried forward",
                            reason="Assessment retained"),
                            *[event(i, limit=f"Edit {i}") for i in range(3, 11)]])
        peer = dict(event(2, rank=1), id="cd", components=["C", "D"],
                    history=[event(1, rank=1)])
        added = dict(event(2, rank=1, change="New"), id="ef", components=["E", "F"])
        review = dict(ranking=[row, peer, added], consultation_history={"ab": []})
        first = turning_points(review, row, 0, 1)
        rest = turning_points(review, row, 1, 50)
        self.assertEqual(first["items"] + rest["items"], turning_points(review, row, 0, 50)["items"])
        self.assertNotIn("recent_rank_changes", rest)
        self.assertEqual([x["rank"] for x in first["recent_rank_changes"]], [1, 3])
        self.assertEqual(first["recent_rank_changes"][-1]["new_tie"]["id"], "ef")
        preview = review_changes(review, row)
        self.assertEqual(preview.count("Mechanism 2 → 3"), 1)
        self.assertEqual(preview.count("Mechanism 3 → 1"), 1)
        self.assertIn("Assessment retained", preview)
        self.assertIn("E + F entered at joint rank 1", preview)
        self.assertIn(f'{first["total"] - 7} other entries', preview)
        peer["rank"] = 2
        self.assertNotIn("new_tie", turning_points(review, row, 0, 1)["recent_rank_changes"][-1])
        peer["rank"] = 1
        added["history"] = [event(0, rank=2)]
        self.assertNotIn("new_tie", turning_points(review, row, 0, 1)["recent_rank_changes"][-1])

    def test_stable_rank_changed_limit_and_pagination(self):
        row = dict(event(4), id="ab", components=["A", "B"],
                   history=[event(1), event(2), event(3)])
        review = dict(ranking=[row], consultation_history={"ab": [
            dict(index=0, limit="Old", test="Old test"),
            dict(index=1, limit="New", test="New test")]})
        for item in row["history"]:
            del item["limit"], item["test"]
        result = turning_points(review, row, 1, 1)
        self.assertEqual((result["total"], result["offset"], result["omitted"]), (3, 1, 2))
        change = result["items"][0]
        self.assertFalse(change["rank_changed"])
        self.assertEqual(change["before"], {"limit": "Old", "test": "Old test"})
        self.assertEqual(change["history_offset"], 2)

    def test_unknown_is_not_a_hold_or_a_carry_forward(self):
        old = event(1, None)
        del old["limit"], old["test"]
        row = dict(event(2, None), id="ab", components=["A", "B"], history=[old])
        review = dict(ranking=[row], delivery=dict(rows=[dict(
            id="ab", rank=None, tier="H", delivery_penalty=None,
            delivery_history=[dict(edition=1, rank=1, tier="A", status="New", prior=None)])]))
        items = turning_points(review, row, 0, 10)["items"]
        self.assertIsNone(items[1]["limit"])
        self.assertIn("test", items[1]["missing"])
        self.assertIsNone(items[1]["delivery"])
        self.assertIsNone(items[0]["delivery"]["delivery_penalty"])
        self.assertNotIn("delivery_penalty", items[0]["delivery"]["missing"])
        self.assertIn("delivery_penalty", items[2]["delivery"]["missing"])
        self.assertNotIn("rank", items[2])

    def test_repeated_edition_number_cannot_join_different_days(self):
        old = event(2, updated_at="2026-12-30T12:00:00Z", reviewed="2026-12-30")
        row = dict(event(2, updated_at="2026-12-31T12:00:00Z"), id="ab",
                   components=["A", "B"], history=[old])
        delivery = dict(method=dict(updated_at=row["updated_at"]), rows=[dict(
            id="ab", rank=7, tier="C", delivery_penalty=2, previous_delivery_rank=7,
            delivery_history=[dict(edition=2, updated_at="2026-12-29T12:00:00Z",
                                   rank=7, tier="C", status="New")])])
        items = turning_points(dict(ranking=[row], delivery=delivery), row, 0, 10)["items"]
        self.assertIsNone(items[1]["delivery"])
        self.assertNotIn("history_offset", items[2])
        self.assertEqual(items[2]["delivery"]["updated_at"], "2026-12-29T12:00:00Z")

    def test_exact_omissions_and_independent_delivery_change(self):
        row = dict(event(3, updated_at="t3"), id="abc", components=["A", "B", "C"],
                   history=[event(1, updated_at="t1"), event(2, updated_at="t2")])
        pairs = [dict(id="ab", components=["B", "A"]), dict(id="ac2", components=["A", "C2"])]
        delivery = dict(method=dict(updated_at="t3"), rows=[dict(
            id="abc", rank=1, tier="A", delivery_penalty=0, previous_delivery_rank=1,
            delivery_history=[dict(edition=1, updated_at="t1", rank=7, tier="C", status="New"),
                              dict(edition=2, updated_at="t2", rank=1, tier="A", prior=7)])])
        items = turning_points(dict(ranking=[row, *pairs], delivery=delivery), row, 0, 10)["items"]
        self.assertEqual([x["id"] for x in items[0]["alternatives"]], ["ab", None, None])
        self.assertEqual(items[0]["delivery"]["delivery_penalty"], 0)
        self.assertFalse(items[1]["rank_changed"])
        self.assertTrue(items[1]["delivery"]["rank_changed"])
        self.assertTrue(items[1]["delivery"]["tier_changed"])
        self.assertNotIn("delivery_penalty", items[1]["delivery"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
