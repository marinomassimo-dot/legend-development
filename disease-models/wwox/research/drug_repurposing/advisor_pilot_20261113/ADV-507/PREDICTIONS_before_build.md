# ADV-507 predictions, fixed before the builds

Written 2026-12-05, before the base build and before either edit.

Question: do the two leftovers of ADV-502 (stale baricitinib PDF label; ov329 title word "persistent") change only their own two cards when fixed at the source?

- Explanation A (source-local): the PDF link label is generated only from `PDF_LABEL_NOTES[slug]` and the ov329 title only from the question text of register row 118. Predicted observable: against a build of the landed main (development/main ac75026e7), the new build has the same card count, differs in exactly two card ids (`baricitinib`, `ov329`), and the changed fragments are exactly (i) the parenthesis text of the baricitinib PDF anchor and (ii) the ov329 `<h4>` title (and any other place that prints the question text of row 118, for example the "Research question" paragraph if the card shows it). The section hash changes.
- Explanation B (title reaches further): the register question text also feeds other views (ranking, investigations, i18n pages), so the title edit shows outside the two cards. Predicted observable: `repurposing_view.py check` reports stale derived views after the edit, or the build section differs in a third card.
- Counterexamples. Rejects A: any third card id changed, or the baricitinib change appearing in a fragment other than the PDF anchor. Rejects B: view check exit 0 and exactly two card ids changed.
- Expected card count: 242 on development/main ac75026e7 if cards were added after ADV-464 (241); otherwise 241. The count is measured, not assumed; a different count is named by commit.
- No-dosing prediction: `dose_scan.py` on the new build gives 0 unreviewed hits, same as the base.
- Test prediction: `test_repurposing_compound_analyses.py` passes; a test that pins the old label text or the old title, if any, fails and is a finding, not a reason to widen the edit.
