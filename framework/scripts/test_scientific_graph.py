#!/usr/bin/env python3
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import scientific_graph as atlas
import scientific_graph_sources as src


class ScientistGraphTest(unittest.TestCase):
    def test_review_is_bound_to_the_source_fields_and_survives_short_previews(self):
        rp = "RP-001"
        note = "Evidence limit. " * 22 + "Retain the comparator."
        digest = src.correction_digest({"outcome": "old"}, ["outcome"])
        header = "id\tfields\tsha256\tcorrection\n"
        row = f"{rp}\toutcome\t{digest}\t{note}\n"

        def build(outcome, other="new detail", records=row):
            text = ("id\topportunity\tstatus\tnext_action\toutcome\n"
                    f"{rp}\ttest\twaiting\t{other}\t{outcome}\n")
            with patch.object(src, "blobs", return_value=[
                    (src.CORRECTIONS, header + records), (src.PORTFOLIO, text)]):
                return src.build(None, "test", {})

        self.assertTrue(src.selected(src.CORRECTIONS))
        graph = build("old")
        short = {k: json.loads(v) for k, v in atlas.brief_rows(graph)}
        self.assertEqual(short[rp]["reviewed_correction"], note)
        correction = "correction:" + rp
        self.assertEqual(short[correction]["label"], note)
        self.assertEqual(short[correction]["source"], src.CORRECTIONS + ":2")
        self.assertEqual(short[rp]["links"][0][1:], ["corrects interpretation", correction])
        self.assertIn(correction, build("old", "changed action")["nodes"])
        stale = build("new")
        self.assertNotIn(correction, stale["nodes"])
        self.assertNotIn("reviewed_correction", stale["nodes"][rp]["details"])
        self.assertIn(rp, stale["finding_review"][src.PORTFOLIO])
        with self.assertRaises(ValueError):
            build("old", records=row + row)

    def test_manifest_receipt_must_bind_the_same_study_and_source(self):
        document = dict(pmid="12345678", receipt="r", source_artifacts=[dict(path="paper", sha256="hash")],
                        verbatim_locators=dict(entries=[dict(anchor="Figure 2", artifact="paper",
                                                           surface="figure", snippet="recorded passage")]))
        reading = dict(study_id={"pmid": "12345678"}, source_locator="paper", source_fingerprint="hash",
                       coverage={"figures": "read"})
        for receipts, bound in (({"r": reading}, True), ({}, False),
                                ({"r": dict(reading, source_fingerprint="wrong")}, False),
                                ({"r": dict(reading, coverage={"figures": "captions_only"})}, False),
                                ({"r": dict(reading, coverage={"figures": "not_read"})}, False),
                                ({"r": dict(reading, study_id={"pmid": "99999999"})}, False)):
            graph = src.Graph()
            src.manifest(graph, "test.json", json.dumps(document), receipts)
            locator = next(n for n in graph.nodes.values() if n["kind"] == "source locator")
            self.assertEqual(locator["details"].get("receipt_bound", False), bound)

    def test_versioned_finding(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            def commit():
                subprocess.run(["git", "add", src.RESEARCH], cwd=root, check=True)
                subprocess.run(["git", "-c", "user.name=Tester", "-c", "user.email=t@example.invalid",
                                "commit", "-qm", "test"], cwd=root, check=True)
                return atlas.graph_at(root, "HEAD")
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            rp = root / src.PORTFOLIO
            rp.parent.mkdir(parents=True)
            note = rp.parent / "result.md"
            path = note.relative_to(root).as_posix()
            rp.write_text("id\ttheme\topportunity\tstatus\tsources\nRP-001\tglia\ttest\topen\tresult.md\n")
            note.write_text("PMID 12345678\n[finding:test] **Premise.** Matched conditions.")
            g = commit()
            self.assertIn(path, g["finding_review"])
            self.assertTrue(any(e[2] == "lists source" for e in g["edges"]))
            classification = note.with_suffix(".finding.json")
            data = dict(id="test", pmid="12345678", portfolio="RP-001", source=note.name,
                        classification="EXPANSION", reading_depth="dataset_only", line=1,
                        topics=["Glia"], finding="test", limits="exploratory", endpoint="RNA", context="sample")
            def classify():
                data["source_blob"] = subprocess.check_output(
                    ["git", "hash-object", str(note)], cwd=root, text=True).strip()
                classification.write_text(json.dumps(data))
                return commit()
            data.update(attribution="Example lab", version="1", evidence_sets=["study-a"])
            g = classify()
            details = g["nodes"]["finding:test"]["details"]
            self.assertEqual((details["attribution"], details["version"]), ("Example lab", "1"))
            self.assertIn("evidence-set:study-a", g["nodes"])
            self.assertTrue(any(e[:3] == ("finding:test", "evidence-set:study-a", "analyses input")
                                for e in g["edges"]))
            for invalid in (["study-a", "study-a"], ["bad path"], "study-a", [None]):
                data["evidence_sets"] = invalid
                with self.assertRaisesRegex(ValueError, "evidence_sets"):
                    classify()
            data["evidence_sets"] = ["study-a"]
            classify()
            self.assertFalse(g["finding_review"])
            self.assertEqual(g["nodes"]["PMID:12345678"]["kind"], "bibliographic reference")
            self.assertEqual(g["nodes"]["finding:test"]["details"]["evidence_scope"], "exploratory")
            self.assertTrue(any(e[:2] == ("finding:test", "topic:glia") for e in g["edges"]))
            # The target sorts later. A genuine deletion must still raise a review.
            later = note.with_name("z.finding.json")
            later.write_text(json.dumps(dict(data, id="later")))
            data["related"] = ["finding:later"]
            linked = classify()
            self.assertNotIn(path, linked["finding_review"])
            self.assertTrue(any(e[:2] == ("finding:test", "finding:later") for e in linked["edges"]))
            nodes = linked["nodes"]
            premise, = nodes["finding:test"]["details"]["consultation"]["assumptions"]
            self.assertEqual(premise["source_blob"], data["source_blob"])
            self.assertEqual(nodes["finding:later"]["details"]["consultation"]["assumptions"], [])
            neutral = src.consultation.evidence(nodes, "finding:test")
            self.assertNotIn("Matched conditions", json.dumps(neutral))
            later.unlink()
            self.assertIn("finding:later", commit()["finding_review"][path])
            del data["related"]
            note.write_text("revised PMID 12345678")
            g = commit()
            self.assertIn(path, g["finding_review"])
            self.assertNotIn("finding:test", g["nodes"])
            self.assertNotIn("evidence-set:study-a", g["nodes"])
            self.assertNotIn(premise["premise_id"], g["nodes"])
            data.update(version="2", limits="revised scope")
            revised = classify()["nodes"]["finding:test"]["details"]
            self.assertEqual((revised["version"], revised["evidence_scope"]), ("2", "revised scope"))
            data["withdrawn"] = True
            self.assertNotIn("finding:test", classify()["nodes"])
            del data["withdrawn"]
            data["pmid"] = "99999999"
            self.assertNotIn("finding:test", classify()["nodes"])
            classification.unlink()
            self.assertIn(path, commit()["finding_review"])

    def test_related_finding_requires_unambiguous_catalogue_link(self):
        path = src.DRUG + "continuous_compounds/"
        graph = {"nodes": {"finding:test": {"kind": "classified finding"}},
                 "edges": [("finding:test", "compound:a", "related question only", "card", "")]}
        for key in ("a", "b"):
            graph["nodes"]["compound:" + key] = {"kind": "compound", "path": path + "README.md"}
            graph["edges"].append(("compound:" + key, key, "dossier", "ref", ""))
            graph["nodes"][key] = {"kind": "dossier", "path": path + key + "/README.md"}
            graph["edges"].append(("working-compound:x", key, "catalogued dossier association", "ref", ""))
        atlas.link_research_context(graph)
        self.assertEqual(len(graph["edges"]), 5)
        graph["edges"].pop()
        atlas.link_research_context(graph)
        self.assertEqual(graph["edges"][-1][:3], ("working-compound:x", "finding:test", "related research"))

    def test_immutable_revision_and_diffs(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            def git(*args):
                return subprocess.check_output(["git", "-c", "user.name=Tester", "-c", "user.email=t@example.invalid", *args], cwd=root)
            git("init", "-q")
            path = root / src.PORTFOLIO
            path.parent.mkdir(parents=True)
            header = "id\ttheme\topportunity\tdecision\tpriority\tstatus\n"
            path.write_text(header + "RP-001\tglia\tfirst question\tcompare\tP1\topen\n")
            git("add", ".")
            git("commit", "-qm", "initial")
            original = atlas.graph_at(root, "HEAD")
            path.write_text(header + "RP-001\tglia\trevised question\tcompare\tP1\topen\n")
            self.assertEqual(atlas.graph_at(root, "HEAD")["nodes"]["RP-001"]["label"], "first question")
            git("add", str(path))
            git("commit", "-qm", "revision")
            updated = atlas.graph_at(root, "HEAD")
            delta = atlas.diff(original, updated, 2)
            self.assertEqual(delta["revised"]["items"], ["RP-001"])
            self.assertEqual(atlas.graph_at(root, "HEAD^")["nodes"], original["nodes"])

    def test_unverified_or_inactive_intervention_inputs_are_rejected(self):
        for row in (dict(input_sha256="changed"), dict(withdrawn=True),
                    dict(input={"disease_assertion": {"id": "test"}, "disease_assertions": []})):
            with self.assertRaises(ValueError):
                src.card(src.Graph(), "test.card.json", json.dumps(row))

    def test_all_archived_assertions_are_projected_verbatim(self):
        folder = atlas.ROOT / src.DRUG
        files = sorted(path for group in ("cards", "cards_early")
                       for path in (folder / group).glob("*.card.json"))
        if not files:
            self.skipTest("no archived cards")
        g = src.Graph()
        for path in files:
            card = json.loads(path.read_text())
            src.card(g, path.relative_to(atlas.ROOT).as_posix(), path.read_text())
            cid = "card:" + path.name.removesuffix(".card.json")
            packet = card["input"]
            diseases = packet.get("disease_assertions", [packet.get("disease_assertion")])
            for row in diseases + packet["drug_assertions"]:
                self.assertEqual(g.nodes[cid + ":" + row["id"]]["details"], row)
            self.assertEqual(g.nodes[cid]["details"]["input_sha256"], card["input_sha256"])

    def test_card_cites_each_manifest_with_its_own_indices(self):
        first = src.RESEARCH + "deepdive_manifests/PMID31340538.json"
        second = src.RESEARCH + "deepdive_manifests/PMID33914858.json"
        locator = f"{first} entries[5]; {second} entries[29], [39]; other note [88]"
        g = src.Graph()
        src.card(g, "demo.card.json", json.dumps({"input": {
            "disease_assertion": {"id": "test", "locator": locator}}}))
        self.assertEqual([edge[1] for edge in g.pending if edge[2] == "cites locator"],
                         [first + "|entries[5]", second + "|entries[29]", second + "|entries[39]"])
        short = first.removeprefix(src.RESEARCH)
        self.assertEqual(list(src.assertion_locators(short + " entries 0, 3 and 5 (Figure 4)")),
                         [first + f"|entries[{i}]" for i in [0, 3, 5]])
        self.assertEqual(list(src.assertion_locators(short + " entries 5 to 9")), [])
        self.assertEqual(list(src.assertion_locators(short + " Fig. 3 [9]")), [])

    def test_assertion_revision_visible_even_beyond_the_excerpt(self):
        def read(note):
            graph = src.Graph()
            value = {"input": {"drug_assertions": [{"id": "T", "direction": "unknown",
                     "measured_result_note": "long " * 70 + note, "shared_origin": "pooled"}]}}
            src.card(graph, "x.card.json", json.dumps(value))
            graph.finish()
            return json.loads(dict(atlas.brief_rows(dict(nodes=graph.nodes, edges=graph.edges)))["card:x:T"])
        a, b = read("earlier"), read("later")
        self.assertEqual(a["shared_origin"], "pooled")
        self.assertEqual(a["measured_result_note"], b["measured_result_note"])
        self.assertNotEqual(a["assertion_sha256"], b["assertion_sha256"])

    def test_negative_and_context_travel_with_assertions(self):
        g = src.Graph()
        obj = {"input": {"candidate": {"name": "example"}, "evidence_against": ["competing explanation"],
                         "drug_assertions": [{"id": "A1", "target_id": "network response", "direction": "DECREASE",
                                             "context": {"species": "mouse", "developmental_stage": "juvenile"}}]},
               "epistemic_status": "hypothesis"}
        src.card(g, "x.card.json", json.dumps(obj))
        g.finish()
        self.assertEqual(g.nodes["card:x"]["details"]["evidence_against"], ["competing explanation"])
        matches = atlas.search({"nodes": g.nodes}, "network", "drug assertions", "juvenile")
        self.assertEqual([n["id"] for n in matches], ["card:x:A1"])
        self.assertEqual(atlas.search({"nodes": g.nodes}, "network", context="adult"), [])
        self.assertTrue(any(e[2] == "in context: species" for e in g.edges))

    def test_a_need_with_window_states_is_searchable_and_keeps_every_note(self):
        g = src.Graph()
        states = [{"state": "prevented_early_window", "note": "first note"}, {"state": "recovered_post_onset_model", "note": "second note"}]
        entries = [{"need": "NEED-X", "question": "gene addition window", "window_state": states, "cards": []},
                   {"need": "NEED-Y", "question": "another question", "cards": []}]
        src.frontiers(g, src.NEEDS, json.dumps({"entries": entries}))
        node = g.nodes["need:NEED-X"]
        self.assertEqual(node["status"], "prevented_early_window · recovered_post_onset_model")
        self.assertEqual(g.nodes["need:NEED-Y"]["status"], "")
        self.assertEqual(node["details"]["window_state"], states)
        found = atlas.search({"nodes": g.nodes}, "gene addition", status="recovered_post_onset")
        self.assertEqual([n["id"] for n in found], ["need:NEED-X"])
        self.assertEqual([n["id"] for n in atlas.search({"nodes": g.nodes}, "second note")], ["need:NEED-X"])

    def test_locators_preserve_direction_of_qualification(self):
        g = src.Graph()
        path = src.RESEARCH + "deepdive_manifests/PMID12345678.json"
        data = {"pmid": "12345678", "verbatim_locators": {"entries": [
            {"proposition": "text conclusion", "snippet": "first", "anchor": "results"},
            {"proposition": "panel qualifier", "snippet": "second", "anchor": "panel B",
             "panel_text_relation": "panel_qualifies_text", "qualifies": "entries[0]"}]}}
        src.manifest(g, path, json.dumps(data))
        g.finish()
        a, b = [g.aliases[path + "|entries[" + str(i) + "]"] for i in (0, 1)]
        graph = {"nodes": g.nodes, "edges": g.edges}
        route = atlas.walk(graph, a, b, 1, 2)["route"][0]
        self.assertEqual((route["relation"], route["direction"], route["basis"]), ("qualifies", "in", path + "|entries[1]"))
        self.assertFalse(atlas.walk(graph, a, b, 0, 2)["found"])

    def test_a_correction_declared_at_another_entry_points_at_the_corrected_one(self):
        """ADV-745: entry 4 of one manifest was withdrawn by a later append-only entry and nothing pointed at it.

        A `contradicts_locator` naming ANOTHER entry becomes the existing "contradicts" edge, carrying the
        declared words; one naming the entry itself is that entry's own revision note and makes no edge.
        """
        g = src.Graph()
        path = src.RESEARCH + "deepdive_manifests/PMID12345678.json"
        words = "The statement in entry 0 is withdrawn."
        data = {"pmid": "12345678", "verbatim_locators": {"entries": [
            {"proposition": "old statement", "snippet": "first", "anchor": "results"},
            {"proposition": "own revision", "snippet": "second", "anchor": "panel B",
             "contradicts_locator": {"manifest": path, "entry": 1, "what_changed": "re-read"}},
            {"proposition": "correction", "snippet": "third", "anchor": "later",
             "contradicts_locator": {"manifest": path, "entry": 0, "what_changed": words}}]}}
        src.manifest(g, path, json.dumps(data))
        g.finish()
        ids = [g.aliases[path + "|entries[" + str(i) + "]"] for i in range(3)]
        found = [e for e in g.edges if e[2] == "contradicts"]
        self.assertEqual([(a, b, note) for a, b, _, _, note in found], [(ids[2], ids[0], words)])

    def test_evidence_identity_and_cross_reference_have_different_edges(self):
        g = src.Graph()
        data = {"kind": "claim_node", "id": "CLAIM 001", "evidential_papers": ["PAPER 001"],
                "cross_reference_papers": ["PAPER 002"]}
        src.pathograph(g, src.PATHOGRAPH, json.dumps(data))
        for id_ in ("claim_registry_current:CLAIM 001", "paper_registry_current:PAPER 001",
                    "paper_registry_current:PAPER 002"):
            g.node(id_, "record", id_, "fixture")
        g.finish()
        self.assertEqual({e[1]: e[2] for e in g.edges}, {
            "paper_registry_current:PAPER 001": "declared evidence",
            "paper_registry_current:PAPER 002": "cross-reference only"})

    def test_open_question_preserves_uncertainty_about_the_evidence(self):
        graph = src.Graph()
        header = "qid\tquestion_text_max300\tdecision_at_stake_max200\tstatus\n"
        rows = "WO-001\tQuestion\tChange the test\tOPEN\nWO-002\tClosed\tNo action\tCONCLUDED\n"
        src.frontiers(graph, src.QUESTIONS, header + rows)
        self.assertEqual(graph.nodes["WO-001"]["details"]["decision_evidence"], {
            "decision": "Change the test", "availability": "unrecorded",
        })
        self.assertNotIn("decision_evidence", graph.nodes["WO-002"]["details"])

    def test_map_treats_markup_as_data(self):
        g = {"nodes": {"a": {"label": "</script><script>untrusted()"}}, "edges": []}
        output = atlas.map_bytes(g).decode()
        self.assertNotIn("</script><script>untrusted()", output)
        payload = output.split('type="application/json">', 1)[1].split("</script>", 1)[0]
        self.assertEqual(json.loads(payload), g)

    def test_local_scores_numeric_order_goal_and_scope(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for cycle in (9, 10):
                (root / f"snapshot_{cycle}.tsv").write_text(
                    "goal\tcompound\tscenario\tscore\tdecision\tqualified\n"
                    f"crisi\tTest name\tbase\t{cycle}\tcheck\tno\n"
                    "sviluppo\tTest name\tbase\t5\tcheck\tno\n")
            subset = atlas.rankings(root, root, "crisi", "base", "Test", 1)
            self.assertEqual((subset["iteration"], subset["items"][0]["score"]), (10, "10"))
            node = {"kind": "compound", "id": "compound:test_name", "label": "Test name"}
            evidence = {"outcome": "count absolute yield", "availability": "partial",
                        "source": {"url": "https://example.org/panel"}, "goal": "development"}
            comparison = {"kind": "compound comparison", "id": "comparison:test_name",
                          "label": "Test name", "details": {"decision_evidence": evidence}}
            public = {"nodes": {node["id"]: node, comparison["id"]: comparison}, "edges": []}
            private = atlas.working_layer(public, root, root)
            self.assertEqual(len(public["nodes"]), 2)
            self.assertEqual(private["nodes"]["working:base:sviluppo:Test name"]["details"]["decision_evidence"],
                             evidence)
            self.assertEqual(private["nodes"]["working:base:crisi:Test name"]["details"]["decision_evidence"],
                             {"outcome": "check", "availability": "unrecorded"})
            self.assertEqual(len(private["edges"]), 2)
            self.assertTrue(all(e[1] == node["id"] for e in private["edges"]))

    def test_rank_catalog_joins_across_languages_only_for_the_same_iteration(self):
        with tempfile.TemporaryDirectory() as temp:
            p = Path(temp)
            graph = {"commit": "pinned", "nodes": {}}
            source = src.DRUG + "continuous_compounds/acadesine/README.md"
            snapshot = p / "snapshot_10.tsv"
            header = "file\tcomposto iniziale associato\tstato indice\n"
            text = header + source + "\tAcadesina\tassociato\n"
            (p / "catalogo_9.tsv").write_text(text)
            self.assertEqual(atlas.catalog_links(graph, p, snapshot, 10, {"Acadesina"}), ({}, {}))
            (p / "catalogo_10.tsv").write_text(text + "../hidden.md\tAcadesina\tassociato\n")
            with patch.object(src, "tree_blobs", return_value=("pinned", {source: "blob"})):
                links, meta = atlas.catalog_links(graph, p, snapshot, 10, {"Acadesina"})
            self.assertEqual(links["Acadesina"], {("source:" + source, "catalogo_10.tsv:row 2")})
            self.assertEqual(meta["names_with_catalogued_sources"], 1)

    def test_short_route_preserves_critical_fields_and_prioritizes_objections(self):
        g = src.Graph()
        g.node("root", "classified finding", "measured result", "source.md", status="EXPANSION",
               details=dict(evidence_scope="limit " * 90, reading_depth="dataset_only",
                            context="other model", endpoint="RNA"))
        for i in range(12):
            g.node(str(i), "record", str(i), "source.md")
            g.link("root", str(i), "citation")
        g.link("9", "root", "qualifies")
        g.link("8", "root", "contradicts")
        g.finish()
        graph = {"nodes": g.nodes, "edges": g.edges, "commit": "rev"}
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            atlas.prepare_briefs(root, graph)
            path = root / atlas.BRIEF_INDEX
            row = atlas.read_brief_index(path, atlas.brief_signature("rev"), "root")
            self.assertEqual(row["limits"], "limit " * 90)
            self.assertEqual(row["total_links"], 14)
            self.assertEqual(len(row["links"]), 10)
            self.assertEqual([edge[1] for edge in row["links"][:2]], ["contradicts", "qualifies"])
            self.assertIsNone(atlas.read_brief_index(path, atlas.brief_signature("new"), "root"))
            path.write_bytes(b"damaged")
            self.assertIsNone(atlas.read_brief_index(path, atlas.brief_signature("rev"), "root"))
            with patch.object(atlas.tempfile, "TemporaryDirectory", side_effect=PermissionError):
                self.assertEqual(atlas.prepare_briefs(root, graph, "root"), row)

    def test_a_clipped_waiting_condition_is_restored_from_the_row_at_the_commit(self):
        long_condition = "wait for the table " + "x" * 280 + " Re-check 2026-12-21: a date to look, not a delivery date"
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            def git(*args):
                subprocess.run(["git", "-c", "user.name=Tester", "-c", "user.email=t@example.invalid",
                                *args], cwd=root, check=True)
            git("init", "-q")
            row = root / src.PORTFOLIO
            row.parent.mkdir(parents=True)
            row.write_text("id\topportunity\tstatus\tdecision\tresume_when\tnext_action\n"
                           "RP-002\tcase\twaiting\tshort\t" + long_condition + "\tn\n"
                           "RP-003\tcase\twaiting\tshort\tshort condition 2026-12-21\tn\n")
            git("add", src.PORTFOLIO)
            git("commit", "-qm", "record")
            stored = atlas.prepare_briefs(root, atlas.graph_at(root, "HEAD"), "RP-002")
            self.assertTrue(stored["resume_when"].endswith(atlas.EXCERPT_MARK))
            self.assertNotIn("2026-12-21", stored["resume_when"])
            full = atlas.brief(root, "HEAD", "RP-002", 2)
            self.assertEqual(full["resume_when"], long_condition)
            self.assertEqual(full["restored_in_full"], ["resume_when"])
            whole = atlas.brief(root, "HEAD", "RP-003", 2)
            self.assertEqual(whole["resume_when"], "short condition 2026-12-21")
            self.assertNotIn("restored_in_full", whole)

    def test_notes_respect_revision_and_ignore_bare_mentions(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            def git(*args):
                subprocess.run(["git", "-c", "user.name=Tester", "-c", "user.email=t@example.invalid",
                                *args], cwd=root, check=True)
            git("init", "-q")
            row = root / src.PORTFOLIO
            row.parent.mkdir(parents=True)
            def commit(text):
                row.write_text("id\topportunity\tstatus\tnext_action\nRP-002\tcase\topen\t" + text + "\n")
                git("add", src.PORTFOLIO)
                git("commit", "-qm", "record")
            commit("See ADV-003. ADV-005 2026-12-03 CORRECTION to ADV-003. ADV-006 2026-12-04 revised")
            result = atlas.brief(root, "HEAD", "RP-002", 2, ["ADV-005", "ADV-003"])
            self.assertEqual(result["dated_notes"], ["ADV-005", "ADV-006"])
            self.assertEqual(result["correction_flags"], ["ADV-005"])
            self.assertEqual(result["selected_notes"], ["ADV-005 2026-12-03 CORRECTION to ADV-003."])
            self.assertEqual(result["missing_notes"], ["ADV-003"])
            with patch.object(atlas, "graph_at", side_effect=AssertionError):
                self.assertFalse(atlas.brief(root, "HEAD", "unknown", 1)["found"])
            commit("withdrawn")
            self.assertNotIn("dated_notes", atlas.brief(root, "HEAD", "RP-002", 2))

    def test_correction_language_outside_the_preview_is_pointed_at_by_field_and_offset_only(self):
        """2026-12-15 (ADV STRATEGY-44): a correction in why_now, in an unnumbered part of next_action or in the hidden tail of outcome was reachable from nothing in the brief."""
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            def git(*args):
                subprocess.run(["git", "-c", "user.name=Tester", "-c", "user.email=t@example.invalid", *args], cwd=root, check=True)
            git("init", "-q")
            row = root / src.PORTFOLIO
            row.parent.mkdir(parents=True)
            head = "id\topportunity\tstatus\twhy_now\tnext_action\toutcome\n"
            def commit(why, nxt, out):
                row.write_text(head + f"RP-003\tcase\topen\t{why}\t{nxt}\t{out}\n")
                git("add", src.PORTFOLIO); git("commit", "-qm", "record")
            tail = "x" * 300
            commit("ADV-619 dated line, then CORRECTED the same evening", "ADV-622 corrected twice. ADV-630 2026-12-14 CORRECTION to ADV-622. ADV-631 2026-12-15 note", tail + " the claim was WITHDRAWN here")
            result = atlas.brief(root, "HEAD", "RP-003", 2)
            pointers = result["correction_language_outside_preview"]
            self.assertEqual([p.split(":")[0] for p in pointers], ["why_now", "next_action", "outcome"])
            self.assertIn("first at character 8 of", pointers[1])                       # the unnumbered text before the first dated note
            self.assertEqual(result["correction_flags"], ["ADV-630"])                  # the flagged numbered note is not pointed at twice (one match left, the unnumbered one)
            self.assertIn("1 match(es)", pointers[1])
            self.assertNotIn("WITHDRAWN", json.dumps(result)); self.assertNotIn("CORRECTED", json.dumps(result))      # no text is copied
            commit("ADV-619 ADV-623 mention only", "ADV-640 2026-12-15 plain note", "short outcome with a correction in the first words")
            plain = atlas.brief(root, "HEAD", "RP-003", 2)
            self.assertNotIn("correction_language_outside_preview", plain)               # a bare ADV identifier and an in-preview word alert nothing

    def test_a_note_ends_at_the_next_explicit_heading_even_when_that_has_no_selectable_id(self):
        """2026-12-15 (ADV STRATEGY-47): `| ADV <date> (ADV-n)` was swallowed by the numbered note before it and its own id reported missing; `|| IT55 <date>` text was credited to the ADV note before it."""
        text = ("See ADV-591 in passing. ADV-414 2026-12-01 first plain note. || IT55 2026-12-07 later author CORRECTED a count. "
                "ADV-417 2026-12-04 numbered note. | ADV 2026-12-07 (ADV-591, SCI): own paragraph. | ADV 2026-11-25 (ADV-242, ADV-244, SCI): two ids. "
                "| ADV 2026-12-08 bare heading. ADV-417 2026-12-09 repeated id.")
        spans = atlas.note_spans(text)
        self.assertEqual([ref for ref, *_ in spans], ["ADV-414", None, "ADV-417", "ADV-591", None, None, "ADV-417"])
        notes = dict(atlas.review_notes(text))
        self.assertNotIn("IT55", notes["ADV-414"]); self.assertNotIn("CORRECTED", notes["ADV-414"])      # a later author is not credited to the earlier note
        self.assertNotIn("own paragraph", notes["ADV-417"]); self.assertTrue(notes["ADV-591"].startswith("ADV 2026-12-07 (ADV-591"))
        self.assertEqual([r for r, _ in atlas.review_notes(text)].count("ADV-417"), 2)                    # a repeated id keeps both passages
        self.assertEqual(len(atlas.unindexed_headers(text)), 3)                                           # IT55, two ids, bare ADV: bounded, never attributed
        self.assertNotIn("See ADV-591", " ".join(note for _, note in atlas.review_notes(text)))         # a bare mention is no heading
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            def git(*args):
                subprocess.run(["git", "-c", "user.name=Tester", "-c", "user.email=t@example.invalid", *args], cwd=root, check=True)
            git("init", "-q")
            row = root / src.PORTFOLIO
            row.parent.mkdir(parents=True)
            row.write_text("id\topportunity\tstatus\tnext_action\nRP-009\tcase\topen\t" + text + "\n")
            git("add", src.PORTFOLIO); git("commit", "-qm", "record")
            result = atlas.brief(root, "HEAD", "RP-009", 2, ["ADV-591", "ADV-414"])
            self.assertEqual(result["missing_notes"], [])
            self.assertEqual(len(result["unindexed_headers"]), 3)
            self.assertNotIn("CORRECTED", " ".join(result["selected_notes"]))
            self.assertNotIn("ADV-414", result.get("correction_flags", []))                                # the correction sits in the IT55 segment, not in that note

    def test_usage_is_aggregate_and_locally_reproducible(self):
        with tempfile.TemporaryDirectory() as temp:
            p = Path(temp)
            atlas.record_usage(p, "open", 0.1, 500)
            atlas.record_usage(p, "open", 0.3, 900)
            self.assertEqual(atlas.usage(p)["actions"]["open"]["median_output_bytes"], 700)
            self.assertIsNone(atlas.usage(p)["provider_tokens"])
            atlas.record_usage(p, "brief", 0.1, 200, measured=True)
            atlas.record_usage(p, "brief", 0.1, 100, matched=False)
            with atlas.usage_file(p).open("a") as out:
                out.write("malformed\n")
            result = atlas.usage(p)
            self.assertEqual(result["invalid_rows"], 1)
            self.assertEqual(result["measurements_excluded"], 1)
            self.assertEqual(result["actions"]["brief"]["empty"], 1)
            self.assertEqual(result["observations"], 3)
            self.assertEqual(atlas.usage(p, since="2100-01-01")["observations"], 0)



class LiveFindings(unittest.TestCase):
    """2026-12-15 (ADV): a *.finding.json whose `limits` was 691 characters (the bound is 600) landed with the gate PASS and broke `open finding:<id>` and the Atlas read. The landing selector runs this class for any changed finding file (2 s)."""

    def test_every_committed_finding_file_builds_into_the_graph(self):
        root = atlas.ROOT
        files = subprocess.check_output(["git", "ls-files", "-z", "--", "disease-models/wwox/research/*.finding.json"], cwd=root, text=True).split("\0")
        files = [f for f in files if f]
        if not files:
            self.skipTest("no committed finding file in this checkout")
        graph = atlas.graph_at(root, "HEAD")       # raises ValueError with the file name for an invalid field, a bad identity or a duplicate id: the Atlas read would fail the same way
        nodes = [n for n in graph["nodes"].values() if n["kind"] == "classified finding"]
        self.assertEqual(len(nodes) + graph["unresolved"].get("finding needs review", 0), len(files))

if __name__ == "__main__":
    unittest.main(verbosity=2)
