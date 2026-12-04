# CHECKPOINT ADV-458 (SCI window, 2026-12-04; usage limit reached; INCOMPLETE, not landed on main)

Hypothesis level; no treatment guidance; no amount of anything; no individual detail.

## Done
- Duplicate check by content: no A1 v1.1 exists (see the predictions file).
- `PREDICTIONS_ADV458_FIXED_BEFORE_THE_BUILD.md` (written before any replacement).
- `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv458_addendum_a1_v1_1_sci_20261204/scripts/build_a1_v1_1.py`: 37 asserted replacements, every one applied at its expected count on the first run (prediction P1 was 50 percent).
  Outputs: `ADDENDUM_A1_V1_1_...md` (sha256 a393c389bc3167042847a1357eedcefa6104f7b6ba80c76aac021de59c640a53),
  `BUILD_RECEIPT_A1_V1_1.json`, `CHANGED_LINES_A1_V1_1.md`, `DIFF_A1_DRAFT1_VS_V1_1.txt`. A1 draft 1 and the ADV-455 files are unedited.
- PubMed metadata resolved for PMID 37974179 (PMC10652538, doi 10.1186/s12920-023-01731-4) and read for 16288044 (Tyr287 named in the abstract).

## Not done (next window)
1. Re-enumeration of X0 to X9 by an own script: reimplement draft 1 (must give 1 920 combinations, 108 no branch, X2 6, X3 1, X4 72, X5 36, X6 36, X7 108, X8 216, X9 137),
   then the new procedure with V3b as three values (per-molecule / Tier 1 only / not passed) and a Tier-1-only configuration; show one outcome per combination,
   old-to-new changes only in the classes R1, R2, V3b clause and E1, and X2, X3, X6 only with V3a, V3b per-molecule and Q4 EQUIVALENT.
2. R3 recomputation with exact t values (28 and 20 rows both 7 at spread 0.12; the 16-row cell at 0.12, k = 6, is about 0.80).
3. R10 check of the junction codon GTA and of c.859-861 in exon 8 from `ptc_readthrough_it4_e1a_20261028/input_NM_016373.4.gb`; the v1.1 text states both and is not yet verified.
4. One diff-only delegate read (sonnet, medium) of the changed lines and the enumeration.
5. Result file with predictions scored and the validation rule; `repurposing_view.py check` only if receipts or cards were added (none so far); safe_push; message to ADV with cost (`session_model_census.py --json`).

## Decisions to flag to ADV
- E1: X6 now needs Q4 EQUIVALENT (the no-effect reading acceptance test); not in R1 to R10 or the clause; strike if unwanted.
- The clause is applied to all no-effect lines (X2, X3, X6), not per row group as ADV-455 item 3 suggested; X7 therefore also covers V3b shown on Tier 1 only.
- Also changed beyond the named places: the A3 reading I counterexample, a pointer sentence to brief versions 1.2 and 1.3 (H2), and the A5 V4 sentence (R6).
- Not applied: W1 to W11 of the second read.
