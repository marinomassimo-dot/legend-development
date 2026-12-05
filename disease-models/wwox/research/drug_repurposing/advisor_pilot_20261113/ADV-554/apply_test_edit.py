"""ADV-554: edit framework/scripts/test_repurposing_compound_analyses.py (one assertion that encoded the old behaviour, plus one new regression test)."""
p = "framework/scripts/test_repurposing_compound_analyses.py"
s = open(p, encoding="utf-8").read()
old = '''        self.assertEqual(cards["kept"]["group"], "comparison")
        self.assertEqual(cards["kept"]["decision"], "")
        self.assertEqual(html.count("<dt>Decision</dt>"), 2)
'''
new = '''        self.assertEqual(cards["kept"]["group"], "comparison")
        # ADV-554: a parked decision on a card that is also retained as a comparison is shown too (it was printed for "Follow-up deferred" cards only).
        self.assertEqual(cards["kept"]["decision"], "Parked for trial prioritization, retained as a mechanistic probe.")
        self.assertEqual(html.count("<dt>Decision</dt>"), 3)
'''
assert s.count(old) == 1
s = s.replace(old, new)
anchor = '''    def test_the_decision_box_is_not_printed_when_the_first_sentence_under_it_already_says_it(self):'''
test = '''    def test_a_targeted_comparison_card_shows_a_parked_decision_and_never_invents_one(self):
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
            (dr / "continuous_compounds/README.md").write_text("## Current checkpoint\\n" + "\\n".join(lines.values()) + "\\n", encoding="utf-8")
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

'''
assert s.count(anchor) == 1
s = s.replace(anchor, test + anchor)
open(p, "w", encoding="utf-8").write(s)
