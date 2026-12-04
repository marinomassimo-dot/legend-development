# RESULT ADV-430: second read of the two partner-facing documents (SCI, 2026-12-04)

Hypothesis level. Not medical advice. No individual-level detail; no dose, regimen, amount or concentration of any drug or vector in any file of this folder. No mandate bound or touched; SCI_CODEX not contacted and its dossiers not opened; the held ADV-407 worktree not read; no spend; no refusal, challenge page or 403 in this window. One outside read: the public Ensembl REST cross-reference of ENST00000355860 (read-only, 2026-12-04), to turn the addendum's "99 percent / 74 percent" from NO RECEIPT into MATCH. Order: `assignments/ADV-430.md` (main 45bed49ac). Own worktree `sci_adv430_20261204`. Predictions fixed before opening either document: `PREDICTIONS_ADV430_FIXED_BEFORE_READING_THE_DOCUMENTS.md`.

## Answer first

| Document | Verdict (decision: send as it is, or after corrections) | BLOCKING | WORDING | Corrections |
|---|---|---|---|---|
| RNA endogenous-allele and NMD-arm addendum (adv425) | **NOT READY**: send after the two one-sentence fixes; the brief itself is unaffected (the addendum is optional and separate) | 2 | 14 | `CORRECTION_LIST_DOC1_ADDENDUM_ADV430_20261204.md` |
| Partner index v3 with plan v1.2 (adv426) | **READY** as it is; apply IDX-W1 to IDX-W5 first (cheap, and they change what the partner believes or must guess) | 0 | 14 | `CORRECTION_LIST_DOC2_PARTNER_INDEX_V3_ADV430_20261204.md` |

The two blocking defects of the addendum were found independently by the cold delegate and by me:
- **ADD-B1** (control 3): the donor-edit positive-control line is expected to lose exon 5 completely (brief section 5: "121 (A) with no normal product"), so f is already about 1 and cannot "rise"; the addendum assigns no readout to the rise of that product. Control 3 status gates every "no decay" statement (A4, A8). Fix: judge "rose" on the absolute level of the exon 4 to exon 6 product against reference transcripts (junction-specific qPCR or dPCR), not on f.
- **ADD-B2** (L and rounds): L is defined as formed on "six" parent control-condition preparations of "the first round" before any edited trace is read, but the order of work (A6) yields none at step 1 and three at step 3; the second clone and the mock-edited clone are harvested at step 4, outside the parent's round, and the 48 and 60 count does not include the repeats that would be needed. Fix: say which preparations form L at each step and either harvest both parent control conditions first or add a parent triplet to each later harvest.

Both sit in the sections A3 to A8 that ADV-425's repair rewrote. ADD-B1 was already in the first version (control 3 "decay-sensitive" with no readout; the first blind reader did not raise it) and survived the repair; ADD-B2 sits in the repaired rule for L and the repaired order of work (the repair moved L to "the parent's first round", which the staged order cannot supply). Numbers did not leak: every number traced in the addendum matched its source (27 rows: 21 MATCH, 4 MATCH with a wording note, 2 DIFFERENT: ADD-W2 pointer to brief sections 13 and 15 that contain no qPCR ordering rule, and ADD-W3 the level of evidence for the short isoform's increase in PMID 30362252, protein blot, not RNA).

For the index, 18 rows traced to the five briefs and the sheet (14 MATCH, 4 wording findings), and every total recomputed (slice and pup and replacement litters at four null frequencies, the 45/57/170/217 sums, 22 = 14 + 8 sharing rows, 25 decisions by owner and status) reproduced. The residue is at the seams between the index, the sheet and the briefs: question 3 asks for a purpose (null floor at P20 and P30) that the sheet itself says the stored P17 material does not meet (IDX-W5); the RNA row names the second cell line as a blocker of the first counted animal while the sheet and the brief put it after round 1 (IDX-W9); the replacement row lists four of the seven blockers (IDX-W6).

## Question (d): the four gaps the addendum left to the laboratory

Could a receiver resolve each without the programme? **Yes for all four** (clone rejection rule; reference transcript choice; harvest timing of each route; knock-down adequacy beyond control 1); table with what each needs in the addendum correction list. The cold delegate agreed on the underlying points and listed in addition what it could not resolve alone: transcriptome-level primer specificity (a laboratory check), the thresholds (untested choices, not resolvable from any page) and the level amplicon's exon choice, which needs the list of the 12 transcripts that the addendum cites but does not print (ADD-W2).

