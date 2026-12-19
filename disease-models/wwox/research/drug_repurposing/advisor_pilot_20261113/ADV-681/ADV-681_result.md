# ADV-681 result (HE, 2026-12-19): the three early cards are inside the count where they are pertinent, and outside it by a stated rule where they are not; no change

Not medical advice; harness only. **No code, no regeneration, no ranking, status or BATCH_COMMIT change.** Read from `coverage/assertion_pertinence.tsv`, `coverage_matrix.json`, `priorities.json` and `framework/scripts/repurposing_coverage.py` at `main` (2026-12-19).

## Step 0
ADV-678 did not settle this: it counted papers among the assertions that ARE pertinent and did not trace the assertions that are not. Not a duplicate; the answer below is the definition ADV asked to have on the record.

## The definition (where the population is fixed)
`listed_pertinent_assertions` = `len(L3["assertion_ids"])`, and `L3["assertion_ids"]` = the ids of observations of kind `readout_in_wwox_system`, `case_report_wwox_clinical` or `genotype_comparison_vs_wild_type` that `counts_L3 == yes` (`observation_levels`, `repurposing_coverage.py`). An observation exists only for a row of `assertion_pertinence.tsv` (card, assertion, need, evidence kind, sign, counts_L3). `assertions_naming_no_paper` counts, **inside that same population**, the assertions whose `source` text names no `PMID n` and whose `receipt` carries no `FTR-<date>-<PMID>-<n>`. An assertion outside the population is outside both numbers, by the same rule. So the field cannot "report zero meaning not counted" for an assertion that is pertinent: it is built from the same list as the assertion count. It can be zero for an assertion that is not pertinent, which is correct, because that assertion is not in the denominator either.

## The 18 pertinence rows, one by one
The three cards hold 18 assertions and the table holds 18 rows for them (A-ETX-1 has two rows, for two needs; A-ETX-2 has none).

| card | assertion | kind in the pertinence table | in `listed_pertinent_assertions`? | how it names its paper |
|---|---|---|---|---|
| EB-ETX-01 | A-ETX-1 (x2 needs) | readout in a WWOX system | **yes** | source "Cheng 2020 Figure 7b" has no PMID; the **receipt** `FTR-20260804-32000863-01` does, so it counts as paper 32000863 |
| EB-ETX-01 | A-ETX-2 | none: epistemic status is not DATO (an `unverified_hypothesis`) | no row; not an observation | restates A-ETX-1's figure; no receipt |
| EB-ETX-01 | A-ETX-3 | readout in another disease | no (kept apart: not WWOX evidence) | receipt names 29463073 |
| EB-KD-01 | A-KD-1 | clinical case report, benefit | **yes** | source "Chong 2023 case series ... CLAIM 042", no PMID, no receipt: **naming no paper** |
| EB-KD-01 | A-KD-4 | clinical case report, null | **yes** | "PMID 35573960" in the source |
| EB-KD-01 | A-KD-2, A-KD-3 | uninformative case report; out-of-scope endpoint | no (listed, not counted) | "CLAIM 042 evidence boundary" |
| EB-VGB-01 | A-VGB-1, 2, 3, 5, 6, 10 | clinical case reports | **yes (6)** | each has "PMID n" in the source: 30361190 (x2), 37583270, 35573960, 42092735, 36537114 |
| EB-VGB-01 | A-VGB-4, 9, 11 | unresolved sign; out-of-scope endpoint; uninformative | no (listed, not counted) | PMIDs present |
| EB-VGB-01 | A-VGB-7, 8 | safety signal | no (kept apart: `safety_signals_kept_apart`) | A-VGB-7 PMID 41442931; A-VGB-8 "Stevering 2025", no PMID |

Result: **9 of the 18 reach `listed_pertinent_assertions`** (A-ETX-1, A-KD-1, A-KD-4, A-VGB-1, 2, 3, 5, 6, 10). The ketogenic row's `assertions_naming_no_paper = 1` is exactly A-KD-1; the vigabatrin row's 6 assertions rest on 5 papers; the ethosuximide family row's one assertion rests on 1 paper, found through its receipt and not its text. The other nine are outside by rule and are not hidden: `L3.listed_not_counted` names each with its kind (`case_report_uninformative`, `out_of_scope_endpoint`, `case_report_wwox_clinical` with unresolved sign), `safety_signals_kept_apart` carries the two safety signals, `signs_other_disease_precedent_not_observed_here` the other-disease one. A-ETX-2 is the only assertion of the 18 that appears in no coverage structure: it is not a DATO assertion, so it is neither listed nor flagged `unassessed_assertions_on_card` (that flag is defined for DATO assertions only; the 8 currently unassessed belong to P11 and K01). It is a hypothesis restating a figure already counted as A-ETX-1; nothing about papers is lost by its absence.

## What I checked and found no gap in
* Every card in the population that has an assertion counted as pertinent and naming no PMID is reported under `assertions_naming_no_paper` (the one case is A-KD-1); none is dropped before the count.
* The pertinence table, not the paper text, decides who is in the population; a pertinent assertion cannot leave the field zero by being "unreadable".

## A real limit, to be stated and not patched
"Naming no paper" means **naming no `PMID n` and no `FTR-<date>-<PMID>-<n>` receipt id**, not "paper unknown". A-KD-1's text says "Chong 2023 case series", and A-VGB-10 (PMID 36537114) is "Chong 2023 (PMID 36537114) case series": they are very likely the same paper, so the ketogenic row's true paper count is probably 2, not "1 plus one naming none". Matching an author-year string to a PMID would be an inference the counter should not make, and any such link belongs in the card (add the PMID to A-KD-1's source or receipt) by whoever owns the card. The field's `paper_count_scope` already says the count is of PMIDs named in the source text or receipt id. If a name is wanted that cannot be misread, `assertions_naming_no_pmid` would be more exact than `assertions_naming_no_paper`; I did not rename it, because a rename regenerates the coverage, the view and the package for a wording that the scope sentence already carries.

## Recommendation
Change nothing in the counting. Optional, for the card owner: put `PMID 36537114` (if the Chong 2023 case series is the same paper) in A-KD-1's source; that would turn the ketogenic row from "1 paper, 1 naming none" into "2 papers" with no code change.
