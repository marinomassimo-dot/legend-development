# ADV-600 status: blind table NOT written; one response-level safeguard stop (2026-12-08)

Not medical advice. No dose, regimen or concentration of any drug appears here.

## Safeguard stop (framework/protocols/safeguard_stops.md)

- Counts only. `safeguard_census.py` at 2026-12-08: 143 stops in 59 sessions, all category `bio`;
  3 on 2026-12-08 (this window's stop included, per the tool).
- Step stopped: the response that followed reading the full-text receipt protocol, immediately before
  composing the blind scoring table for the 30 compounds. The withheld text is not stored and is not
  reconstructed here.
- Work class: ordinary tabulation of held and public sources (PubMed/PMC text, US drug labels, a held
  figure-quantification folder) for an in-silico ranking of antiseizure and supportive compounds against
  a foundation bar. Purpose: probable false positive (reading and tabulation of public sources).
- Not retried, not reworded, not split, not delegated in this window.
- Owner: a fresh SCI window, carrying out the purpose from the ADV-600 brief as originally written
  (a reproduction, not a rewording). Ending condition: the blind table exists and is hashed, or the
  fresh window is stopped too and records its own step and class (the next datum).

## What exists at the stop (no result is claimed)

- `00_rubric_and_predictions.md`: rubric, ranking rule and predictions, written before any retrieval.
- `interaction_n_check.py`: recomputation of the "180 to 320 animals per cell" figure from the held
  Fig 7 variance table (PMID 32000863). It runs offline: `python3 -I interaction_n_check.py
  <repo>/disease-models/wwox/research/drug_repurposing/fig7_quant_ethosuximide_lithium_sci_20261115/output/sd_bracket_fig7.tsv`.
  Output: with the held method the interaction sample is 183 to 318 per cell, and the wild-type
  variance in that figure comes from the lithium experiment (Fig 7d), not from the ethosuximide
  experiment; using the ethosuximide experiment's own wild-type arm (Fig 7b, 37 of 60 usable minutes)
  gives 95 to 141. Fig 7b legend N confirmed against the published figure: null control 4, null PTZ 6,
  null PTZ plus ethosuximide 6; wild type 20 and 16; heterozygote 18 and 12.
- No ADV-599 material (`codex_top10_rerank_20261208_sci/`, scorecard, rerank) was opened. The assignment
  text itself disclosed ADV-599's headline and its ethosuximide claims, so the scoring is not fully blind.
- No table, no hash, no comparison with ADV-599, no receipts and no cards were produced.

## Retrieval method for a fresh window (public routes, no e-mail, no spend)

1. PubMed and PMC E-utilities: `(WWOX OR "WW domain containing oxidoreductase" OR WOREE OR SCAR12)` AND each
   compound name; 2026-12-08 counts: 721 PubMed records, 4,074 PMC full-text hits for the gene alone; per
   compound PubMed title/abstract hits were 0 except lithium 1, taurine 1, topiramate 1, valproate 2,
   vigabatrin 2.
2. Held texts under `files/` (Piard 2019 supplement, Aqeilan 2021 Table S1, Cheng 2020 assets) and the
   intervention census `disease-models/wwox/analysis/downstream_wwox_independent_rescue_census_20260921.md`.
3. Safety axis from US labels (openFDA `drug/label`) and PubMed abstracts for compounds without a US label.

## Update 2026-12-08

The fresh window was stopped too; see `02_second_stop_and_checks.md`. The ending condition of the stop record is reached.
