"""Regression exercises for scientist/agent navigation of the published atlas."""

import csv
import hashlib
import io
import json
import sqlite3
import hashlib
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from agent_access import Atlas
import consultation
from compound_page import compound_page, related_section
from map_assets import bucket, publish as publish_map, record as map_record
from pages import index_sources, write_json, evidence_files, research_context
from rank_history import collect
from paper_page import locate, page as paper_page, summarize
from published_inputs import (
    RANK_ENGLISH,
    RANK_FIELDS,
    RANK_TEXT_FIELDS,
    Reviewed,
    audit_translations,
    english_ranking,
    require_current_translations,
    translation_report,
)
from shared_annotations import project


class PublicAtlasTest(unittest.TestCase):
    def consultation_graph(self):
        def node(key, kind, label, **fields):
            return dict(id=key, kind=kind, label=label, path="case.md", line=3,
                        status="active", details=fields)
        paper = "PMID:12345678"
        loc = paper + ":first"
        nodes = {
            paper: node(paper, "paper evidence", "paper", receipt="r1"),
            loc: dict(node(loc, "source locator", "prior verdict", anchor="Fig. 2G",
                           surface="figure", receipt_bound=True, found_or_sought="found",
                           comparator="control"), anchor="entries[0]"),
            "finding:a": node("finding:a", "classified finding", "Miro1", endpoint="second pulse",
                              context="sample A", evidence_scope="limit", epistemic_status="DATA",
                              figure_citation="Fig. 2G", evidence_sets=["pool"], classification_file="a.json"),
            "finding:b": node("finding:b", "classified finding", "RHOT1", endpoint="recovery",
                              context="sample B", evidence_scope="other", epistemic_status="INFERENCE",
                              evidence_sets=["pool", "other"], figure_citation="Fig. 5F"),
        }
        edges = [("finding:a", paper, "analysis linked to study", "a", ""),
                 ("finding:b", paper, "analysis linked to study", "b", ""),
                 (loc, paper, "located in paper", "p", ""),
                 ("finding:a", loc, "cites locator", "a", ""),
                 ("finding:b", "finding:a", "contradicts", "b", "context differs"),
                 ("finding:b", "finding:a", "related question only", "b", "")]
        return consultation.attach(dict(commit="r1", nodes=nodes, edges=edges))

    def test_consultation_parity_and_evidence_firewall(self):
        graph = self.consultation_graph()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("revisione", "indice"):
                write_json(root / (name + ".json"), {"revision": "r1"})
            publish_map(root, graph, write_json)
            atlas = Atlas(root)
            atlas.pin_local()
            for view in ("brief", "locators", "evidence", "dependencies", "unresolved", "history"):
                with self.subTest(view=view):
                    expected = consultation.consult(graph["nodes"], "r1", view, "finding:a")
                    self.assertEqual(atlas.consult(view, "finding:a"), expected)
            result = atlas.consult("locators", "finding:a")
            self.assertEqual([x["status"] for x in result["items"]], ["cited", "verified"])
            self.assertEqual(atlas.consult("locators", "finding:b")["total"], 1)
            self.assertNotIn("5F", str(result))
            evidence = atlas.consult("evidence", "finding:a")
            self.assertEqual(evidence["items"][0]["comparator"], "control")
            self.assertNotIn("prior verdict", str(evidence))
            self.assertNotIn("Miro1", str(evidence))
            self.assertNotIn("locators", atlas.explore(node_id="finding:a")["center"])
            self.assertEqual(atlas.explore(node_id="finding:a", locators=True)["center"]["locators"], result)
            with self.assertRaisesRegex(ValueError, "revision"):
                atlas.consult("brief", "finding:a", revision="r0")

    def test_verified_requires_exact_panel_on_the_recorded_surface(self):
        for anchor, surface, citation, expected in (
                ("Figure 2G", "figure", "Fig. 2G", "verified"),
                ("Fig. 2F", "figure", "Fig. 2G", "recorded"),
                ("Fig. 2", "figure", "Fig. 2G", "recorded"),
                ("Fig. 2G", "body", "Fig. 2G", "recorded"),
                ("Fig. 2G", "figure", "Fig. 2", "recorded"),
                ("Fig. 2G", "figure", "", "recorded"),
                ("Fig. 2G and 5F", "figure", "Fig. 2G", "recorded"),
                ("Figure 4K", "figure", "Figs. 2G and 4J–L", "verified"),
                ("Figure 4M", "figure", "Figs. 2G and 4J–L", "recorded")):
            with self.subTest(anchor=anchor, surface=surface, citation=citation):
                graph = self.consultation_graph()
                nodes = graph["nodes"]
                nodes["PMID:12345678:first"]["details"].update(anchor=anchor, surface=surface)
                nodes["finding:a"]["details"]["figure_citation"] = citation
                consultation.attach(graph)
                result = consultation.consult(nodes, "r1", "locators", "finding:a")
                self.assertEqual(result["items"][1]["status"], expected)

    def test_consultation_unbound_receipts_and_shared_families(self):
        graph = self.consultation_graph()
        nodes = graph["nodes"]
        del nodes["PMID:12345678:first"]["details"]["receipt_bound"]
        consultation.attach(graph)
        result = consultation.consult(nodes, "r1", "locators", "finding:a")
        self.assertEqual(result["items"][1]["status"], "recorded")
        shared = consultation.consult(nodes, "r1", "dependencies", "finding:a", family="pool")
        self.assertEqual([r["remaining"] for r in shared["items"]], [[], ["other"]])
        self.assertEqual(shared["objections"][0]["qualification"], "context differs")
        with self.assertRaises(ValueError):
            consultation.consult(nodes, "r1", "dependencies", "finding:a", family="absent")
        self.assertEqual(consultation.consult(nodes, "r1", "unresolved", "finding:b")["items"][0]["id"],
                         "finding:a")

    def test_consultation_search_and_changes(self):
        nodes = self.consultation_graph()["nodes"]
        search = consultation.consult(nodes, "r1", "search", query="Miro1")
        self.assertEqual(search["items"][0]["match"], "exact")
        self.assertEqual(search["items"][1]["match"], "related name")
        self.assertEqual(search["suggestions"][0]["type"], "gene")
        self.assertEqual(consultation.suggestions("CoQ10")[0]["type"], "reduced form")
        self.assertEqual(consultation.consult(nodes, "r1", "search", query="second response")["items"][0]["match"],
                         "related measurement")
        changed = dict(nodes)
        changed.pop("finding:b")
        changed["finding:a"] = dict(nodes["finding:a"], details=dict(nodes["finding:a"]["details"],
                                                                     evidence_scope="new limit"))
        result = consultation.consult(changed, "r2", "changes", since="r1", previous=nodes,
                                      inactive={"finding:b": "withdrawn"})
        self.assertEqual([row["change"] for row in result["items"]], ["revised", "withdrawn"])
        self.assertEqual(result["items"][0]["fields"]["evidence_scope"]["after"], "new limit")

    def test_limits_keep_their_source_including_legacy_records(self):
        graph = self.consultation_graph()
        nodes = graph["nodes"]
        for key in ("evidence_scope", "consultation"):
            nodes["finding:a"]["details"].pop(key)
        nodes["finding:a"]["details"]["limits"] = "long limit " * 47
        result = consultation.consult(nodes, "r1", "brief", "finding:a")
        self.assertEqual(result["record"]["evidence_scope"], "long limit " * 47)
        self.assertEqual(result["record"]["limit_field"], "limits")
        result = consultation.consult(nodes, "r1", "unresolved", "finding:a")
        self.assertEqual(result["items"][0]["question"], "long limit " * 47)
        del nodes["finding:a"]["details"]["limits"]
        result = consultation.consult(nodes, "r1", "brief", "finding:a")
        self.assertIn("unavailable", result["record"]["limit_status"])
        self.assertNotIn("evidence_scope", result["record"])

    def test_history_keeps_limits_at_unchanged_rank_and_does_not_backfill(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            old = dict(id="ab", rank=1, reviewed="2026-01-01", edition=1, limit="Old limit", test="Old test")
            new = dict(old, edition=2, limit="New limit", test="New test")
            write_json(root / "2026-01-01.json", [old])
            write_json(root / "2026-01-01.02.json", [new])
            event = {k: old[k] for k in ("rank", "reviewed", "edition")}
            review = dict(revision="r1", ranking=[dict(new, history=[event])])
            args = ({}, "r1", "history", "combination:ab")
            self.assertIsNone(consultation.consult(*args, review=review)["items"][1]["limit"])
            review["consultation_history"] = consultation.history_limits(root, review)
            result = consultation.consult(*args, review=review)["items"]
            self.assertFalse(result[0]["rank_changed"])
            self.assertEqual(result[0]["changed_fields"], ["limit", "test"])
            self.assertEqual((result[1]["limit"], result[1]["test"]), ("Old limit", "Old test"))
            self.assertEqual(result[0]["limit"], "New limit")
            write_json(root / "2026-01-01.02.json", [dict(new, rank=2)])
            with self.assertRaisesRegex(ValueError, "history"):
                consultation.history_limits(root, review)

    def test_consultation_revision_comparison_and_exact_figures(self):
        with tempfile.TemporaryDirectory() as tmp:
            older, newer = Path(tmp, "older"), Path(tmp, "newer")
            for folder, revision in ((older, "old"), (newer, "new")):
                folder.mkdir()
                graph = self.consultation_graph()
                graph["commit"] = revision
                if folder == newer:
                    graph["nodes"]["finding:a"]["details"]["evidence_scope"] = "new limit"
                for name in ("revisione", "indice"):
                    write_json(folder / (name + ".json"), {"revision": revision})
                publish_map(folder, graph, write_json)
            atlas = Atlas(newer, previous=older)
            result = atlas.consult("changes", "finding:a", since="old")
            self.assertEqual(result["items"][0]["fields"]["evidence_scope"]["after"], "new limit")
            with self.assertRaisesRegex(ValueError, "revision"):
                atlas.consult("changes", "finding:a", since="wrong")
        text = "[PMID 12345678](https://example.org/), Figs. 2G and 4J–L. PMID 99999999, Fig. 5F."
        self.assertEqual(consultation.figure_citation(text, "12345678"), "Figs. 2G and 4J–L")
        self.assertEqual(consultation.figure_citation(text, "99999999"), "Fig. 5F")
        self.assertFalse(consultation.figure_citation(text, "1234567"))

    def test_bridge_card_and_assertion_keep_their_own_sources(self):
        base = dict(id="card:q", path="test.card.json", label="test")
        card = map_record(dict(base, kind="intervention card", details=dict(
            directional_summary="UNRESOLVED", limits=["sample"], input_sha256="hash")), "r")
        self.assertEqual((card["directional_summary"], card["limits"]), ("UNRESOLVED", ["sample"]))
        row = map_record(dict(base, kind="disease assertions", details=dict(
            source="study", locator="Table 1", shared_origin="pool-A",
            receipt="read-1", measured_result_note="No comparator")), "r")
        self.assertEqual((row["shared_origin"], row["receipt"], row["measured_result_note"]),
                         ("pool-A", "read-1", "No comparator"))
        self.assertEqual((row["assertion_source"], row["assertion_locator"]), ("study", "Table 1"))
        self.assertTrue(row["source"].endswith("/test.card.json"))

    def test_pin_local_refuses_mixed_revisions(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)
            for name in ("revisione", "indice"):
                (path / (name + ".json")).write_text('{"revision": "one"}')
            atlas = Atlas(path)
            atlas.pin_local()
            (path / "indice.json").write_text('{"revision": "two"}')
            with self.assertRaisesRegex(ValueError, "revision mismatch"):
                atlas.read("indice.json")
            with self.assertRaisesRegex(ValueError, "revision mismatch"):
                Atlas(path).pin_local()

    def test_evidence_absence_requires_an_inventory_and_a_missing_card_is_an_error(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)
            (path / "fonti").mkdir()
            (path / "indice.json").write_text('{"revision": "one"}')
            atlas = Atlas(path)
            with self.assertRaisesRegex(ValueError, "unavailable"):
                atlas.evidence("12345678")
            (path / "indice.json").write_text('{"revision": "one", "evidence_pmids": ["12345678"]}')
            with self.assertRaisesRegex(ValueError, "unavailable"):
                atlas.evidence("12345678")
            self.assertFalse(atlas.evidence("99999999")["indexed"])
            name = "fonti/PMID12345678-passaggi.json"
            card = {"revision": "one", "pmid": "12345678", "all_locators": name}
            (path / "fonti/PMID12345678.json").write_text(json.dumps(card))
            with self.assertRaisesRegex(ValueError, "Missing locator"):
                atlas.evidence("12345678")
            (path / name).write_text(json.dumps(dict(card, locators=[])))
            self.assertEqual(atlas.evidence("12345678", limit=1)["matching_locators"], 0)

    def test_related_findings_provenance_and_shared_material(self):
        graph = {"nodes": {}, "edges": [], "commit": "abc"}
        for k in ("1", "2", "3"):
            fid = "finding:" + k
            graph["nodes"][fid] = dict(id=fid, path="example.md", label="Result " + k,
                kind="classified finding", details=dict(context="sample", endpoint="RNA",
                epistemic_status="DATA", evidence_scope="One pool" if k != "3" else "",
                attribution="A <lab>", version="2", evidence_sets=["input-a"], show_limits=k == "1"))
            graph["edges"].append(("working-compound:x", fid, "related research", "example", ""))
        graph["edges"].append(graph["edges"][0])
        brief, full = research_context(graph)
        summary = brief["x"]["research_context"]
        self.assertEqual((summary["finding_count"], summary["shared_inputs"]), (2, ["input-a"]))
        self.assertEqual((summary["findings_with_inputs"], summary["declared_input_count"]), (2, 1))
        del graph["nodes"]["finding:2"]["details"]["evidence_sets"]
        partial = research_context(graph)[1]["x"]
        self.assertIn("available for 1 of 2 findings", related_section(partial))
        self.assertEqual(partial["research_context"]["shared_inputs"], [])
        self.assertIn("Inputs not declared", related_section(partial))
        self.assertEqual(partial["research_context"]["findings_without_inputs"], 1)
        graph["edges"].append(("working-compound:y", "finding:1", "related research", "example", ""))
        across = research_context(graph)[1]["y"]
        self.assertEqual(across["research_context"]["shared_inputs"], ["input-a"])
        self.assertEqual(across["also_used_for"], {"input-a": ["x"]})
        self.assertIn("also used for x", related_section(across))
        self.assertNotIn("related_findings", brief["x"])
        self.assertEqual(summary["limits"], [{"id": "finding:1", "limits": "One pool"}])
        page = related_section(full["x"])
        self.assertIn("A &lt;lab&gt;", page)
        self.assertIn("Version 2", page)
        self.assertIn("One pool", page)
        self.assertNotIn("Result 3", page)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)
            (path / "revisione.json").write_text('{"revision": "abc"}')
            (path / "mappa").mkdir()
            (path / "mappa/indice.json").write_text(json.dumps(dict(revision="abc",
                records=[map_record(graph["nodes"]["finding:1"], "abc")])))
            client = Atlas(path)
            result = client.explore("input-a", field="provenance")
            self.assertEqual(result["records"][0]["evidence_scope"], "One pool")
            self.assertEqual(client.explore("input-a", field="endpoint")["total"], 0)

    def test_public_review_is_scoped_to_its_question(self):
        node = dict(id="RP-001", kind="research portfolio", label="Question",
                    path="research_portfolio.tsv", line=2,
                    details={"reviewed_correction": "Assay limit", "next_action": "long text"})
        record = map_record(node, "revision")
        self.assertEqual(record["reviewed_correction"], "Assay limit")
        self.assertNotIn("next_action", record)
        self.assertTrue(record["source"].endswith("research_portfolio.tsv#L2"))

    def test_analysis_is_never_a_study_passage(self):
        paper = dict(id="PMID:12345678", kind="bibliographic reference", details={})
        node = dict(id="finding:test", kind="classified finding", path="result.md", line=4,
                    label="RNA <control>", details=dict(epistemic_status="EXPANSION", context="tissue",
                    target_id="Glia", evidence_scope="No causal claim", endpoint="RNA"))
        graph = dict(commit="123", nodes={n["id"]: n for n in (paper, node)},
                     edges=[(node["id"], paper["id"], "analysis linked to study", "", "")])
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            for kind in ("bibliographic reference", "paper evidence"):
                paper["kind"] = kind
                evidence_files(out, graph)
                card = json.loads((out / "fonti/PMID12345678.json").read_text())
                self.assertEqual(card["locators_total"], 0)
                self.assertEqual(card["derived_findings"][0]["id"], "finding:test")
                display = (out / card["page"]).read_text()
                self.assertIn("RNA &lt;control&gt;", display)
                self.assertIn("No causal claim", display)

    def test_rank_translation_matches_source_text_and_preserves_scores(self):
        def read_row(raw):
            return next(csv.DictReader(io.StringIO(raw.decode()), delimiter="\t"))

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            translations = {field: {} for field in RANK_TEXT_FIELDS}
            digest = hashlib.sha256(b"Original wording").hexdigest()
            translations["barrier"][digest] = "Reviewed wording"
            (root / RANK_ENGLISH).write_text(json.dumps(translations))
            source = dict.fromkeys(RANK_FIELDS, "")
            source.update(score="51", rank="3", barrier="Original wording", decision="New wording")
            out = io.StringIO()
            writer = csv.DictWriter(out, RANK_FIELDS, delimiter="\t", lineterminator="\n")
            writer.writeheader()
            writer.writerow(source)
            projected = english_ranking(out.getvalue().encode(), root)
            self.assertEqual(read_row(projected), {**source, "barrier": "Reviewed wording"})
            self.assertEqual(english_ranking(projected, root), projected)

    def ranking_with(self, **cells):
        source = dict.fromkeys(RANK_FIELDS, "")
        source.update(cells)
        out = io.StringIO()
        writer = csv.DictWriter(out, RANK_FIELDS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerow(source)
        return out.getvalue().encode()

    def reviewed_rank_notes(self, root, **by_field):
        translations = {field: {} for field in RANK_TEXT_FIELDS}
        for field, (source, english) in by_field.items():
            translations[field][hashlib.sha256(source.encode()).hexdigest()] = english
        (root / RANK_ENGLISH).write_text(json.dumps(translations))

    def test_a_correction_whose_source_was_reworded_is_counted_and_refused(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.reviewed_rank_notes(root, barrier=("Original wording", "Corrected wording"))
            audits = {}
            kept = english_ranking(self.ranking_with(barrier="Original wording"), root, audits)
            self.assertIn(b"Corrected wording", kept)
            self.assertEqual(translation_report(audits)[RANK_ENGLISH + ":barrier"],
                             dict(keys=1, applied=1, orphans=0, dormant=0, untranslated=0))
            require_current_translations(audits)
            # The origin is reworded: the same correction is silently not applied, so the
            # build must now name it rather than fall back to the untranslated source.
            audits = {}
            fell_back = english_ranking(self.ranking_with(barrier="Reworded origin"), root, audits)
            self.assertIn(b"Reworded origin", fell_back)
            self.assertNotIn(b"Corrected wording", fell_back)
            self.assertEqual(translation_report(audits)[RANK_ENGLISH + ":barrier"],
                             dict(keys=1, applied=0, orphans=1, dormant=0, untranslated=1))
            with self.assertRaises(ValueError) as refused:
                require_current_translations(audits)
            message = str(refused.exception)
            self.assertIn("match no current source text", message)
            self.assertIn(RANK_ENGLISH + ":barrier", message)
            self.assertIn("Corrected wording", message)

    def test_empty_cells_are_not_untranslated_and_each_field_is_counted_alone(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.reviewed_rank_notes(root, fit=("Present", "Reviewed"))
            audits = {}
            english_ranking(self.ranking_with(fit="Present", decision="Not yet reviewed"), root, audits)
            report = translation_report(audits)
            self.assertEqual(report[RANK_ENGLISH + ":decision"]["untranslated"], 1)
            self.assertEqual(report[RANK_ENGLISH + ":category"]["untranslated"], 0)
            self.assertEqual(report[RANK_ENGLISH + ":fit"]["applied"], 1)

    def test_a_key_for_a_source_that_exists_but_is_not_published_is_dormant_not_refused(self):
        table = Reviewed({"a" * 64: "Held for a later round", "b" * 64: "Gone"}, "annotations_en.json")
        table.held = {"a" * 64}
        self.assertEqual((table.dormant(), table.orphans()), (["a" * 64], ["b" * 64]))
        with self.assertRaises(ValueError):
            require_current_translations({table.name: table})
        table.held.add("b" * 64)
        require_current_translations({table.name: table})

    def test_the_held_origin_has_no_orphaned_reviewed_key(self):
        root = Path(__file__).resolve().parents[2]
        atlas = root / "disease-models/wwox/research/scientific_atlas"
        if not (root / "files/graph-curation/output/catalog.sqlite").is_file() or not list(
            (root / "files/coordination/adv-codex-loop").glob("wooree_sab_ranking_dinamico_*/snapshot_*.tsv")
        ):
            self.skipTest("the SCI_CODEX origin and the curator catalogue are not held in this checkout")
        found = audit_translations(root, atlas)
        self.assertEqual({name for name in found if name.startswith(RANK_ENGLISH)},
                         {RANK_ENGLISH + ":" + f for f in RANK_TEXT_FIELDS})
        require_current_translations(found)


    def dropped(self, words: tuple) -> list:
        notes = [("integrato", f"n{i}.md", "testo", (), f"The {word} copy.", "") for i, word in enumerate(words)]
        notes.append(("integrato", "kept.md", "testo", (), "A moment of maximum momentum.", ""))
        with tempfile.TemporaryDirectory() as temp, sqlite3.connect(":memory:") as db:
            return list(index_sources(db, Path(temp), {}, notes).values())

    def test_a_note_naming_the_female_parent_is_dropped_in_any_added_form(self):
        words = ("mom", "mum", "mamma", "madri")
        self.assertEqual(self.dropped(words), ["A moment of maximum momentum."])

    def test_a_note_naming_the_male_parent_is_dropped_in_any_added_form(self):
        words = ("dad", "papà", "paterni", "paterne")
        self.assertEqual(self.dropped(words), ["A moment of maximum momentum."])

    def test_rankings_accept_english_goal_and_scenario_names(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            row = {"compound": "Probe", "record": "atlante-wwox.html#rank"}
            write_json(root / "scenari/indice.json", {
                "revision": "v1",
                "iteration": 5,
                "ranking": {"meccanismo_preclinico": {"sviluppo": [row, {**row, "compound": "Next"}]}},
            })
            atlas = Atlas(root)
            ranks = atlas.ranks("development", 1, "preclinical mechanism")
            self.assertEqual(ranks, atlas.ranks("sviluppo", 1, "meccanismo_preclinico"))
            self.assertEqual((ranks["total"], ranks["offset"]), (2, 0))
            second = atlas.ranks("development", 1, "preclinical mechanism", offset=1)
            self.assertEqual(second["ranking"][0]["compound"], "Next")
            self.assertFalse(atlas.ranks("development", 1, "preclinical mechanism", offset=2)["ranking"])
            with self.assertRaises(ValueError):
                atlas.ranks("development", 1, "preclinical mechanism", offset=-1)
            self.assertEqual(ranks["goal_label"], "development")
            self.assertEqual(ranks["scenario_label"], "preclinical mechanism")

    def test_map_navigation_retains_direction_scope_and_each_edge_source(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            revision_file = root / "revisione.json"
            revision_file.write_text(json.dumps({"revision": "v1"}))
            one = {"id": "one", "kind": "study", "label": "First record"}
            two = {
                "id": "two",
                "kind": "observation",
                "label": "Other record",
                "details": {"endpoint": "current", "direction": "DECREASE"},
            }
            graph = {
                "commit": "v1",
                "nodes": {"one": one, "two": two},
                "edges": [
                    ["one", "two", "qualifies", "study:7", "model only"],
                    ["two", "one", "associazione", "study:9", ""],
                    ["one", "one", "document reference", "study:2", ""],
                ],
            }
            (root / "atlante-wwox.html").write_text(
                '<script id="graph-data" type="application/json">'
                + json.dumps(graph)
                + "</script>"
            )
            atlas = Atlas(root)
            self.assertEqual(atlas.explore(query="record")["total"], 2)
            self.assertEqual(atlas.explore(query="two")["records"][0]["id"], "two")
            self.assertEqual(atlas.explore(node_id="one")["total_relations"], 3)
            result = atlas.explore(node_id="one", direction="out", limit=1)
            self.assertEqual(result["total_relations"], 2)
            edge = result["relations"][0]
            self.assertEqual(
                (edge["relation"], edge["basis"], edge["qualification"]),
                ("qualifies", "study:7", "model only"),
            )
            self.assertEqual(edge["neighbor"]["direction"], "DECREASE")
            self.assertEqual(
                atlas.explore(node_id="one", direction="out", offset=1)["relations"][0][
                    "to"
                ],
                "one",
            )
            self.assertFalse(atlas.explore(node_id="missing")["found"])
            revision_file.write_text(json.dumps({"revision": "v2"}))
            with self.assertRaises(ValueError):
                atlas.explore(node_id="one")

    def test_public_map_lookup_without_downloading_the_html(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_json(root / "revisione.json", {"revision": "v1"})
            nodes = {
                "center": {"id": "center", "kind": "compound", "label": "Probe"},
                "near": {
                    "id": "near",
                    "kind": "estimate",
                    "label": "Linked",
                    "details": {"endpoint": "translation"},
                },
                "far": {
                    "id": "far",
                    "kind": "estimate",
                    "label": "Independent",
                    "path": "disease-models/wwox/report.md",
                    "line": 8,
                    "details": {
                        "endpoint": "translation",
                        "context": {"species": "mouse"},
                    },
                },
            }
            publish_map(
                root,
                {
                    "nodes": nodes,
                    "edges": [
                        ["center", "near", "qualifies", "report.md:8", "model only"]
                    ],
                    "commit": "v1",
                },
                write_json,
            )
            atlas = Atlas(root)
            near = atlas.explore(node_id="center")
            self.assertEqual(near["relations"][0]["neighbor"]["id"], "near")
            self.assertEqual(near["relations"][0]["qualification"], "model only")
            self.assertEqual(
                atlas.explore(node_id="center", direction="in")["total_relations"], 0
            )
            lateral = atlas.explore(
                node_id="center", query="translation", field="endpoint"
            )
            self.assertEqual(lateral["relation"], "retrieval match")
            (record,) = lateral["records"]
            self.assertEqual(
                (record["id"], record["matched_fields"]), ("far", ["endpoint"])
            )
            self.assertTrue(record["source"].endswith("/report.md#L8"))
            self.assertEqual(atlas.explore(query="mouse", field="model")["total"], 1)
            write_json(
                root / ("mappa/" + bucket("center") + ".json"), {"revision": "v2"}
            )
            with self.assertRaisesRegex(ValueError, "release changed"):
                Atlas(root).explore(node_id="center")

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

    def test_a_term_that_differs_only_by_punctuation_finds_its_record_and_other_forms_never_do(self):
        """2026-12-16 (ADV STRATEGY-60): 12 of 51 displayed labels missed their record. Same name apart from punctuation resolves; a different form, salt, amide or formulation stays unmatched and says so."""
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "composti").mkdir()
            names = [("Acetil-L-carnitina", "Acetyl-L-carnitine"), ("N-acetilcisteina", "N-acetylcysteine"), ("Ubichinolo-10", "Ubiquinol-10"),
                     ("Cannabidiolo purificato", "Purified cannabidiol"), ("Gemello A", "Twin-one"), ("Gemello B", "Twin one")]
            compounds, cards = [], {}
            for number, (name, label) in enumerate(names):
                record = f"composti/{number:016x}.json"
                compounds.append({"compound": name, "label": label, "record": record})
                cards[record] = {"compound": name, "label": label, "revision": "v1", "iteration": 3, "goals": {"crisi": {"score": number}}}
                (root / record).write_text(json.dumps(cards[record]))
            (root / "indice.json").write_text(json.dumps({"revision": "v1", "iteration": 3, "compounds": compounds}))
            client = Atlas(root)
            hit = client.compound("acetyl l carnitine")
            self.assertTrue(hit["ranked"]); self.assertEqual(hit["compound"], "Acetil-L-carnitina"); self.assertIn("matched_by", hit)
            self.assertNotIn("matched_by", client.compound("Acetyl-L-carnitine"))                       # the exact name behaves as before
            for term in ("NAC", "NACA", "ubiquinol", "cannabidiol", "TWIN  ONE"):                         # forms, amides, generic versus purified, and an ambiguous fold
                miss = client.compound(term)
                self.assertFalse(miss["ranked"], term)
                self.assertEqual((miss["lookup"], miss["verified_absent"]), ("not_matched", False), term)
            self.assertEqual(client.compound("ubiquinol")["matches"], ["Ubiquinol-10"])
            self.assertEqual(client.compound("cannabidiol")["matches"], ["Purified cannabidiol"])
            self.assertEqual(client.compound("NACA")["matches"], [])                                       # the amide is not routed to N-acetylcysteine

    def test_citations_have_separate_source_and_evidence_links(self):
        row = dict(
            score="75",
            rank="1",
            qualified="no",
            barrier="missing endpoint",
            decision="check surface",
            qualification_basis="unmeasured",
            record="atlante-wwox.html#rank",
        )
        dossier = {
            "path": "folder/test/README.md",
            "basis": "catalogo:row 1",
            "catalogue": "catalogo.html?q=test",
        }
        bibliography = {
            dossier["path"]: [
                {
                    "pmid": "12345678",
                    "pubmed": "https://pubmed.ncbi.nlm.nih.gov/12345678/",
                    "source": "source/path#L9",
                    "line": 9,
                    "evidence": "fonti/PMID12345678.json",
                }
            ]
        }
        html = compound_page(
            "A & B", {"crisi": row, "sviluppo": row}, [dossier], bibliography, 2
        )
        for value in (
            "A &amp; B",
            "Post-spasm epilepsy",
            "Development",
            "citation at line 9",
            "graph evidence",
        ):
            self.assertIn(value, html)
        self.assertIn(
            "An explicit SCI_CODEX catalog link is pending", compound_page("A", {}, [], {}, 2)
        )

    def test_decisive_source_links_to_the_exact_panel_record(self):
        locator_id = "PMID:42397075:" + "1" * 20
        publisher = {"label": "Supplementary Fig. S7G", "url": "https://example.org/supplement",
                     "locator": locator_id}
        record = {"kind": "compound comparison", "id": "comparison:btx_a51", "label": "BTX-A51",
                  "details": {"decision_evidence": {"availability": "partial", "source": publisher,
                      "note": "The panel reports a percentage.", "outcome": "Count absolute neuron yield."}}}
        evidence = map_record(record, "pinned")["decision_evidence"]
        row = dict(score="39", rank="3", qualified="no", barrier="Percentage only", decision="Previous rationale",
                   qualification_basis="unmeasured", record="atlante-wwox.html#rank", decision_evidence=evidence)
        html = compound_page("BTX-A51", {"sviluppo": row}, [], {}, 313)
        self.assertLess(html.index("What evidence would change the decision?"), html.index("Main limitation"))
        self.assertIn('href="../fonti/PMID42397075.html#' + locator_id + '"', html)
        self.assertIn("The panel reports a percentage.", html)
        self.assertIn("Partial evidence", html)
        self.assertIn("Count absolute neuron yield.", html)

        locator = {"id": locator_id, "anchor": "entries[9]", "label": "Displayed measure is a percentage",
                   "details": {"surface": "figure"}}
        article = paper_page("42397075", [locate(locator, "atlante-wwox.html#panel", publisher)],
                             "https://pubmed.ncbi.nlm.nih.gov/42397075/")
        self.assertIn('id="' + locator_id + '"', article)
        self.assertIn('href="https://example.org/supplement">Supplementary Fig. S7G</a>', article)
        self.assertEqual(evidence["source"]["record"], "fonti/PMID42397075.html#" + locator_id)

    def test_a_corrected_entry_carries_the_words_of_its_correction(self):
        """ADV-745: a reader who stops at the withdrawn entry must still learn it was withdrawn."""
        old = {"id": "PMID:1:old", "anchor": "entries[4]", "label": "no treated arm survives", "details": {"surface": "body"}}
        new = {"id": "PMID:1:new", "anchor": "entries[25]", "label": "CORRECTION OF entries[4]", "details": {"surface": "body"}}
        words = "The statement is withdrawn: the held text reports rescue at the higher dose."
        rows = [locate(old, "atlante-wwox.html#old", None, [{"id": "PMID:1:new", "anchor": "entries[25]", "words": words}]),
                locate(new, "atlante-wwox.html#new")]
        self.assertEqual(rows[0]["corrected_by"][0]["words"], words)
        self.assertNotIn("corrected_by", rows[1])
        article = paper_page("1", rows, "https://pubmed.ncbi.nlm.nih.gov/1/")
        before, after = article.split('id="PMID:1:new"')
        self.assertIn("Corrected by a later entry (entries[25])", before)
        self.assertIn(words, before)
        self.assertIn('href="#PMID:1:new">Read the correction', before)
        self.assertEqual(article.count("Corrected by a later entry"), 1)

    def test_compact_mode_reads_the_same_edition_and_goal_values(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "sintesi").mkdir()
            record = "0123456789abcdef.json"
            entry = {"compound": "L-serina", "label": "L-serine", "record": "composti/" + record}
            (root / "indice.json").write_text(
                json.dumps({"revision": "v1", "iteration": 7, "compounds": [entry]})
            )
            brief = {
                "compound": "L-serina",
                "revision": "v1",
                "iteration": 7,
                "goals": {"crisi": {"score": "1"}, "sviluppo": {"score": "2"}},
            }
            (root / "sintesi" / record).write_text(json.dumps(brief))
            self.assertEqual(Atlas(root).compound("L-serina", True)["goals"], brief["goals"])
            self.assertEqual(Atlas(root).compound("L-serine", True)["goals"], brief["goals"])

    def test_historical_rank_groups_only_consecutive_observed_rounds(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for iteration, score in ((1, 35), (2, 35), (4, 35), (5, 36)):
                (root / f"snapshot_{iteration}.tsv").write_text(
                    "scenario\tgoal\trank\tcompound\tscore\tqualified\n"
                    + f"base\tcrisi\t2\tA\t{score}\tno\n"
                )
            history = collect(root, [1, 2, 4, 5])
            self.assertEqual(
                history["compounds"]["A"]["crisi"],
                [[1, 2, 2, 35, "no"], [4, 4, 2, 35, "no"], [5, 5, 2, 36, "no"]],
            )
            self.assertEqual(len(history["sources"]), 4)

    def test_every_locator_code_has_a_reader_label(self):
        import deepdive_manifest
        import paper_page

        self.assertEqual(set(paper_page.PANEL), deepdive_manifest.PANEL_TEXT_RELATIONS)
        self.assertEqual(set(paper_page.SURFACES), deepdive_manifest.LOCATOR_SURFACES)

    def test_locator_distinguishes_a_sought_measure_from_an_observation(self):
        node = {
            "anchor": "Fig. 5",
            "label": "Outcome",
            "details": {
                "surface": "figure",
                "found_or_sought": "sought — lookup",
                "panel_text_relation": "panel_qualifies_text",
            },
        }
        sought = locate(node, "paper#1")
        node["details"]["found_or_sought"] = "found"
        found = locate(node, "paper#2")
        del node["details"]["found_or_sought"]
        unspecified = locate(node, "paper#3")
        self.assertEqual(
            summarize([sought, found, unspecified])["reading_status"],
            {"found": 1, "sought": 1, "unspecified": 1},
        )
        self.assertEqual(sought["panel_text_relation"], "panel_qualifies_text")

    def test_source_search_requires_exact_identity_and_preserves_scope(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "nav").mkdir()

            def asset(head, payload, tail):
                data = (head + json.dumps(payload) + tail).encode()
                name = hashlib.sha256(data).hexdigest() + ".js"
                (root / "nav" / name).write_bytes(data)
                return name

            key = "MDT-38"
            bucket = 0
            for ch in key:
                bucket = (31 * bucket + ord(ch)) % 128
            ids = asset("window.GRAPH_CHUNK(", {key: [1, 2]}, ");")
            meta = asset(
                "window.LEGEND_CATALOG=",
                {
                    "state": {"revision": "v", "scopes": {"ADV": 1, "integrato": 1}},
                    "identities": {str(bucket): ids},
                    "sources": [
                        [1, "ADV", "MDT_38_Tiratricol.md", "testo", 0, ""],
                        [2, "integrato", "entry", "testo", 0, ""],
                    ],
                },
                ";",
            )
            (root / "catalogue-index.json").write_text(
                json.dumps({"revision": "v", "asset": meta})
            )
            client = Atlas(root)
            self.assertEqual(
                client.sources("mdt_38")["by_scope"], {"ADV": 1, "integrato": 1}
            )
            self.assertEqual(
                client.sources("MDT:38", "ADV")["results"][0]["match"], "identificativo"
            )
            self.assertEqual(
                client.sources("Tiratricol", "ADV")["results"][0]["match"], "percorso"
            )
            self.assertEqual(
                client.sources("Tiratricol", "ADV")["results"][0]["dossier_group"][
                    "identifier"
                ],
                "MDT-38",
            )
            page = client.sources("MDT-38", limit=1, offset=1)
            self.assertEqual((page["total"], page["results"][0]["scope"]), (2, "integrato"))
            self.assertFalse(client.sources("MDT-38", offset=2)["results"])
            with self.assertRaises(ValueError):
                client.sources("MDT-38", offset=-1)
            (root / "nav" / ids).write_text("unrelated")
            with self.assertRaises(ValueError):
                Atlas(root).sources("MDT-38")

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
    unittest.main(verbosity=2)
