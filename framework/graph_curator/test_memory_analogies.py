"""Small public-shaped fixtures for temporal retrieval and transfer boundaries."""
import unittest

from consultation import ConsultationError
from memory_analogies import analogies


def finding(key, label, family, **fields):
    details = dict(context="mouse cortex", endpoint="pulse response", epistemic_status="DATA",
                   evidence_scope="One slice", evidence_sets=[family] if family else [])
    details.update(fields)
    return dict(id=key, kind="classified finding", label=label, path="test.md", line=4, details=details)


class AnalogiesTest(unittest.TestCase):
    def setUp(self):
        rows = [
            finding("a", "Release recovers then falls on later pulses.", "train"),
            finding("b", "The ratio of follower to restart responses rose.", "train"),
            finding("c", "ATP recovers then declines.", "energy", context="axon", endpoint="ATP"),
            finding("d", "Acceptance on restart exceeds follower acceptance.", None),
            finding("e", "First study of current decay time after recovery.", "other"),
            finding("f", "GABA was measured.", "other", context="Recovery and followers"),
            finding("g", "Transport was measured.", "other", evidence_scope="Restart and followers"),
            dict(id="h", kind="topic", label="Recovery of late release"),
        ]
        self.records = {x["id"]: x for x in rows}

    def test_temporal_query_and_false_friends(self):
        r = analogies(self.records, "", "riparte poi decade", 0, 10)
        self.assertEqual(set(r), {"items", "total", "offset", "omitted", "scope"})
        self.assertEqual([x["id"] for x in r["items"]], ["a", "c", "b", "d"])
        self.assertIn("rejected", r["items"][-1]["transfer_check"])
        self.assertIn("denominator", r["items"][2]["transfer_check"])
        self.assertNotIn("score", r["items"][0])

    def test_flat_and_nested_anchor_provenance(self):
        x = analogies(self.records, "a", "", 0, 10)
        flat = {k: {**v, **v["details"]} if "details" in v else v for k, v in self.records.items()}
        for row in flat.values():
            row.pop("details", None)
        self.assertEqual(x, analogies(flat, "a", "", 0, 10))
        by_id = {i["id"]:i for i in x["items"]}
        self.assertNotIn("a", by_id)
        self.assertEqual(by_id["b"]["shared_inputs"], ["train"])
        self.assertEqual(by_id["d"]["overlap"], "unknown")
        self.assertIn("context", by_id["c"]["different_fields"])
        self.assertIn("release", by_id["c"]["unmatched_functions"])
        self.assertEqual(by_id["c"]["line"], 4)
        self.assertEqual(by_id["c"]["evidence_scope"], "One slice")

    def test_stable_pages_and_empty_cases(self):
        rev = dict(reversed(list(self.records.items())))
        q = "restart and sustained output"
        rows = analogies(rev, "", q, 0, 10)["items"]
        pages = [analogies(self.records, "", q, i, 2) for i in (0,2,4)]
        self.assertEqual(rows, pages[0]["items"] + pages[1]["items"])
        self.assertEqual([v["omitted"] for v in pages], [2,2,4])
        self.assertEqual(analogies(rev, "", "SV2A", 0, 3)["total"], 0)
        self.assertEqual(analogies(rev, "", "rilascio", 0, 3)["total"], 1)
        for key,text in [("absent", "release"), ("", " ")]:
            with self.assertRaises(ConsultationError):
                analogies(rev, key, text, 0, 3)

    def test_compare_across_readouts_without_claiming_same_direction(self):
        rows = [finding("x", "Release recovers after activity, then falls.", "one", endpoint="Release"),
                finding("y", "ATP recovers and stays high on later pulses.", "two", endpoint="ATP"),
                finding("z", "ATP recovery time constant was short.", "three")]
        data = {n["id"]:n for n in rows}
        result = analogies(data, "x", None, 0, 3)
        self.assertEqual(result["total"], 1)
        item = result["items"][0]
        self.assertEqual(item["id"], "y")
        self.assertIn("stays high", item["label"])
        self.assertIn("ATP abundance", item["transfer_check"])
        self.assertEqual(item["overlap"], "no declared overlap")
        self.assertEqual(item["shared_functions"], [])
        self.assertEqual(item["phases"], ["return", "sustained"])

    def test_no_inferred_decay_from_an_unrelated_field(self):
        node = finding("q", "An inhibitory response recovered.", "one", endpoint="Decay time")
        result = analogies({"q":node}, "", "riparte poi decade", 0, 3)
        self.assertEqual(result["items"], [])
        for start, size in [(-1,1),(0,0),(0,31)]:
            with self.assertRaises(ConsultationError):
                analogies({}, "", "inhibition", start, size)

    def test_release_alias_is_a_warning_only(self):
        rows = [finding("a", "Release", "allen-r21"),
                finding("b", "Release", "allen-synphys-21-mouse-v1-coarse"),
                finding("c", "Release", "allen-vbn")]
        page = analogies({n["id"]: n for n in rows}, "a", "", 0, 3)["items"]
        self.assertEqual([x["id"] for x in page], ["c", "b"])
        self.assertEqual(page[1]["shared_inputs"], [])
        self.assertEqual(page[1]["overlap"], "possible common source")
        self.assertEqual(page[1]["families"], ["allen-synphys-21-mouse-v1-coarse"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
