"""Regression exercises for scientist/agent navigation of the published atlas."""

import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from agent_access import Atlas
from shared_annotations import project


class PublicAtlasTest(unittest.TestCase):
    def test_ranked_compound_requires_same_revision_and_both_goals_are_preserved(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "composti").mkdir()
            link = "composti/0123456789abcdef.json"
            (root / "indice.json").write_text(
                json.dumps(
                    {
                        "revision": "v1",
                        "iteration": 2,
                        "compounds": [{"compound": "A", "record": link}],
                    }
                )
            )
            payload = {
                "compound": "A",
                "iteration": 2,
                "revision": "v2",
                "goals": {"crisi": {"score": 11}, "sviluppo": {"score": 22}},
            }
            (root / link).write_text(json.dumps(payload))
            client = Atlas(root)
            with self.assertRaises(ValueError):
                client.compound("A")
            payload["revision"] = "v1"
            (root / link).write_text(json.dumps(payload))
            self.assertEqual(client.compound("a")["goals"], payload["goals"])
            self.assertFalse(client.compound("missing")["ranked"])
            with self.assertRaises(ValueError):
                client.read("../other.json")

    def test_source_revision_retracts_annotation(self):
        with tempfile.TemporaryDirectory() as temp:
            filename = Path(temp) / "notes.jsonl"
            row = dict(
                scope="integrato",
                path="paper.md",
                version="v1",
                line=7,
                subject="a",
                object="b",
                relation="qualifies",
                anchor_sha256="h",
            )
            filename.write_text(json.dumps(row) + "\n")
            graph = {"nodes": {}, "edges": []}
            self.assertEqual(
                project(graph, filename, {"paper.md": SimpleNamespace(stamp="v2")}, {}),
                0,
            )
            self.assertFalse(graph["nodes"])
            self.assertEqual(
                project(graph, filename, {"paper.md": SimpleNamespace(stamp="v1")}, {}),
                1,
            )
            self.assertEqual(graph["edges"][0][2:4], ["qualifies", "paper.md:7"])


if __name__ == "__main__":
    unittest.main()
