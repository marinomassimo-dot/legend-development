# ADV-431 — collaborator-ready brief for the variant-interference test (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, concentration or amount of any drug, vector or plasmid anywhere. GO and NO-GO refer only to the programme's own claims.

**Header.** Order `assignments/ADV-431.md` (main aa7edfcf3). Predictions: `PREDICTIONS_ADV431_FIXED_BEFORE_THE_BRIEF.md`. No mandate bound; no outside contact; no spend; no Codex dossier opened; the held ADV-407 worktree not read. Measured cost (`session_model_census.py --json --dir` on this window's project folder, before the last edits): 52 turns, claude-sonnet-5-5, effort read back high, peak context about 237k, output about 104k tokens, cache read about 5.79M tokens; plus one delegate (legend-delegate, sonnet, effort asked medium; harness-reported 74.0k tokens, 3 tool uses, 260 s). Depth: ADV-428, the ledger entries, the briefs and the plan files read by named line; six PubMed records (PMIDs 12514174, 16219768, 19484134, 18371080, 24008736, 42397075) re-read **at abstract level via metadata**; no full text opened.

## Deliverables

| File | What |
|---|---|
| `COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md` | the brief, version 1.1 (about 9,400 words), validation rule in its Section 16 |
| `design_table_adv431_standalone.py`, `design_table_adv431.txt` | replicate logic from stated inputs only (no variance of this assay is held) |
| `JOINT_PLAN_PLACEMENT_ADV431.md` | sixth-brief answer, four sharing candidates from sources, proposed index row and decision rows; v1.2 not edited |
| `delegate_input/`, `delegate_output/COLD_READ_REPORT.md` | the receiver pass on version 1, verbatim |
| `PREDICTIONS_ADV431_FIXED_BEFORE_THE_BRIEF.md` | predictions |

## 0. Duplicate check by content (query, corpus, date)

2026-12-04, strings "dominant negative", "dominant-negative", "interfer", "co-express", "sequester", "ratio titration", "mutant-to-wild", "mutant protein background", "P47T", "G372R" over the five briefs, joint plan v1.2 (plan, partner index v3, Tables A to C), ADV-412 and ADV-428, plus a file-name sweep for `*BRIEF*` across the repository. **No collaborator brief for this experiment exists**; only `EXP-20260927-DOMINANT-NEGATIVE-07` and ADV-428 section 5 hold the question (older `BRIEF_P` files of other topics match "dominant negative" for unrelated targets). The host's finding is confirmed. Own PubMed queries (every-term-must-match tool, weak negatives): "WWOX missense co-expression wild-type" 0 records; "WWOX variant sequester wild-type" 0 records.

## 1. Answer first

1. **The brief is written and fit for a partner after one repair round.** Design: WWOX-null human line; added wild-type species (tag A) beside a variant species (tag B) at four measured ratios (1:8, 1:2, 1:1, 3:1) for P47T (abundant), G372R (scarce or masked) and Q230P (not detected); the wild-type species read for amount, solubility, per-molecule function and (discovery only) association; controls D (catalytic-dead, full length), U (unrelated load), a reduction control that shows a loss of margin size can be seen, a pellet-share control, tag controls with a variant tag swap, a mixed-lysate control and a second harvest; the margin M = 0.80 and k fixed before the first variant well; 0 animals.
2. **The weak point is not the cell biology but the function readout**: ledger `-07` reads function on the unbuilt `-05` readout. The brief makes this explicit: Tier 1 (amount, solubility) needs no function assay and can find ADVERSE results, but **no GO exists without a per-molecule function readout and a positive control that depresses it**; if none exists the first deliverable is the list of constructs that failed (O7). The engineered Y33R "dominant-negative" construct acts by an upstream block (abstracts of PMIDs 12514174 and 18371080) and is a candidate only for a readout that depends on that tyrosine.
3. **Replicates: a whole-allele GO needs more than the floor of three runs.** From stated inputs only: the largest run-to-run SD at which one row can show equivalence at M = 0.80 is 0.132 at k = 3; for a whole allele (20 rows) the smallest k with a product of at least 0.80 is 4 at SD 0.08, 5 at 0.10, 8 at 0.12, above 8 at 0.15 (independence assumed, so a lower bound on reach). No variance of any WWOX cell-line readout of this design is held; the SD is measured in qualification (k_q = 4, 12 conditions per run) and inflated by its upper 80 percent limit (factor 1.73 at 3 degrees of freedom).
4. **Sixth brief: yes, as a zero-animal row** (placement note). Sharing from sources: 4 candidates, 2 KEEP (one conditional on a null-host answer), 1 KEEP conditional on an unrequested neural stage, 1 REJECT; none saves an animal.
5. **A held label corrected inside the brief**: ADV-423 and ADV-428 call the Q230P datum "one soluble-lysate endpoint"; the held census row says lysis buffer, fraction and antibody are unstated. The brief uses "absence of WWOX protein, fraction unstated" and flags Q230P's product state as unknown.
6. **Decision named in the validation rule:** whether the replacement line's reach is claimed for protein-making classes (per allele and domain) or narrowed; and whether the replacement brief set keeps a mutant-background arm at its priority. Minimum useful result, GO, NO-GO, inconclusive use: Section 16 of the brief.

## 2. Predictions scored

| # | Prediction | Outcome |
|---|---|---|
| 1 | no existing brief | held |
| 2 | Tier 1 can NO-GO alone, cannot GO alone | held (V3, O1 needs Q3) |
| 3 | Y33R a poor control for co-assembly | held (mechanism is upstream) |
| 4 | k = 3 SD limit between 0.10 and 0.15 | held (0.132); **not predicted**: whole-allele reach needs k = 5 at SD 0.10 |
| 5 | Q230P label differs from the census | held |
| 6 | sixth brief, at most 2 KEEP and 1 CONDITIONAL | held in kind (2 KEEP incl. one conditional, 1 conditional on a stage not requested, 1 REJECT) |
| 7 | reader finds at least 3 gaps, likeliest: function readout, "physiological range", margin source | held; it found far more (below) |
| 8 | 5,000 to 7,000 words | **not met** (about 9,400): the repairs added about 1,400 words |
| — | not predicted | labels in v1 were not mutually exclusive; V2 and V4 contradicted O6; GO required EQUIVALENT above the band |

## 3. Cold read of version 1 and adjudication

One delegate (legend-delegate, sonnet, effort medium as dispatched; no readback recorded), given only the brief and the design table. Verdict: **accept with changes**. Arithmetic: it re-checked Tables 1 and 2 against the file (match) and the condition counts (match for 8 + 5 per allele; **qualification omitted P, U, D**: confirmed, repaired).

| Reader point | Label | What I did |
|---|---|---|
| EQUIVALENT and REDUCED can both hold; REDUCED defined against 1, no multiplicity | CONFIRMED | one scale: ADVERSE needs a point estimate below M and an upper bound below 1; SIGNAL and CONFIRMED rule; rows tested reported |
| Q2 is a difference but labels were ratio-based | CONFIRMED | Q2 given its own EQUIVALENT and ADVERSE definition |
| Section 1 asks "is the amount lower", only soluble read | CONFIRMED | Q1b (total) added |
| V2 and V4 against O6 contradict | CONFIRMED | evaluation order; O9 for an undetected variant; V4 reads an additive expectation |
| Counterexample for I used a negative pull-down | CONFIRMED | removed; Q5 is discovery only |
| I and variant-specific competition not separated | CONFIRMED | merged openly as "I, variant-specific"; the brief now says it cannot split them |
| GO needed 3:1, which O4 calls uninformative; band unknown for scarce alleles | CONFIRMED | qualified GO to R\*; 1:8 and 1:2 inside for NO-GO, all four required for a full GO for unknown-band alleles |
| O1/O5, O2/O6, O6/O7, O7/O8 overlap; mixed result in no outcome; O5 no decision | CONFIRMED | precedence order, O9, O1 requires Q4, O5 and O3 decisions |
| O1 waives the mutant-background arm | PARTLY | priority lowered, arm not removed; the cell-line caveat stays in Section 9 |
| Dosing scheme, tag end, tag-ratio calibration, bin tolerance, harvest time, D residue (N232A two residues from Q230), variant tag control, per-cell co-expression, mixed lysate, pellet control, gel layout | CONFIRMED | each added (dosing as ratios only; dual-tag calibrator; factor-1.5 bin; H1 and H2; D not N232A in the Q230P arm; V0-swap; V7; MIX; PC; within-gel comparison) |
| SD from three runs has 2 degrees of freedom; M widening unlimited; SD of R/R2 is within-run | CONFIRMED | k_q = 4, upper-80-percent factor, M floor 0.67, R/R2 called a lower bound |
| Whole-allele reach at k = 3 is very low | CONFIRMED | Table 2b and a k rule |
| Staged plan is 31 × k not 23 × k | CONFIRMED | staged counts stated (19 and 27 per run, now with the added controls) |
| Order sheet not supplied | NOT A DEFECT | it travels separately by design; the item list is now in Section 11 |
| "New whichever way", "cells that also carried their own wild type", "review" attribution, programme notes tagged [E], "activity measures fell" | CONFIRMED | wording limited to the searches; [P] for the inference; the review named through S2; [H:S#] added; "fell" explained as the paper's restoration |
| Family detail ("sisters", "parents") | CONFIRMED | removed |
| Treatment-scope words ("monitor", "reaches", "re-code", "consumers") | CONFIRMED as undefined | defined once in Section 2 as statements about the programme's claims |
| M = 0.80 has no stated reason | CONFIRMED | stated: the narrowest margin three to four runs can serve at SD 0.13; no biological reason held |

Version 1.1 was **not** re-read by a second reader (the order allows one delegate); its internal consistency was checked by me against the script output (Tables 1, 2, 2b, 4 and the counts).

## 4. Limits

Published items are at abstract depth (PubMed metadata), not full text; allele and abundance facts are carried from the held census through ADV-428's cited lines. The three product-state labels rest on thin held data (P47T: unreadable methods and an unquantified input lane; G372R: unquantified immunofluorescence in n = 2 against 2; Q230P: abstract). The ratio band is a derivation from two held ranges (organoids, unit unstated; mouse, one blot of three lanes). No function readout of the needed kind exists; feasibility of every cell-line step is UNCONFIRMED. The PubMed tool requires every term, so zero counts are weak negatives. The brief is long; a partner may want a one-page cover note, which this window did not write.


Dated ruling (ADV host, 2026-12-04, from ADV-449; the text above is kept): brief v1.1 is NOT offered to the operator as a ready draft: one BLOCKING defect (D1, a GO to R* reachable via O4/O8 without V3a/V3b) and a count grid that skips k = 7. Repair assigned as ADV-452 (v1.2 beside v1.1; register choice left open; the in-frame exon-deleted products arm is a separate addendum, ADV-451).
