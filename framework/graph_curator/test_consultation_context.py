"""Small regressions at the boundary between provenance, retrieval and presentation."""
import unittest
import tempfile
from pathlib import Path
from agent_access import Atlas
import consultation
from map_assets import record
from consultation_context import RECEIPTS, alternatives, cited_supplements, enrich
from paper_page import page
from combinations import decision_preview, comparator_arms


def finding(key, inputs, related=()):
    return dict(id=key, label=key, kind="classified finding", path="result.md", details={
        "consultation": dict(families=inputs, related=related, locators=[]) })


class ContextTest(unittest.TestCase):
    def test_receipt_requires_same_output_and_declared_input(self):
        node = finding("A", ["pmid-12345678", "pmid-12345679"])
        graph = dict(nodes={"A": node})
        first = dict(record_kind="contemporaneous_receipt", outputs=["result.md"],
                     study_id={"pmid": "12345678"}, evidence_basis=["Figs. 1, 6B, 6E–F and 7. Text."])
        second = dict(first, study_id={"pmid": "12345679"},
                      evidence_basis=["Figs. 4 and 6. Authors report on S11. Supplement not examined."])
        enrich(graph, enumerate([first, second, dict(first, outputs=["elsewhere.md"]),
                                dict(first, study_id={"pmid": "99999999"}),
                                dict(first, record_kind="legacy_reconstruction")], 1))
        rows = node["details"]["consultation"]["locators"]
        self.assertEqual([(r["pmid"], r["citation"]) for r in rows],
                         [("12345678", "Figs. 1, 6B, 6E–F and 7"), ("12345679", "Figs. 4 and 6")])
        self.assertEqual(rows[1]["supplement_mentions"], ["S11"])
        self.assertEqual(rows[1]["path"], RECEIPTS)
        self.assertEqual(rows[1]["line"], 2)
        self.assertEqual({r["status"] for r in rows}, {"receipt mention"})
        self.assertNotIn("Authors report", str(rows))

    def test_projected_panels_have_no_free_text_or_prior_interpretation(self):
        node = dict(id="PMID:12345678:one", label="Observation", kind="source locator",
                    anchor="entries[3]", details=dict(anchor="Prior interpretation",
                                                      found_or_sought="sought with extra text"))
        row = record(node, "r1", extended=True)
        self.assertEqual((row["panel"], row["found_or_sought"]), ("", "sought"))
        node["details"]["anchor"] = "Fig. 2G"
        self.assertEqual(record(node, "r1", extended=True)["panel"], "Fig. 2G")

    def test_reprojection_preserves_each_mention_once(self):
        node = finding("A", [])
        node["details"]["evidence_sets"] = ["pmid-12345678"]
        graph = dict(nodes={"A": node}, edges=[])
        consultation.attach(graph)
        enrich(graph, [(2, dict(record_kind="contemporaneous_receipt", outputs=["result.md"],
                                study_id=dict(pmid="12345678"), evidence_basis=["Fig. 3"]))])
        consultation.attach(consultation.attach(graph))
        result = consultation.evidence(graph["nodes"], "A")
        self.assertEqual(len(result["receipt_mentions"]), 1)
        self.assertEqual(result["papers"], [])
        self.assertEqual(result["dossier_inputs"], ["PMID:12345678"])

    def test_measurement_hints_preserve_qualifiers(self):
        rows = {k: dict(id=k, label=v, kind="question") for k, v in
                [("a", "Cortical recovery of inhibition"), ("b", "Metabolic recovery after exercise"),
                 ("c", "Thalamic inhibitory recovery"), ("d", "Inhibitory recovery")] }
        found = consultation.search(rows, "inhibitory recovery")["matches"]
        self.assertEqual([x["id"] for x in found], ["d", "c", "a"])
        found = consultation.search(rows, "cortical inhibitory recovery")["matches"]
        self.assertEqual([x["id"] for x in found], ["a"])
        self.assertFalse(consultation.search(rows, "cover")["matches"])

    def test_coverage_is_distinct_from_a_new_interpretation(self):
        row = finding("A", [])
        old = dict(row, details={})
        self.assertEqual(consultation.compare({"A": old}, {"A": row})[0]["change"], "coverage")
        row["details"]["evidence_scope"] = "Restricted"
        self.assertEqual(consultation.compare({"A": old}, {"A": row})[0]["change"], "revised")

    def test_distinct_supplement_status_and_narrow_dossier_citation(self):
        node = finding("A", ["pmid-12345678"])
        link = "https://pmc.ncbi.nlm.nih.gov/articles/PMC9876543/"
        refs = list(cited_supplements(f"Study [link]({link}). S11E–F and S22. [other](url) S11G."))
        receipt = dict(record_kind="contemporaneous_receipt", outputs=["result.md"],
                       study_id=dict(pmid="12345678"), source_locator=link,
                       evidence_basis=["Reported S11. Supplement not independently examined."])
        g = enrich(dict(nodes={"A": node}), [(5, receipt)], {"result.md": refs})
        result = consultation.evidence(g["nodes"], "A")
        only, = result["receipt_mentions"]
        self.assertEqual(only["supplement_review"], "explicitly not examined")
        self.assertEqual(only["dossier_mentions"], [dict(line=1, panel="S11E–F")])
        self.assertEqual((result["receipt_mention_count"], result["verified_link_count"]), (1, 0))

    def test_specificity_is_a_check_not_an_objection(self):
        a, b = finding("A", []), finding("B", [])
        b["details"]["dossier_notes"] = consultation.annotations(["", "4. **Specificity.** 7 of 12."])
        g = consultation.attach(dict(nodes={"A": a, "B": b}, edges=[("A","B","related question only","","")]))
        result = consultation.consult(g["nodes"], "r", "dependencies", "A")
        self.assertEqual(result["objections"], [])
        check, = result["related_questions"]["items"][0]["checks"]
        self.assertEqual((check["line"], check["text"]), (2, "7 of 12."))

    def test_only_one_combination_edition_is_reused_and_replacement_is_detected(self):
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            path = folder / "combinations.json"
            path.write_text('{"revision":"r1"}')
            atlas = Atlas(folder)
            first = atlas.combination_review("r1")
            self.assertIs(first, atlas.combination_review("r1"))
            path.write_text('{"revision":"new"}')
            with self.assertRaisesRegex(ValueError, "revision"):
                atlas.combination_review("r1")
            self.assertEqual(atlas.combination_review("new")["revision"], "new")

    def test_combination_membership_change_never_infers_a_withdrawal(self):
        for before, after, what in (([], [{"id":"ab"}], "added"), ([{"id":"ab"}], [], "removed")):
            result = consultation.consult({}, "r2", "changes", "combination:ab", since="r1",
                                         previous=dict(revision="r1", ranking=before),
                                         review=dict(revision="r2", ranking=after))
            self.assertEqual(result["change"], what)

    def test_delivery_penalty_is_preserved_including_zero_and_hold(self):
        for penalty in (None, 0, 1):
            rank = None if penalty is None else 3
            row = dict(id="pair", components=["a","b"], rank=rank, limit="", test="",
                       assessment="", evidence=[], findings=[], papers=[])
            review = dict(revision="r", ranking=[row], delivery=dict(
                rows=[dict(row, reason="constraint", base_rank=rank, delivery_penalty=penalty)],
                components={k: dict(sources=[]) for k in row["components"]}))
            for view in ("brief", "combination"):
                result = consultation.consult({}, "r", view, "combination:pair", review=review)
                self.assertEqual(result["comparison"]["delivery"]["delivery_penalty"], penalty)

    def test_lateral_neighbors_are_not_votes(self):
        records = {r["id"]: r for r in (
            finding("A", ["sample"], ["B", "B", "D"]),
            finding("B", ["sample"], ["A", "C"]),
            finding("C", ["other"], ["F"]), finding("D", []), finding("F", ["sample"]))}
        peers = list(alternatives(records, records["A"], "sample"))
        self.assertEqual([(r["id"], r["overlap"]) for r in peers],
                         [("B", "shared"), ("D", "unknown"), ("C", "no declared overlap")])
        self.assertEqual(peers[-1]["via"], ["A", "B"])
        self.assertTrue(peers[0]["excluded_input"])

    def test_reader_keeps_paper_boundary_and_coverage(self):
        analysis = dict(context="Model", endpoint="Measure", finding="Conclusion",
                        epistemic_status="DATA", evidence_scope="Limit", target_id="Protein",
                        source="analysis.md", record="node", consultation={"locators": [
                            dict(status="cited", pmid="12345678", citation="Fig. 2G"),
                            dict(status="cited", pmid="98765432", citation="Fig. 4B")]})
        html = page("12345678", [], "https://example.org/", [analysis])
        self.assertIn("Fig. 2G", html)
        self.assertNotIn("Fig. 4B", html)
        self.assertIn("No indexed passages", html)
        self.assertIn('href="?view=evidence"', html)
        self.assertIn('<details class="interpretation">', html)

    def test_no_form_substitution_in_preview(self):
        row = dict(components=["B2", "ubiquinol", "creatine"], test="Useful output?")
        row["omissions"] = comparator_arms(row, {frozenset(["B2", "ubiquinol"]): "listed",
                                                 frozenset(["CoQ10", "creatine"]): "generic"})
        html = decision_preview(row, dict(reason="Brain & membrane", test="Compare pairs"))
        self.assertIn("#combination-listed", html)
        self.assertNotIn("#combination-generic", html)
        self.assertEqual(html.count("No separate entry"), 2)
        self.assertIn("Brain &amp; membrane", html)


if __name__ == "__main__":
    unittest.main(verbosity=2)
