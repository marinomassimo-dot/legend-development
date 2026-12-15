import re
import tempfile
import unittest
from pathlib import Path

import repurposing_compound_analyses as analyses
from repurposing_shareable_audit import split_dossier_backlinks


class CompoundAnalyses(unittest.TestCase):
    def test_cortical_screen_is_exposure_specific_and_does_not_assign_a_rank(self):
        dr = Path(__file__).resolve().parents[2] / analyses.DATA_PATH
        profiles = analyses.cortical_rna_profiles(dr)
        self.assertEqual(len(profiles), 218)
        self.assertEqual({key for key, row in profiles.items() if row["selective"]},
                         {"methsuximide", "omeprazole", "tadalafil"})
        self.assertEqual(sum(r["guarded"] for r in profiles.values()), 8)
        self.assertFalse(any(r["robust"] or r["functional_recovery"] is not None for r in profiles.values()))
        self.assertEqual(profiles["memantine"]["form"], "Memantine·HCl")
        self.assertNotIn("gabapentin", profiles)
        self.assertNotIn("mhd", profiles)
        self.assertGreater(profiles["ramipril"]["delta"]["NPTX2"], .15)
        self.assertFalse(profiles["ramipril"]["selective"])
        self.assertEqual([key for key, r in profiles.items() if r["robust_floor"]], ["ramipril"])
        self.assertEqual(profiles["ramipril"]["active_comparisons"], {3: False, 5: False, 10: False})
        self.assertNotIn("active_comparisons", profiles["oxcarbazepine"])
        self.assertEqual(profiles["oxcarbazepine"]["nominal_uM"], 100)
        cards = analyses.load_cards(dr)
        self.assertNotIn("cortical_rna", cards["perampanel"])
        self.assertEqual(cards["pioglitazone"]["cortical_rna"]["form"], "Pioglitazone·HCl")
        self.assertEqual(cards["pioglitazone"]["rna_context"]["coverage"], "cortical_and_genetic")
        self.assertIsNone(cards["pioglitazone"]["cortical_rna"]["functional_recovery"])
        card = cards["methsuximide"]
        self.assertEqual(card["cortical_rna"], profiles["methsuximide"])
        detail = analyses.render_card("methsuximide", card, "Test", set())
        self.assertIn("GSM2983479", detail)
        self.assertIn("functional rescue were unmeasured", detail)
        self.assertIn("depended on the reference", detail)
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(analyses.cortical_rna_profiles(Path(directory)), {})

    def test_rna_context_does_not_conflate_models_or_create_new_cards(self):
        dr = Path(__file__).resolve().parents[2] / analyses.DATA_PATH
        notes = analyses.contextual_rna_notes(dr)
        self.assertEqual(len(notes), 13)
        self.assertEqual(notes["parthenolide"]["coverage"], "formulation_only")
        cards = analyses.load_cards(dr)
        for slug in ("riboflavin", "dalfampridine", "d_biotin"):
            self.assertNotIn("cortical_rna", cards[slug])
            self.assertEqual(cards[slug]["rna_context"], notes[slug])
        self.assertIn("epileptiform", analyses.render_card("dalfampridine", cards["dalfampridine"], "Test", set()))
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(analyses.contextual_rna_notes(Path(directory)), {})

    def test_every_rna_context_link_the_renderer_emits_passes_the_shareable_link_audit(self):
        """2026-12-15 (peer review via ADV): the Pages build went red because the renderer emitted a link the audit refuses; the content check above never looked at the href.
        The hrefs of every card that carries an rna_context are passed through the same `link_checks` the package build runs."""
        import repurposing_shareable_audit as au
        dr = Path(__file__).resolve().parents[2] / analyses.DATA_PATH
        cards = analyses.load_cards(dr)
        with_context = [slug for slug, card in cards.items() if card.get("rna_context")]
        self.assertGreaterEqual(len(with_context), 1)
        seen = set()
        for slug in with_context:
            html = analyses.render_card(slug, cards[slug], "Test", set())
            seen.update(re.findall(r'href="(https://github[^"]*)"', html))
            report = au.Report()
            au.link_checks(f"<html><body>{html}</body></html>", report)
            self.assertEqual([v for v in report.violations if v["kind"].startswith("link-")], [], slug)
        self.assertTrue(any("/extension" in h for h in seen), seen)                       # the two-level link is really among them
        report = au.Report()
        au.link_checks(f'<html><body><a href="{analyses.REPOSITORY}{analyses.DATA_PATH}arc_egr1_screen_20261214/extension13/private.md">x</a></body></html>', report)
        self.assertIn("link-host-not-public-reference", [v["kind"] for v in report.violations])    # an unrelated path in the same folder stays refused

    def test_no_card_prints_a_concentration_in_the_cortical_or_context_rna_detail(self):
        """2026-12-15: 29 cards printed the screen's nominal concentration and time ("Mouse cortical RNA"); the gate counted 39 CONCENTRATION_FIGURE matches instead of the earlier 10.
        Every rendered card with cortical_rna or rna_context is passed through the gate's own pattern; the screen's data table keeps its values (source deposit, not card text)."""
        import importlib.util
        root = Path(__file__).resolve().parents[2]
        spec = importlib.util.spec_from_file_location("gate_for_concentration", root / "scripts" / "public_release_gate.py")
        import sys
        gate = importlib.util.module_from_spec(spec); sys.modules[spec.name] = gate; spec.loader.exec_module(gate)
        cards = analyses.load_cards(root / analyses.DATA_PATH)
        checked = 0
        for slug, card in cards.items():
            if not (card.get("cortical_rna") or card.get("rna_context")):
                continue
            text = gate.visible_text(analyses.render_card(slug, card, "Test", set()))
            if card.get("cortical_rna"):
                self.assertIn("Mouse cortical RNA", text, slug)
            checked += 1
            start = text.find("Mouse cortical RNA")
            detail = text[start:text.find("RNA screen and limitations", start)] if start >= 0 else ""
            self.assertEqual(gate.CONCENTRATION_FIGURE.findall(detail), [], slug)
            self.assertFalse(re.search(r"\bµM\b|\b8 h\b", detail), slug)
        self.assertGreaterEqual(checked, 20)

    def test_cortical_screen_rejects_duplicate_drug_profiles(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            folder = root / analyses.RNA_SCREEN
            folder.mkdir()
            source = Path(__file__).resolve().parents[2] / analyses.DATA_PATH / analyses.RNA_SCREEN / "profiles.tsv"
            header, row = source.read_text().splitlines()[:2]
            (folder / "profiles.tsv").write_text("\n".join([header, row, row]))
            with self.assertRaises(ValueError):
                analyses.cortical_rna_profiles(root)

    def test_publication_deduplicates_updates_and_preserves_priorities(self):
        with tempfile.TemporaryDirectory() as directory:
            dr = Path(directory)
            files = {
                "continuous_compounds/README.md": (
                    "| 1 | Lead, circuit biology | What changes the decision? |\n"
                    "## Current checkpoint\n"
                    "**Active compound: New.** An independent Codex Strategy review. [Read](new/README.md)\n"
                    "**Older parked.** Reopen when functional evidence arrives. [Read](older/README.md)\n"
                    "**Older parked.** [Second analysis](older/followup.md)\n"
                    "**Comparator parked for a trial.** Retained as a mechanistic probe. [Read](comparator/README.md)\n"
                    "**Counterexample parked.** [Outside](../../private/README.md)\n"
                    "\n## Research priorities by question\n"
                    "| comparator | Which cell type responds? | A response could change the next comparison. |\n"
                    "| lead | Which mechanism explains recurrence? | Compare matched conditions. |\n"
                    "| new | An unsupported question | Check the target. |\n"
                    "| comparator | A duplicate question | Ignore the repeated row. |\n"
                    "\n## Comparisons by research question\n"
                    "| lead | Lead | Circuit | INV-05 | A functional probe | Source observation. | Unknown transfer. | Compare matched conditions. | [Read](../lead_20261123/README.md) |\n"
                    "| comparator | Comparator | Glia | INV-06 | Mechanistic probe | Cell-specific response. | Unknown model transfer. | Check cell-specific engagement. | [Read](comparator/README.md) |\n"
                ),
                "cycle_20261123/README.md": (
                    "| Lead | Highest priority for a specific comparison. | [Evidence](../lead_20261123/README.md) |\n"
                    "| Low | Lower priority for timing. | [Evidence](../low_20261123/README.md) |\n"
                ),
                "continuous_compounds/new/README.md": "",
                "continuous_compounds/older/README.md": "",
                "continuous_compounds/older/followup.md": "",
                "continuous_compounds/comparator/README.md": "",
                "continuous_compounds/unreviewed/README.md": "",
                "lead_20261123/README.md": "",
                "low_20261123/README.md": "",
            }
            for name, content in files.items():
                path = dr / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
            public_compounds = [{"names_public": [{"label": "A new public compound"}],
                                 "next_test": "Check target engagement."},
                                {"name_full": "An unpublished compound", "names_public": []}]
            cards = analyses.load_cards(dr, public_compounds)
            html = analyses.render(dr, {"lead", "a-new-public-compound"}, cards)
        self.assertEqual(set(cards), {"lead", "low", "new", "older", "comparator", "unreviewed", "a_new_public_compound"})
        self.assertEqual([cards[k]["group"] for k in ("lead", "low", "new", "older", "unreviewed")],
                         ["priority", "lower", "active", "deferred", "unranked"])
        self.assertEqual(html.count('id="analysis-older"'), 1)
        self.assertEqual(cards["comparator"]["group"], "comparison")
        self.assertIn("older/followup.md", html)
        self.assertIn('href="reports/lead.pdf"', html)
        self.assertIn('href="reports/a-new-public-compound.pdf"', html)
        self.assertIn('href="#INV-05">Related investigation', html)
        priority = html.split('id="ca-priority"', 1)[1].split('id="ca-browse"', 1)[0]
        self.assertIn("Priority follow-up", priority)
        self.assertLess(priority.index('href="#analysis-comparator"'), priority.index('href="#analysis-lead"'))
        self.assertEqual(priority.count('href="#analysis-comparator"'), 1)
        self.assertNotIn("An unsupported question", priority)
        self.assertEqual(html.count('id="analysis-comparator"'), 1)
        self.assertIn("Unknown transfer.", html)
        self.assertIn("Compare matched conditions.", html)
        self.assertIn("Check target engagement.", html)
        self.assertNotIn("An unpublished compound", html)
        self.assertEqual(cards["a_new_public_compound"]["group"], "pending")
        self.assertLess(html.index('id="ca-priority"'), html.index('id="ca-comparison"'))
        self.assertNotIn("Flagged for follow-up in dossiers", html)
        comparison = html.split('id="ca-comparison"', 1)[1].split('id="ca-lower"', 1)[0]
        self.assertIn('id="analysis-lead"', comparison)
        self.assertEqual(html.count('id="analysis-lead"'), 1)
        self.assertNotIn("private/README", html)
        self.assertIn("An independent review.", html)
        self.assertNotIn("Codex", html)


    def test_programme_group_follows_the_standing_the_line_states_not_the_verb_form(self):
        # 2026-11-28 (ADV-324): the checkpoint also writes "Park ..." and "Retain a ... probe"; 40 of 199 cards sat in the wrong display group
        lines = {
            "basepark": "**Base park.** Park for pediatric WWOX trial priority. A result sentence. [Read](basepark/README.md)",
            "keepdefer": "**Keep defer.** Keep as an exposure-conditional comparator and defer pediatric trial priority. [Read](keepdefer/README.md)",
            "retainpark": "**Retain park.** Retain a preclinical COX-2 probe and park pediatric trial priority. [Read](retainpark/README.md)",
            "retainlate": "**Retain late.** The metabolite was weaker. Retain Ih as a mechanistic probe. [Read](retainlate/README.md)",
            "stays": "**Stays.** Completed follow-up: it stays a preclinical comparator. [Read](stays/README.md)",
            "resultword": "**Result word.** Park pediatric trial priority. Here 8/10 slices retained an abnormal response. [Read](resultword/README.md)",
            "none": "**None.** An assessment only. [Read](none/README.md)",
        }
        with tempfile.TemporaryDirectory() as directory:
            dr = Path(directory)
            (dr / "continuous_compounds").mkdir()
            (dr / "continuous_compounds/README.md").write_text("## Current checkpoint\n" + "\n".join(lines.values()) + "\n", encoding="utf-8")
            for slug in lines:
                (dr / "continuous_compounds" / slug).mkdir()
                (dr / "continuous_compounds" / slug / "README.md").write_text("", encoding="utf-8")
            groups = {slug: card["group"] for slug, card in analyses.programme_cards(dr).items()}
        self.assertEqual(groups, {"basepark": "deferred", "keepdefer": "comparison", "retainpark": "comparison", "retainlate": "comparison",
                                  "stays": "comparison", "resultword": "deferred", "none": "unranked"})

    def test_a_register_line_that_opens_with_a_link_never_leaks_the_label_into_the_first_sentence(self):
        # ADV-537: `programme_cards` cut the lead at " [" and could not match a link at the very start of the line, so the link label was glued to the first sentence on 7 live cards.
        lines = {
            "heading": "**Heading parked.** [Paired comparison](heading/flux.md) Gene RNA is lower in all three datasets. A second sentence. [More](heading/more.md)",
            "labels": "**Labels parked.** [Exposure and formulation](labels/a.md) · [Human stage comparison](labels/b.md).",
            "and": "**And parked.** [Pediatric data](and/a.md) and [central exposure](and/b.md).",
            "tight": "**Tight parked.** A result sentence.[Read](tight/README.md)",
            "plain": "**Plain parked.** A result sentence. [Read](plain/README.md)",
        }
        with tempfile.TemporaryDirectory() as directory:
            dr = Path(directory)
            (dr / "continuous_compounds").mkdir()
            (dr / "continuous_compounds/README.md").write_text("## Current checkpoint\n" + "\n".join(lines.values()) + "\n", encoding="utf-8")
            for path in ("heading/flux.md", "heading/more.md", "labels/a.md", "labels/b.md", "and/a.md", "and/b.md", "tight/README.md", "plain/README.md"):
                (dr / "continuous_compounds" / path).parent.mkdir(parents=True, exist_ok=True)
                (dr / "continuous_compounds" / path).write_text("", encoding="utf-8")
            cards = analyses.programme_cards(dr)
            html = analyses.render(dr, set(), cards)
        self.assertEqual(cards["heading"]["result"], "Gene RNA is lower in all three datasets. A second sentence.")
        self.assertEqual(cards["labels"]["result"], "")
        self.assertEqual(cards["and"]["result"], "")
        self.assertEqual(cards["tight"]["result"], "A result sentence.")
        self.assertEqual(cards["plain"]["result"], "A result sentence.")
        # The labels stay reachable as the dossier links.
        self.assertIn("Exposure and formulation", html)
        self.assertNotIn("<dd>Exposure and formulation", html)
        self.assertNotIn("<dd>Paired comparison", html)

    def test_an_internal_remark_in_parentheses_never_reaches_the_card_text(self):
        # ADV-546: `programme_cards` kept the register lead through `text()` only, so "(ADV-322; ...)" and "(internal decision note ADV-322)" printed on two live cards,
        # and a rule that dropped every parenthesis holding an identifier would also drop the search scope of a negative that sits in the same parenthesis.
        lines = {
            "leading": "**Leading parked.** A first sentence. A result on 2026-11-28 (ADV-322; the clinical position above is unchanged): the measurement found a difference. [Read](leading/README.md)",
            "whole": "**Whole parked.** Recorded on 2026-11-28 (internal decision note ADV-322) as one comparison. [Read](whole/README.md)",
            "scope": "**Scope parked.** No table carries it (search of 2026-11-24: 121 files across 37 studies; the string list is in the internal ADV-214 record; figures were not searched). [Read](scope/README.md)",
            "plain": "**Plain parked.** A result in mice (three per group; PMID 30237424). [Read](plain/README.md)",
        }
        with tempfile.TemporaryDirectory() as directory:
            dr = Path(directory)
            (dr / "continuous_compounds").mkdir()
            (dr / "continuous_compounds/README.md").write_text("## Current checkpoint\n" + "\n".join(lines.values()) + "\n", encoding="utf-8")
            for slug in lines:
                (dr / "continuous_compounds" / slug).mkdir()
                (dr / "continuous_compounds" / slug / "README.md").write_text("", encoding="utf-8")
            cards = analyses.programme_cards(dr)
        self.assertEqual(cards["leading"]["result"], "A first sentence. A result on 2026-11-28: the measurement found a difference.")
        self.assertEqual(cards["whole"]["result"], "Recorded on 2026-11-28 as one comparison.")
        self.assertEqual(cards["scope"]["result"], "No table carries it (search of 2026-11-24: 121 files across 37 studies; figures were not searched).")
        self.assertEqual(cards["plain"]["result"], "A result in mice (three per group; PMID 30237424).")
        for internal in ("ADV-", "SCI_CODEX", "research slot", "mandate"):
            self.assertNotIn(internal, " ".join(card["result"] for card in cards.values()))

    def test_a_deferred_card_shows_the_decision_its_register_lead_states(self):
        # ADV-539: the bold lead ("X parked for pediatric WWOX trial priority") fed the group and the title only; the card showed the tag "Follow-up deferred" and lost
        # what was decided and why, on about 70 live cards.
        lines = {
            "reasoned": "**Racemic baclofen parked for pediatric WWOX trial priority.** A result sentence. [Read](reasoned/README.md)",
            "bare": "**Bare compound parked.** A result sentence. [Read](bare/README.md)",
            "tagged": "**Tagged compound deferred for an unselected trial [IT45].** A result sentence. [Read](tagged/README.md)",
            "kept": "**Kept compound parked for trial prioritization, retained as a mechanistic probe.** A result sentence. [Read](kept/README.md)",
            "named": "**Deferiprone.** A result sentence. [Read](named/README.md)",
        }
        with tempfile.TemporaryDirectory() as directory:
            dr = Path(directory)
            (dr / "continuous_compounds").mkdir()
            (dr / "continuous_compounds/README.md").write_text("## Current checkpoint\n" + "\n".join(lines.values()) + "\n", encoding="utf-8")
            for slug in lines:
                (dr / "continuous_compounds" / slug).mkdir()
                (dr / "continuous_compounds" / slug / "README.md").write_text("", encoding="utf-8")
            cards = analyses.programme_cards(dr)
            html = analyses.render(dr, set(), cards)
        self.assertEqual(cards["reasoned"]["decision"], "Parked for pediatric WWOX trial priority.")
        self.assertEqual(cards["tagged"]["decision"], "Deferred for an unselected trial.")
        self.assertEqual(cards["bare"]["decision"], "")
        self.assertEqual(cards["named"]["decision"], "")
        self.assertEqual(cards["kept"]["group"], "comparison")
        # ADV-554: a parked decision on a card that is also retained as a comparison is shown too (it was printed for "Follow-up deferred" cards only).
        self.assertEqual(cards["kept"]["decision"], "Parked for trial prioritization, retained as a mechanistic probe.")
        self.assertEqual(html.count("<dt>Decision</dt>"), 3)
        self.assertIn("<dt>Decision</dt><dd>Parked for pediatric WWOX trial priority.</dd>", html)
        self.assertNotIn("IT45", html)

    def test_a_targeted_comparison_card_shows_a_parked_decision_and_never_invents_one(self):
        # ADV-554: 0 of 146 Targeted-comparison cards carried a Decision box, so seven cards whose register label parks the compound ("N-acetylcysteine parked for trial
        # prioritization, retained as a mechanistic probe.") did not say so. The box is printed when the label states the decision; a retained card whose label is not
        # parked gets none (no new claim), and the box is still skipped when the first sentence restates it.
        lines = {
            "probe": "**Probe compound parked for pediatric WWOX trial priority, retained as a calcium probe.** A result sentence. [Read](probe/README.md)",
            "kept": "**Kept compound retained as a mechanistic comparator.** A result sentence. [Read](kept/README.md)",
            "again": "**Again compound parked for pediatric WWOX trial priority, retained as a probe.** No pediatric WWOX trial priority is assigned now. [Read](again/README.md)",
        }
        with tempfile.TemporaryDirectory() as directory:
            dr = Path(directory)
            (dr / "continuous_compounds").mkdir()
            (dr / "continuous_compounds/README.md").write_text("## Current checkpoint\n" + "\n".join(lines.values()) + "\n", encoding="utf-8")
            for slug in lines:
                (dr / "continuous_compounds" / slug).mkdir()
                (dr / "continuous_compounds" / slug / "README.md").write_text("", encoding="utf-8")
            cards = analyses.programme_cards(dr)
            html = analyses.render(dr, set(), cards)
        for slug in lines:
            self.assertEqual(cards[slug]["group"], "comparison")
        self.assertEqual(cards["probe"]["decision"], "Parked for pediatric WWOX trial priority, retained as a calcium probe.")
        self.assertEqual(cards["kept"]["decision"], "")
        self.assertEqual(html.count("<dt>Decision</dt>"), 1)
        self.assertIn("<dt>Decision</dt><dd>Parked for pediatric WWOX trial priority, retained as a calcium probe.</dd>", html)

    def _programme(self, lines, extra=None):
        with tempfile.TemporaryDirectory() as directory:
            dr = Path(directory)
            (dr / "continuous_compounds").mkdir()
            (dr / "continuous_compounds/README.md").write_text("## Current checkpoint\n" + "\n".join(lines) + "\n", encoding="utf-8")
            for slug in {line.rsplit("](", 1)[1].split("/")[0] for line in lines}:
                (dr / "continuous_compounds" / slug).mkdir()
                (dr / "continuous_compounds" / slug / "README.md").write_text("", encoding="utf-8")
            cards = analyses.programme_cards(dr)
            return cards, analyses.render(dr, set(), cards)

    def test_a_bare_verb_label_in_the_comparison_group_shows_the_leads_decision_sentence_once(self):
        # ADV-556 rule (a): "Sultiame parked." has no phrase, and the decision is the lead's first sentence. A comparison card whose first sentence states a trial decision
        # shows it as the Decision, moved out of the found box (no copy, no new text). A first sentence that is a finding gets no box, and a deferred card (its tag already
        # says "Follow-up deferred") keeps none: five deferred cards have a bare verb and a finding as first sentence.
        decision = "No unselected pediatric WWOX trial is proposed now, and it is retained as a mechanistic comparator."
        cards, html = self._programme([
            f"**Bare compound parked.** {decision} A second sentence. A third sentence. [Read](bare/README.md)",
            "**Finding compound parked.** The assay passed its checks. Retained as a mechanistic comparator. [Read](finding/README.md)",
            "**Deferred compound parked.** No unselected pediatric WWOX trial is proposed now. A finding sentence. [Read](deferred/README.md)",
        ])
        self.assertEqual((cards["bare"]["group"], cards["finding"]["group"], cards["deferred"]["group"]), ("comparison", "comparison", "deferred"))
        self.assertEqual(cards["bare"]["decision"], decision)
        self.assertEqual(cards["finding"]["decision"], "")
        self.assertEqual(cards["deferred"]["decision"], "")
        self.assertEqual(html.count("<dt>Decision</dt>"), 1)
        self.assertIn(f"<dt>Decision</dt><dd>{decision}</dd>", html)
        self.assertIn("<dt>What the analysis found</dt><dd>A second sentence. A third sentence.</dd>", html)
        self.assertEqual(html.count(decision), 1)

    def test_the_first_checkpoint_line_of_a_slug_that_yields_a_decision_gives_the_box(self):
        # ADV-556 rule (b): a slug with several checkpoint lines is built from the first; clemastine's first line states no decision and a later one says "parked for trial
        # prioritization". The box is taken from the first line that has one; the card is not rebuilt from the later line (group, text and links of the first line stay).
        cards, html = self._programme([
            "**Completed targeted follow-up: multi.** A result sentence. Retained as a mechanistic comparator. [Read](multi/README.md)",
            "**Multi parked for trial prioritization.** Another sentence. [Again](multi/README.md)",
            "**Multi parked for another reason.** A third sentence. [Third](multi/README.md)",
        ])
        self.assertEqual(cards["multi"]["decision"], "Parked for trial prioritization.")
        self.assertEqual(cards["multi"]["group"], "comparison")
        self.assertEqual(cards["multi"]["result"], "A result sentence. Retained as a mechanistic comparator.")
        self.assertEqual(html.count("<dt>Decision</dt>"), 1)
        # the first line that states a decision still wins over a later one
        cards, _ = self._programme([
            "**First compound parked for pediatric WWOX trial priority, retained as a probe.** A result sentence. [Read](first/README.md)",
            "**First compound parked for trial prioritization.** Another sentence. [Again](first/README.md)",
        ])
        self.assertEqual(cards["first"]["decision"], "Parked for pediatric WWOX trial priority, retained as a probe.")

    def test_the_decision_box_is_not_printed_when_the_first_sentence_under_it_already_says_it(self):
        # ADV-540: ambroxol, caffeine citrate and stiripentol opened with "No pediatric WWOX trial priority is assigned now." right under a box that said "Parked for
        # pediatric WWOX trial priority."; no card repeated the box word for word. A longer first sentence with words of its own (fenfluramine) keeps the box.
        self.assertTrue(analyses.decision_is_repeated("Parked for pediatric WWOX trial priority.", "No pediatric WWOX trial priority is assigned now. Cells separate three readouts."))
        self.assertTrue(analyses.decision_is_repeated("Parked for trial prioritization.", "No pediatric WWOX trial priority is assigned now."))
        self.assertTrue(analyses.decision_is_repeated("Parked for an unselected trial.", "Parked for an unselected trial. A second sentence."))
        self.assertFalse(analyses.decision_is_repeated(
            "Parked for WWOX disease-modification trial priority.",
            "Parked: not advanced as a priority for a WWOX disease-modification pediatric trial (this concerns disease modification, not seizure control); follow-up is not scheduled."))
        self.assertFalse(analyses.decision_is_repeated("Parked for trial prioritization.", "No pediatric WWOX trial priority is assigned until a free exposure is measured."))
        self.assertFalse(analyses.decision_is_repeated("Parked for trial prioritization.", "A result sentence."))
        self.assertFalse(analyses.decision_is_repeated("Parked for trial prioritization.", ""))
        lines = {
            "restated": "**Restated compound parked for pediatric WWOX trial priority.** No pediatric WWOX trial priority is assigned now. A result sentence. [Read](restated/README.md)",
            "plain": "**Plain compound parked for pediatric WWOX trial priority.** A result sentence. [Read](plain/README.md)",
        }
        with tempfile.TemporaryDirectory() as directory:
            dr = Path(directory)
            (dr / "continuous_compounds").mkdir()
            (dr / "continuous_compounds/README.md").write_text("## Current checkpoint\n" + "\n".join(lines.values()) + "\n", encoding="utf-8")
            for slug in lines:
                (dr / "continuous_compounds" / slug).mkdir()
                (dr / "continuous_compounds" / slug / "README.md").write_text("", encoding="utf-8")
            cards = analyses.programme_cards(dr)
            html = analyses.render(dr, set(), cards)
        # The card keeps its decision in its data; only the printed box is skipped, and the sentence stays visible.
        self.assertEqual(cards["restated"]["decision"], "Parked for pediatric WWOX trial priority.")
        self.assertEqual(html.count("<dt>Decision</dt>"), 1)
        self.assertIn("<dt>What the analysis found</dt><dd>No pediatric WWOX trial priority is assigned now.", html)

    def test_the_method_paragraph_says_once_what_parked_means(self):
        # ADV-543: the repository never defined "parked" and the Decision box printed it on 64 cards; ADV decided the wording, and it sits once in the method paragraph.
        sentence = ('In the deferred group, “parked” means the register assigns the compound no pediatric WWOX trial priority now; '
                    'a deferred intervention can still be an informative probe.')
        self.assertEqual(analyses.PARKED_MEANING, sentence)
        lines = {"one": "**One compound parked for pediatric WWOX trial priority.** A result sentence. [Read](one/README.md)"}
        with tempfile.TemporaryDirectory() as directory:
            dr = Path(directory)
            (dr / "continuous_compounds").mkdir()
            (dr / "continuous_compounds/README.md").write_text("## Current checkpoint\n" + "\n".join(lines.values()) + "\n", encoding="utf-8")
            (dr / "continuous_compounds/one").mkdir()
            (dr / "continuous_compounds/one/README.md").write_text("", encoding="utf-8")
            html = analyses.render(dr, set(), analyses.programme_cards(dr))
        self.assertEqual(html.count(sentence), 1)
        method = html[html.index('<p class="ca-method">'):]
        method = method[:method.index("</p>")]
        self.assertIn(sentence, method)
        self.assertTrue(method.endswith("Not medical advice."))

    def test_pending_card_shows_the_rows_own_fields_and_one_sentence_of_the_next_test_without_working_log_tags(self):
        # ADV-537: the pending card printed the whole next_test, including 745 words of working log with [IT45] to [SCI49] tags, and never described its compound.
        item = {"item_id": "V10", "names_public": [{"label": "carbenoxolone"}],
                "label": "Kv7 opening and gap-junction block: abstain",
                "action": "Opening of Kv7 channels, or block of connexin and pannexin channels, proposed in earlier readings.",
                "rationale": "A response would not show a defect of the target in these cells.",
                "open_premise": "NOT SHOWN: an open premise.",
                "counter": "Smaller cells with a seal leak would give the same observations.",
                "moves": "NOT SHOWN: moves.",
                "next_test": "Nominate nothing before a difference current is smaller per pF. [IT45] Joined with RNA by cell class, a second paragraph. "
                             "[IT46 audit] Source: a repository record (not included in this package). [SCI49 update 3] A last paragraph."}
        with tempfile.TemporaryDirectory() as directory:
            dr = Path(directory)
            (dr / "continuous_compounds").mkdir()
            (dr / "continuous_compounds/README.md").write_text("", encoding="utf-8")
            cards = analyses.load_cards(dr, [item])
            html = analyses.render(dr, set(), cards)
        card = html.split('id="analysis-carbenoxolone"', 1)[1].split("</article>", 1)[0]
        self.assertIn("Carbenoxolone is named in the investigation row", card)
        for field in ("Kv7 opening and gap-junction block: abstain", "Opening of Kv7 channels", "A response would not show a defect",
                      "Smaller cells with a seal leak", "Nominate nothing before a difference current is smaller per pF."):
            self.assertIn(field, card)
        for hidden in ("[IT45]", "IT46", "SCI49", "repository record", "not included in this package", "Joined with RNA", "A last paragraph", "NOT SHOWN"):
            self.assertNotIn(hidden, card)
        self.assertIn('href="#cv-V10">Full investigation row', card)
        self.assertEqual(cards["carbenoxolone"]["group"], "pending")
        # A row without the descriptive fields keeps the old behaviour: its next test is the card.
        bare = analyses.load_cards(Path(directory), [{"names_public": [{"label": "A bare compound"}], "next_test": "Check target engagement."}])
        self.assertEqual(bare["a_bare_compound"]["next_step"], "Check target engagement.")
        self.assertEqual(bare["a_bare_compound"]["why"], "")

    def test_collapsed_paragraph_repeats_only_text_the_boxes_do_not_show(self):
        base = dict(name="Probe", strand="Circuit", question="Which readout decides?", group="comparison", links={})
        detail = lambda html: html.partition("<details>")[2]
        # A rationale plus one reopen sentence: both boxes together show the whole paragraph, so nothing is repeated.
        single = analyses.render_card("probe", {**base, "result": "Park pending a test. Reopen for a matched readout."}, "L", set())
        self.assertIn("Reopen for a matched readout.", single)
        self.assertNotIn("Park pending a test. Reopen", detail(single))
        self.assertEqual(single.count("Reopen for a matched readout."), 1)
        # A second reopen sentence is shown nowhere else, so the paragraph stays collapsed and complete.
        longer = analyses.render_card("probe", {**base, "result": "Park pending a test. Reopen for a matched readout. A later addition."}, "L", set())
        self.assertIn("<p>Park pending a test. Reopen for a matched readout. A later addition.</p>", detail(longer))
        # No reopen sentence: the box holds the whole paragraph and none is collapsed (unchanged behaviour).
        plain = analyses.render_card("probe", {**base, "result": "Park pending a test."}, "L", set())
        self.assertNotIn("Park pending a test.", detail(plain))

    def test_a_reopen_sentence_goes_to_the_forward_block_whatever_word_follows_reopen(self):
        """ADV-550: the splitter recognised only "Reopen for|when|if", so a register sentence such as "Reopen with ..." stayed inside the findings box and the
        forward block fell back to the research question (11 live cards)."""
        base = dict(name="Probe", strand="Circuit", question="Which readout decides?", group="comparison", links={})
        box = lambda html, heading: re.search(rf"<dt>{heading}</dt><dd>(.*?)</dd>", html).group(1)
        for word in ("for", "when", "if", "with", "on", "at", "after", "the"):
            sentence = f"Reopen {word} a matched readout."
            card = analyses.render_card("probe", {**base, "result": f"Park pending a test. {sentence}"}, "L", set())
            self.assertEqual(box(card, "What the analysis found"), "Park pending a test.", word)
            self.assertEqual(box(card, "What would move it forward"), sentence, word)
            self.assertEqual(card.count(sentence), 1, word)
        # The sentence is split out only at a sentence start: the word inside a sentence leaves the paragraph whole.
        inside = analyses.render_card("probe", {**base, "result": "Park pending a test, then Reopen with a readout."}, "L", set())
        self.assertEqual(box(inside, "What the analysis found"), "Park pending a test, then Reopen with a readout.")
        self.assertEqual(box(inside, "What would move it forward"), "Which readout decides?")

    def test_dossier_backlink_exception_is_limited_to_authored_navigation(self):
        normal = '<a href="#analysis-example">Example</a>'
        new_label = '<a href="#analysis-example">Example with extra text</a>'
        unlisted = '<a href="#analysis-other">Other</a>'
        unsupported = '<a href="#analysis-undocumented">Undocumented</a>'
        paragraph = f'<p class="ca-investigation-links">{normal}{new_label}{unlisted}{unsupported}</p>'
        with tempfile.TemporaryDirectory() as directory:
            dr = Path(directory)
            register = dr / "continuous_compounds/README.md"
            register.parent.mkdir()
            dossier = dr / "example/README.md"
            dossier.parent.mkdir()
            dossier.write_text("# Example\n", encoding="utf-8")
            register.write_text(
                "## Current checkpoint\n\n## Comparisons by research question\n"
                "| example | Example | Circuit | INV-05 | Probe | Observation | Limit | Test | [Dossier](../example/README.md) |\n"
                "| undocumented | Undocumented | Circuit | INV-05 | Probe | Observation | Limit | Test | |\n",
                encoding="utf-8",
            )
            remaining, links = split_dossier_backlinks(f"<div>{normal}</div>{paragraph}", dr)
        self.assertEqual(links, [normal])
        self.assertIn(f"<div>{normal}</div>", remaining)
        self.assertIn(new_label, remaining)
        self.assertIn(unlisted, remaining)
        self.assertIn(unsupported, remaining)


if __name__ == "__main__":
    unittest.main(verbosity=2)
