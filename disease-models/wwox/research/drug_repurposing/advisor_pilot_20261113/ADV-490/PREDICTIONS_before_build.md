# ADV-490 predictions, fixed before the dossier, the register row or any build

Written 2026-12-05. At this point nothing is created: no `continuous_compounds/diranersen/` folder, no row. Duplicate check by content is done (below). The generator source `framework/scripts/repurposing_compound_analyses.py` has been read, so the group prediction is a reading of code, not a guess.

## Duplicate check by content (clause 1 of "Three checks")

- Strings searched: `diranersen`, `BIIB080`, `IONIS-MAPTRx`, `MAPTRx`; corpus: the whole tracked tree of this worktree at 7db1c9466 (`grep -rli`, 2026-12-05), plus the card-id list of the built section (241 cards at the landed main).
- Result: files naming diranersen are the research portfolio (one row), ADV-464 coverage table and result, ADV-485 result, ADV-486 and ADV-490 assignments and `assignments.jsonl`. No `continuous_compounds/diranersen/` folder, no register row, no card. The ADV host's duplicate check is reproduced; no reason to stop.
- Paper identifiers resolved before any "not held" statement: Chang PMID 25650666 / PMC4414138 / DOI 10.18632/oncotarget.2876; Wang 22193544 / PMC3354054 / 10.1038/cdd.2011.188; Shao 35476595 / PMC9102397 / 10.1126/scitranslmed.abm5527; Moseley 41487117 / PMC12756393 / 10.3389/fnsys.2025.1693339; DeVos 23904623 / PMC3728694 / 10.1523/JNEUROSCI.2107-13.2013; Ng 38361127 / PMC11408257 / 10.1038/s41380-024-02463-2; Mummery 37095250 / PMC10287562 / 10.1038/s41591-023-02326-3.

## Two explanations for how the card will render, and what each predicts

- **E1 (the row carries everything).** The generator builds the visible card from ONE nine-column row of the "Comparisons by research question" table (role, why, limit, next step) and from the dossier links. A folder README with no checkpoint line enters `programme_cards` only through the "newly published README" fallback, which assigns group `unranked`. Predicted: **group "Assessment available"** (not "Targeted comparison"), no summary paragraph under "Evidence and scientific detail" (empty `result`), no "Research question" line (the programme table has no diranersen row), **242 cards**, exactly +1, no other card's article changed.
- **E2 (wording selects the group).** A checkpoint line that matches `RETAINED_COMPARISON` ("Retain as a ... comparator", "Stays a ... comparator") would put the card in "Targeted comparison". Predicted only if a checkpoint line is added; this assignment authorises one register row, so E2 is not tested by the deliverable. It is checked only with the regex on the candidate sentence, no edit.
- Counterexample that rejects E1: the built card appears under any group other than "Assessment available", or it shows text that is not in the row or the link labels.

## Which of the four narrowings the generator will force

Prediction: **none**. The generator copies the row's cells verbatim and applies no wording rule to them (only `text()` strips links, bold and runtime labels). So every narrowing must be carried by my own cell wording: (1) iPSC depletion "marked, dose-dependent, not complete" (row cell "why" or dossier); (2) Dravet comparator named as a non-targeting ASO; (3) CSF figures as change from baseline in open-label extension subgroups, not placebo-adjusted, CSF not tissue; (4) clinical-programme sentence absent from the row, in the dossier only as "not read at a primary page". Check: grep the rendered card text for each.

## Neighbour rows (Tau/GSK-3 strand)

Prediction: **no contradiction**, with one near-conflict to word around. The lithium row says a signal in WWOX-null cortical neurons is not shown; Chang's pT181 result is a hemisphere-section immunostain in the whole-body knockout (unit of n not stated), so the card must not say "neurons". The lithium row cites Wang Fig. 1d and Fig. 4b for pSer396/pSer404; the card must quote the same panels. Felodipine ("native Tau turnover unresolved") and tideglusib ("direction of basal GSK3 activity unresolved") are consistent with a Tau-reduction control that does not assume a direction. Counterexample: any neighbour row that states Tau reduction was tested in a WWOX model, or states a different panel for the same Wang claim.

## Other predictions

- Dose scan (`ADV-476/dose_scan.py`) on the rebuilt package: 0 unreviewed dosing hits. Risk: the Mummery CSF percentages are not dosing patterns; the trial's own dose figures stay out of every file. The source states the cumulative treatment amounts in the trial text; they are never carried.
- Section hash changes (one card added); 241 base cards unchanged.
- `repurposing_view.py check` passes without regeneration (no receipts or cards of the derived views are added by this change); if it fails, the view trio is regenerated (memory: card/map PMID edit owes the view trio).
