"""Small offline checks for the consultation interfaces and installed reader layout."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import agent_access as access
import consultation
from install import reader_modules

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import scientific_graph as cli


class MemoryAccess(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.atlas = access.Atlas(self.root)
        self.graph = dict(commit="one", nodes={}, edges=[], coverage={}, unresolved={})
        self.views = tuple(dict.fromkeys((*consultation.VIEWS, *access.MEMORY_VIEWS)))
        self.save("revisione", revision="one")
        self.save("indice", revision="one")
        self.save("orientamento", revision="one")
        self.save("mappa/indice", revision="one", records=[])
        self.save("combinations", revision="one", ranking=[])

    def save(self, name, **data):
        path = self.root / (name + ".json")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data), encoding="utf-8")

    def test_legacy_and_partial_editions_do_not_claim_unsupported_views(self):
        with patch.object(consultation, "VIEWS", self.views):
            result = self.atlas.overview()
            self.assertEqual(result["revision"], "one")
            self.assertEqual(result["capabilities"]["memory_views"], [])
            self.assertFalse(result["capabilities"]["comparison_available"])
            with self.assertRaisesRegex(consultation.ConsultationError, "edition"):
                self.atlas.consult("why", "DIS-001")
            self.save("orientamento", revision="one", memory_views=["why", "unknown"])
            self.assertEqual(self.atlas.overview()["capabilities"]["memory_views"], ["why"])
            with self.assertRaisesRegex(consultation.ConsultationError, "edition"):
                self.atlas.consult("conflicts", "PMID:20418874")
        self.assertEqual(self.atlas.overview()["capabilities"]["memory_views"],
                         ["why"] if "why" in consultation.VIEWS else [])

    def test_revision_mismatch_rejected_before_projection(self):
        self.save("orientamento", revision="two", memory_views=list(access.MEMORY_VIEWS))
        with self.assertRaisesRegex(consultation.ConsultationError, "changed"):
            self.atlas.overview()
        with self.assertRaisesRegex(consultation.ConsultationError, "unavailable"):
            self.atlas.consult("why", "DIS-001", revision="two")

    def test_both_routes_forward_the_same_arguments_and_review(self):
        self.save("orientamento", revision="one", memory_views=list(access.MEMORY_VIEWS))
        self.graph["memory_views"] = list(access.MEMORY_VIEWS)
        review = dict(revision="one", ranking=[])
        cases = (("why", "DIS-001", "", ""), ("revive", "", "ACK1", ""),
                 ("what_if", "finding:x", "", "family-a"), ("what_if", "", "premise", ""),
                 ("turning_points", "combination:gln-pyruvate", "", ""),
                 ("conflicts", "PMID:20418874", "5c", ""), ("analogies", "", "restart", ""),
                 ("analogies", "finding:x", "", ""))
        with patch.object(consultation, "VIEWS", self.views), \
                patch.object(consultation, "consult", side_effect=lambda *args: args), \
                patch.object(cli, "graph_at", return_value=self.graph), \
                patch.object(cli, "combination_review", return_value=review) as load:
            for view, node, query, family in cases:
                with self.subTest(view=view, node=node):
                    args = (view, node, query, family, "", 2, 4)
                    direct = cli.consult(self.root, "one", *args)
                    mcp = self.atlas.consult(*args, revision="one")
                    self.assertEqual(direct, mcp)
                    self.assertEqual(mcp[2:9], args)
                    self.assertEqual(mcp[10], review if view == "turning_points" else None)
            load.assert_called_once_with(self.root, self.graph, history=True)
            self.assertEqual(cli.overview(self.graph)["capabilities"]["memory_views"],
                             list(access.MEMORY_VIEWS))

    def test_installed_dependencies_are_self_contained(self):
        modules = reader_modules(HERE)
        self.assertIn("combinations.py", modules)
        for name in ("agent_access.py", "map_assets.py", *modules):
            shutil.copyfile(HERE / name, self.root / name)
        code = """import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
import agent_access, consultation, combinations
for name in Path.cwd().glob('memory_*.py'):
    __import__(name.stem)
assert Path(consultation.__file__).parent == Path.cwd()
"""
        subprocess.run([sys.executable, "-IB", "-c", code], cwd=self.root, check=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
