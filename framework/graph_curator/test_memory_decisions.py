"""Public decision projections use the source wording, role, scope and origin."""
import json
from pathlib import Path
import sys
import unittest

import consultation as c
import memory_decisions as m

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import scientific_graph_sources as source


class DecisionTest(unittest.TestCase):
    def setUp(self):
        g = source.Graph()
        path = next(k for k, v in source.REGISTRIES.items() if v == "dismissal_ledger_current")
        source.registries(g, path, """### DIS-001 — Recall
- **Load-bearing premise:** efficient disposal
  via pathway A.
- **Outcome:** Reopened solely for an assay.
- **Evidence boundary:** No treatment conclusion.

### DIS-002 — Timing
- **Premise:** Patient-linked note deliberately withheld.
- **REVIVAL_TRIGGER:** Test recovery at matched demand.
""")
        self.ids = ["dismissal_ledger_current:DIS-001", "dismissal_ledger_current:DIS-002"]
        for key in ("x", "y"):
            notes = c.annotations(["**Contributory premise.** earlier supply",
                                   "**Necessary premise.** later uptake",
                                   "**Alternative.** reduced demand",
                                   "**Alternative.** sparse recruitment",
                                   "**Decision.** test response"])
            g.node(key, "classified finding", key, "shared.md", details={"dossier_notes": notes})
        g.node("other", "tool", "other", "other.md")
        m.link_premises(g)
        g.finish()
        self.graph = c.attach(dict(nodes=g.nodes, edges=g.edges))

    def lookup(self, view, key="", **opts):
        return c.consult(self.graph["nodes"], "v", view, key, **opts)

    def test_family_terms_are_withheld_as_whole_words_in_headings_and_text(self):
        from types import SimpleNamespace
        # The existing boundary excludes compound words but protects the standalone noun.
        nouns = [compound.removeprefix("grand") for compound in ("grandmother", "grandfather")]
        for term in [*nouns, " / ".join(nouns), "parent", "parents"]:
            for note in (f"**Premise:** ({term.upper()})", f"**Premise: {term}** More detail"):
                record = SimpleNamespace(text="- " + note, line=4)
                result, = m.dismissal(record)
                self.assertTrue(result["source_only"])
                self.assertEqual(result["heading"], "premise")
                self.assertNotIn("text", result)
        for word in ("grandmother", "grandfather", "parentheses", "other", "rather"):
            self.assertIsNone(m._SENSITIVE.search(word))

    def test_scoped_reopening(self):
        first = self.lookup("why", self.ids[0], limit=1)
        self.assertEqual(first["items"][0]["role"], "necessary")
        self.assertEqual(first["items"][0]["text"], "efficient disposal via pathway A.")
        self.assertEqual(first["items"][0]["line"], 2)
        self.assertEqual(first["latest_recorded_note"]["text"], "No treatment conclusion.")
        row = self.lookup("revive", self.ids[0])["items"][0]
        self.assertEqual(row["conditions"], [])
        self.assertIn("assay", row["disposition"]["text"])
        self.assertEqual(self.lookup("unresolved", self.ids[0])["empty_reason"],
                         "no documented link for this request")

    def test_source_only_and_partial_coverage(self):
        self.assertNotIn("deliberately withheld", json.dumps(self.graph))
        hit = self.lookup("revive", query="recovery ATP")["items"][0]
        self.assertEqual(hit["unmatched"], ["atp"])
        self.assertEqual(hit["conditions"][0]["trigger_status"], "recorded")
        self.assertEqual(self.lookup("what_if", self.ids[1])["items"][0]["role"], "unspecified")

    def test_shared_premise_and_distinct_alternatives(self):
        first, second = self.lookup("what_if", "x")["items"]
        for key in (first, second):
            impact = self.lookup("what_if", "y", query=key)
            self.assertEqual(impact, self.lookup("what_if", key))
            self.assertEqual(impact["total"], 2)
            self.assertEqual(len(impact["items"][0]["other_premises"]), 1)
            self.assertEqual(len(impact["items"][0]["reconsider"]), 2)
        with self.assertRaises(c.ConsultationError):
            self.lookup("what_if", self.ids[0], query=second)

    def test_distinct_routes_and_dossier_scope(self):
        rows = c.annotations(["**Alternative route.** indirect",
                              "**Rival.** upstream change", "**Deferred.** access unresolved",
                              "**Decision.** one", "**Decision.** two"])
        self.assertEqual([x["relation"] for x in rows], ["alternative", "alternative", "deferred"])
        self.assertEqual(rows[1]["heading"], "Rival")

    def test_navigation_without_a_conclusion(self):
        self.assertEqual(self.lookup("why", "other")["source"]["path"], "other.md")
        self.assertIn("kind", self.lookup("why", "other")["empty_reason"])
        self.assertIn("matching", self.lookup("revive", query="missingterm")["empty_reason"])
        with self.assertRaises(c.ConsultationError):
            self.lookup("why", "absent")


if __name__ == "__main__":
    unittest.main(verbosity=2)