## Predictions against outcomes

| Prediction (fixed before reading) | Outcome |
|---|---|
| Addendum: 2 BLOCKING (range 0 to 4) | Observed 2; both readers; H2 (repairs leak) holds for the addendum |
| Index with plan: 2 BLOCKING (range 0 to 5) | Observed 0 by both readers; H1 (repairs hold) holds for the index. The point prediction was wrong |
| At least 5 WORDING per document | 14 and 14 |
| 2 of the 4 left-to-lab gaps resolvable alone, at least one not | 4 of 4 resolvable; prediction wrong |
| Counterexample that drops H1: a number differing from its cited line | Not met for numbers; met for two scientific statements of the addendum (ADD-W3 level of evidence; ADD-B2 internal rule conflict) |
| Counterexample that drops H2: zero blocking after cold read and check | Not met for the addendum; met for the index |

## Validation rule (research decisions only; no treatment guidance)
- **Decision named:** whether each document is ready to send to a laboratory partner.
- **Minimum useful result:** per document, a dated list of BLOCKING, WORDING and LEFT-TO-LAB defects with a quoted line and a source line, and a verdict. Delivered.
- **GO action:** index: send it as it is, or with IDX-W1 to W5 applied first. Addendum: after ADD-B1 and ADD-B2 are applied by the authors.
- **NO-GO consequence:** addendum held until the two fixes; the RNA brief goes without it meanwhile (it is complete without the addendum, ADD1:5). No other work is blocked.
- **Inconclusive use:** not triggered (the cold read ran for both documents).

## Method, delegate and its limits
One delegate (legend-delegate, sonnet, effort medium) read both documents cold, given only copies of the addendum and the RNA brief (folder 1) and of the index, sheet, Tables A to C and the RNA brief (folder 2), outside the repository, with no author report, result, prediction or count. Report as delivered: `delegate_blind/COLD_READ_DOC1_ADDENDUM.md` and `delegate_blind/COLD_READ_DOC2_INDEX_V3.md`. It held only the RNA brief of the five, so the index's citations to the other four briefs were checked by me, from the line files (own-checks Part 2). Its misses: it marked the sheet's "52 slices at 0.68" and "six open routes" as CANNOT CHECK; both are MATCH at S403:31 and R402:7. Its one misreading of a table (D10) cost nothing.

## Duplicate check by content (2026-12-04)
grep of `advisor_pilot_20261113` for the addendum's and the index's file names outside their own folders and this one: no second reading of either document on main 45bed49ac. Corpus: that folder, that date; other windows' unlanded work not seen.

## Limits
The corrections are not applied (the order forbids editing the authors' files). Citations at the programme's depth: PMID 36893203 is abstract plus body keywords in the held note; PMID 30362252 body read in the held note, protein-level increase; PMID 25403906 abstract. The addendum's sequence claims (4 of 12 transcripts, at least 8 mismatches) were checked against the author's recorded outputs and by arithmetic on the brief's coordinates, not by re-running their scripts. No wet result exists for either document; every threshold in the addendum remains an untested choice.

## Files
`PREDICTIONS_ADV430_FIXED_BEFORE_READING_THE_DOCUMENTS.md`; `OWN_CHECKS_NUMBERS_AND_CROSSREFERENCES.md`; `CORRECTION_LIST_DOC1_ADDENDUM_ADV430_20261204.md`; `CORRECTION_LIST_DOC2_PARTNER_INDEX_V3_ADV430_20261204.md`; `delegate_blind/COLD_READ_DOC1_ADDENDUM.md`; `delegate_blind/COLD_READ_DOC2_INDEX_V3.md`.

## Cost (measured)
SCI window, `session_model_census.py --json --dir <own project folder>` at the time of writing (56 turns): claude-sonnet-5-5 on 56 of 56 turns, effort read back high on 56 of 56, first-turn context 32,236, peak context 228,738, cache creation 218,032, cache read 6,479,364, output 79,352. One delegate (sonnet, effort stated medium): 154,275 tokens reported by the harness, 12 tool uses, about 460 s; its turns are not in this census.
