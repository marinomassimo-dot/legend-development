"""Public comparison snapshots with synthetic offline inputs."""
import copy
import tempfile
import unittest
from pathlib import Path

import agent_access as access
import reader_guard as guard


def edition(revision, label):
    data = {key: {"revision": revision} for key in access.COMPARISON_FILES}
    data["indice.json"].update(nodes=1, combinations={"count": 1})
    data["mappa/indice.json"]["records"] = [dict(id="finding:test", label=label,
                                                  kind="finding", path="test.md", line=4)]
    data["combinations.json"]["ranking"] = [{"id": "test"}]
    data["orientamento.json"].update(graph={"nodes": 1}, combinations={"count": 1})
    return data


class Comparison(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.current, self.old = "b" * 40, "a" * 40
        self.data = edition(self.current, "second")
        self.reader = access.Atlas()
        self.reader.editions = self.root
        self.reader.read = self.data.__getitem__
        self.one = guard.prepare_pair(self.root, self.old, edition(self.old, "first"), None)
        self.pair = guard.prepare_pair(self.root, self.current, self.data, self.one)
        guard.save(self.root / "active.json", self.pair)

    def test_default_and_explicit_revisions_match(self):
        self.assertEqual(self.reader.overview()["capabilities"]["previous_revision"], self.old)
        consult = self.reader.consult
        delta = consult("changes", "finding:test")
        self.assertEqual(delta, consult("changes", "finding:test", since=self.old))
        self.assertEqual(delta["since"], self.old)
        self.assertEqual(delta["items"][0]["fields"]["label"], dict(before="first", after="second"))
        for bad in (self.current, "c" * 40, "../outside"):
            with self.assertRaises(access.consultation.ConsultationError):
                consult("changes", "finding:test", since=bad)

    def test_repeat_and_rollover(self):
        self.assertEqual(self.pair, guard.prepare_pair(self.root, self.current, self.data, self.pair))
        rev = "c" * 40
        self.data = edition(rev, "third")
        self.reader.read = self.data.__getitem__
        self.assertFalse(self.reader.overview()["capabilities"]["comparison_available"])
        next_pair = guard.prepare_pair(self.root, rev, self.data, self.pair)
        guard.save(self.root / "active.json", next_pair)
        self.assertEqual(self.reader.consult("changes", "finding:test")["since"], self.current)
        self.assertEqual(self.reader.consult("changes", "finding:test", since=self.old)["since"], self.old)

    def test_incomplete_or_mixed_export(self):
        for key in access.COMPARISON_FILES:
            bad = copy.deepcopy(self.data)
            bad[key]["revision"] = self.old
            with self.assertRaises(access.consultation.ConsultationError):
                guard.prepare_pair(self.root, self.current, bad, self.one)
        for key in ("mappa/indice.json", "combinations.json"):
            bad = copy.deepcopy(self.data)
            bad[key]["records" if key.startswith("mappa") else "ranking"].clear()
            with self.assertRaises(access.consultation.ConsultationError):
                guard.prepare_pair(self.root, self.current, bad, self.one)

    def test_single_edition_and_immutable_revision(self):
        guard.save(self.root / "active.json", self.one)
        self.reader.read = edition(self.old, "first").__getitem__
        self.assertFalse(self.reader.overview()["capabilities"]["comparison_available"])
        with self.assertRaises(RuntimeError):
            guard.prepare_pair(self.root, self.old, edition(self.old, "changed"), self.one)

    def test_corruption_stops_comparison_without_losing_overview(self):
        (self.root / (self.old + ".json.gz")).write_bytes(b"partial")
        self.assertFalse(self.reader.overview()["capabilities"]["comparison_available"])
        with self.assertRaises(access.consultation.ConsultationError):
            self.reader.consult("changes", "finding:test")
        with self.assertRaises(access.consultation.ConsultationError):
            guard.prepare_pair(self.root, self.current, self.data, self.pair)


if __name__ == "__main__":
    unittest.main(verbosity=2)
