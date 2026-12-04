# ADV-468 · predictions fixed before any card text was edited

Written 2026-12-04 after the by-content check and before the first edit and before any build. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written in this folder.

## Two explanations for "the verified MDT_26 kainate facts are not on the perampanel card"

- **A. Integration gap.** ADV-467's verified items live only in its result folder; no card-feeding file (the perampanel row of `continuous_compounds/README.md`, the perampanel dossiers it links, `continuous_compounds/perampanel/reviewed_delta_20261204.md`) carries them.
  - A1: a grep of those files for the item markers (records 26448475, 22509486, 1373632, 28235805; "PPHY"/"PPxY"; "obligate"; "GluK4"; the P47T animal-sharing limit; the ratio bands 13.8 to 40.6 and 20.4 to 32.6; 143; 3.6) finds nothing except the one existing sentence "relative transcript levels do not establish ..." and a "GluK4" mention in the delta's closing "not integrated" paragraph.
  - A2: a build of the tree as merged gives 241 cards and the ADV-466 hash `d4b2144444aa...5bee`; after the edit 241 cards, added none, removed none, changed exactly `perampanel` (the card whose register row I edit). Radiprodil shares the delta link but not the row text, so I predict it does not change.
- **B. Already present by another route.** At least one allowed item is in a card-feeding file in substance (then that item is stopped and listed).
  - B1: marker present in the wording of ADV-467. B2: base hash differs from ADV-466's (another window changed cards since).

## Counterexamples named in advance

- A marker found inside the row, dossier or delta: that item is not re-written (listed as already present).
- Base hash differs from `d4b21444...`: "changed cards" is stated against the new base.
- Changed ids other than `perampanel` (for example `radiprodil`): I report it and explain which text caused it before landing.
- The publication gate refuses a sentence: recorded, the rest lands, the sentence is not reworded to pass.
- A figure in an item that ADV-467 does not support when re-read (a ratio band, an n, a record number): corrected from `out/` and the ADV-467 result, and the discrepancy reported.

## Per-item predictions (allowed items; "absent" = not yet in the perampanel dossier, card or delta)

| Item (source: ADV-467 result section) | Predicted state |
|---|---|
| Abundance table, KO or mutant arm, five subunits in eight models, with age, unit, replicate unit (3, 4) | absent |
| Contrast signs as limited mRNA facts (4) | absent |
| The three limits (mRNA only; age and unit differ; replicate units) (4, 7) | absent except the generic "transcript levels do not establish" sentence |
| GluK5-dominance band, mouse P17 rows and three P47T forebrain regions only; organoid and cerebellum outside (3) | absent |
| Neto as hypothesis: no PPxY in GRIK1-5, PPHY at NETO1 390 and NETO2 395, no WWOX-NETO record, Neto2 q = 0.074, canonical motif only, only GluK2 raises surface KCC2 (5) | absent in the delta and card; Neto1 pharmacology is present in the circuit analysis (a different point) |
| Obligate-partner rule (1373632, 22509486, 26448475) and the protein hierarchy of 26448475 beside the mRNA hierarchy (5) | absent |

## Not to be entered (ADV-468 assignment)

"GluK5 with GluK4" assembly wording; the therapeutic-availability sentence; the report's composition explanation of the Grik4 discrepancy; nucleus-level q-values; anything the report states about perampanel efficacy. The report is not cited: primary records and ADV-467's own recompute are.
