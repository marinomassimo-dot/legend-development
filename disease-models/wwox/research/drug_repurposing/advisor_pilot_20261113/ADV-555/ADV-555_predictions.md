# ADV-555 predictions (written 2026-12-05 before any edit, build or external lookup)

Window: SCI (orchestrator by stated assumption), no mandate, no delegate, own worktree `sci-adv555`.
Read before writing this file: the assignment, ADV-553_result.md sections 4 and 6, the three card sentences in
continuous_compounds/README.md (lines 480, 530, 668), the felbamate and fenfluramine dated notes (by grep), the
carisbamate disposition note line 32, and the ADV-499 result line naming the workbook. Nothing else.

## Two explanations for why the three phrases exist
- E1 (leftover referent): the phrases were written inside the 2026-12-05 review pass and name that pass ("this round",
  "this review", "initial recruitment" shortened from the note). A page reader has no pass to resolve. Predicted
  observable: each fix is a one-string KIND A edit, the card keeps its links, section differs on 3 cards only.
- E2 (hidden content): the phrase carries information that exists nowhere else on the card (the origin of the curve, the
  identity of the dataset). Predicted observable: the origin of the -55 mV / 7 mV curve is NOT traceable to a held source
  (so the card must say "assumed"), and the workbook identifier is found in a held result but not in the card.

## Predictions (probability that it holds)
1. Item 1 applied exactly as ADV states, +26 characters on the rendered carisbamate card, row 116 unchanged (0.9).
2. Item 2: the curve cannot be tied to an identifier (its source Pisani figure was unreachable); KIND A with "an assumed
   availability curve (...; not measured)" and PMID 34634460 kept; the 93% / 97% figures reproduce from a Boltzmann curve
   with the stated midpoint and slope at the printed resting potentials (0.75).
3. Item 3: the workbook identifier is a figshare DOI recorded only in ADV-499_result.md, not in any card source; KIND A is
   possible if that DOI resolves to the paper's own workbook (0.65); otherwise KIND B (0.3).
4. Rebuilt section differs on exactly 3 cards, 0 unreviewed dosing hits, links per card unchanged (0.8). A merge conflict
   with ADV-554 on the generator or the lamotrigine card (0.3); if so ADV-554's side wins.

## Counterexamples that would change the plan
- Item 2: a held source states the curve parameters -> cite it instead of "assumed".
- Item 3: the DOI does not resolve, or points to a different paper's data -> KIND B (delete the clause, keep the p value
  stated as an own recompute of the 8 v 8 means in the dated note).
- Any edit that adds a number of a drug (dose, concentration, exposure) -> stop and revert.
