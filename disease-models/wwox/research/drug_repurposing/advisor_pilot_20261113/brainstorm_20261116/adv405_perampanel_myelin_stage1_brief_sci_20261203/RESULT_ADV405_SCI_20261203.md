# ADV-405 result: collaborator brief for the myelin Stage 1 (wild-type P8, three arms), cold read, repairs and design gaps (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Reference genotype class only (the brief studies healthy wild-type mouse pups; no mutant line); no individual-level detail; no dose, regimen, concentration or exposure figure of any drug anywhere in this folder (the brief says "the test compound" and "the comparator" only). No mandate bound, mandate_watch not touched, SCI_CODEX not contacted or edited, no spend, no outside contact, no external report (no report hash applies), no classifier or safeguard refusal occurred in this job. RP-045 and the sealed ADV-174/175 material untouched.
Predictions were fixed before the brief text and before the delegate: `PREDICTIONS_ADV405_FIXED_BEFORE_THE_BRIEF_AND_THE_DELEGATE.md` (own commit, before the brief). One delegate (legend-delegate, sonnet, effort medium), given only the brief (`delegate_input/BRIEF.md`, sha-256 `eea66b07fb2a479ffde458a6989249cadde3d11deb1ebace056bbe81ef9141c0`, version 1).
Cost (session_model_census --json, own project folder, this window): 59 turns, model claude-sonnet-5-5, peak context 203,012 tokens, cache read 7,489,621, cache creation 192,306, output 73,065. Delegate: 53,350 tokens, 10 tool uses, about 176 s (harness figures). The delegate's own model and effort read-back was not run by it.

## Decision first

1. **The brief exists and is written for a laboratory that has never seen the programme** (`COLLABORATOR_BRIEF_PERAMPANEL_MYELIN_STAGE1.md`, version 1.1, sha-256 `d19af79ff9a0875b169f2991bdd5c02c89a7d29ee4c205afca0111a924bf1ddb` at the time of this result; about 8,200 words, 15 sections, one glossary, nine labelled sources with depth, an absence statement with corpus and date).
2. **It is handover-ready for preparation, not for the first counted animal.** A laboratory can source animals, validate antibodies, build the counting protocol, calibrate an activity index and the engagement slice assay now. The first counted animal needs four things the brief cannot give: the order sheet (compound identities, comparator, background), a calibrated activity index with a stated tolerance, a stated engagement floor with its reason, and a funder decision on the reach of a FLAT result (Section 15 of the brief).
3. **Text repairs 23 of 38 delegate items (61 percent), design gaps 4 of 38, laboratory-only 10 (26 percent), not a defect 1, clinical 0.** My own two further design items are the reach of FLAT and the length of the exposure window. Five gap clusters (G1 to G5, below).
4. **The reach of the "flat" outcome is the hard number.** At 8 per arm, equivalence at a 20 percent margin needs a between-animal SD of the log count at most 0.145 for a reach of 0.80 (0.196 at a 26 percent margin; 14 per arm: 0.196 and 0.265; unknown whether the preparation reaches it). If the SD is 0.20, a FLAT at the 20 percent margin has reach 0.375. The brief therefore says a non-significant contrast reads NOT SHOWN and a flat T arm without engagement reads UNRESOLVED, never "no effect".
5. **Search of the brief by topic** (corpus: the brief, versions 1 and 1.1, 2026-12-03; regular expressions run in the shell and not saved; the word lists are deliberately not recorded): individual-level detail 0 (version 1.1; version 1 matched only the disclaimer sentence "in a patient"), drug amount (a number followed by a mass, volume, molar or dose unit) 0, clinical-advice phrasing 0; the words dose and dosed appear only in statements that no amount is given and in "dam-dosed" (route). The delegate's own CLINICAL check: none found, places quoted.

## 1. Predictions scored

| Id | Prediction | Result |
|---|---|---|
| P-1 | 45 to 75 items; CLINICAL 0 | **Missed on count** (38 items: 12 + 7 + 7 + 12); CLINICAL 0 hit |
| P-2 | Text-repair 35 to 55 percent; laboratory-only 25 to 40 percent; design gaps 4 to 8 items in 3 to 6 clusters | Text-repair **61 percent (missed, above)**; laboratory-only 26 percent (hit); design-gap items 4 delegate plus 2 own = 6 in 5 clusters (hit) |
| P-3 | Clusters (a) activity match, (b) engagement in the counted animals, (c) route fixes the unit, (d) reach of flat, (e) one primary marker and region; the delegate raises (a), (b), (c) but not (d) | (a) raised (Q4, N3); (b) raised as the floor and the sentinel coverage (Q5, C6, N4), not the one-brain-two-uses form, because the sentinels were already separate; (c) raised only as "who decides dam dosing" (Q6), not as the unit; (d) not raised, as predicted (it is my own, G4); (e) raised partly (Q9 layer 4 landmark), not as the single-primary rule |
| P-4 | Every count and the exact-t quantities reproduce; a 6-litter floor for the blocked Holm test | Every count and every exact-t value held to rounding (the reader's own integration, so agreement is to rounding). **One labelling error found by the reader** (C3: the 15 and 10 percent log sizes were rises while 26 and 20 percent were falls). **My floor was wrong for the final design**: 6 litters is the one-sided floor; the brief's tests are two-sided, so the Holm-corrected blocked test needs 7 and the confirmation at raw 0.05 needs 6; the brief states both |
| P-5 | Items pointing to files the laboratory does not have | Hit (order sheet, Section 14, the optional script) |
| P-6 | Reach of FLAT below 0.5 unless SD at most 0.12 to 0.15 | **Partly missed**: reach of 0.5 is crossed near SD 0.18 at the 20 percent margin and near 0.24 at the 26 percent margin; 0.80 needs 0.145 and 0.196. The direction held, the thresholds were too low |
| P-7 | Safety search 0 hits | Hit |
| P-8 | Laboratory-only: instrument, antibodies, EdU, anaesthesia | Hit (N4, N5, N8, N9, N10, Q11) |

**Explanation test.** E1 (the template carries over, so few text repairs) was **not borne out on its text-repair observable**: 61 percent against at most 50, and one labelling conflict (C3), which is the counterexample I set. It held for arithmetic (every count and break-even value reproduced). E2 (new gap classes from the measurement problems) held: G1 (activity index) and G2 (engagement) are in the list, and the comparator problem (the third weak part) surfaced as an own item and in the pre-mortem guard, not as a delegate item. Why the text repairs were high: the brief is longer than the earlier ones (about 8,200 words against about 5,000 for the pup brief) and the repairs are mostly undefined terms, forward references and one missing section that I cited and did not write; no repair is a number that was wrong in the design, apart from C3.

## 2. The design gaps

| Gap | What is open | Who closes it | Where |
|---|---|---|---|
| G1 activity match as a number | The instrument, the tolerance and a calibration that shows the index sees the test compound at all; the repair added only the logical rule that the tolerance must be narrower than the index reduction of arm T | the laboratory, before the first animal (cases I1 to I3 give the reading if it cannot) | brief 5, 15 (1) |
| G2 engagement | The floor of "verified", its reason, representativeness of 4 sibling sentinels per arm (not the counted pups), and an effect lost in slicing or retained by a class that may not wash out | the laboratory (floor); the sentinel result before the counted animals are read | brief 6, 15 (2) |
| G3 analysis model with a covariate | Closed by a rule change: the primary analysis is covariate-free, the adjusted analysis a pre-declared sensitivity analysis | closed in v1.1 | brief 9 |
| G4 reach of FLAT (own) | At 8 per arm FLAT needs a small SD; accept NOT SHOWN, go to 14 per arm (42 animals), or widen the margin with a stated reason | the funder, with the pilot SD of the first 4 litters | brief 8 (4), 15 (3) |
| G5 exposure window (own) | The reading depends on exposure days (E2a early, E1 accumulating); no minimum is set because pup tolerance is unknown | the laboratory states the window; days are reported with every outcome | brief 4, 15 (4) |

Classification file: `CLASSIFICATION.tsv` (built by `build_classification.py`). The reader's report is kept unedited: `delegate_output/COLD_READ_MYELIN_BRIEF.md` (with its two check scripts).

## 3. Mapping of O1 to O7 to the outcome-map conventions of ADV-404 v1.1, and the programme decisions each would move

The map v1.1 (ADV-401/404) covers RNA, slice and pup measurements; it has no myelin Stage 1 section. I did not edit it (ADV-401/404 own it). The brief carries the origin tags of the map (E, P, N) in its outcome table. The rows below are **[N] inferences of this result** (premises: ADV-386 section 4.4, the brief), proposed for ADV to place or not; no probability is carried (the programme's priors for P8 are withheld from the brief).

| Outcome (brief Section 10) | Moves | Held when |
|---|---|---|
| O1 (T UP, C UP matched) | the perampanel myelin wording (RP-016, RP-054): the opportunity is generic to activity lowering, perampanel not distinguished on this axis | engagement not verified, the match fails (I3) |
| O2 (T UP, C not moved) | the same wording: receptor-specific early-differentiation shift; still no functional sheaths; RP-054 P10 question unchanged | as above |
| O3 (T DOWN with more CC3 or lost cohort) | the caution becomes a prediction supported in vivo; Stage 3 priority falls | exposure days too few for E1 |
| O4 (both DOWN) | nothing about AMPARs; a second comparator (arm Cb) | the comparator is unsuitable |
| O5 (FLAT, FLAT) | neither route at P8 and these exposures; weak to reach (G4) | engagement not verified; underpowered (NOT SHOWN) |
| O6, O7 | a third explanation; the reason the ratio is secondary | none |

A **surprise** would be a progenitor count that moves (the routes agree it should not). The earliest laboratory time is structural: engagement and activity calibration precede the counted animals.

## 4. Things I did and did not do, and limits

- Carried by label, not re-read: the Fig 5C slice values (second-hand figure reading), the unit of n of the genetic-loss reference (14 per group; the brief asks the laboratory to read the legend), the rabbit paper (abstract depth; four access routes had failed in ADV-386). Every PMID, PMC id and DOI in the brief's source section was resolved against PubMed metadata on 2026-12-03 (PMIDs 42334020, 28608780, 30355492, 9655812, 27796063, 26985043, 15128855, 39350791, 37428632, 26439639, 31934627, 25739948); PMC ids and DOIs agree with ADV-383/386.
- New lead found while resolving sources (abstract depth, not used for a direction): the P7 rat acute-exposure study (PMID 39350791) tested an SV2A-type compound as well as the test compound's class, and neither raised cell death; the earlier notes carried it only for the test compound's class. It supports the SV2A-class comparator on acute safety only; its effect on the newly formed count is not held.
- The reader's arithmetic is its own numerical integration (no scipy), so agreement is to rounding. My stand-alone script reproduces the first run's output byte for byte (`cmp`, 2026-12-03).
- No receipt was added to the ledger and no card was added, so `repurposing_view.py check` was not needed for this landing.
- The brief was not run through a second reader after the repairs (the ADV-404 pattern would be a next step if ADV wants one).

## 5. Proposed dated line for ADV (I edited no portfolio row, no map, no sheet)

"ADV-405 (2026-12-03, SCI): COLLABORATOR_BRIEF_PERAMPANEL_MYELIN_STAGE1.md v1.1 (wild-type P8, vehicle, test compound, activity-matched comparator, 8 per arm from 8 litters, absolute newly formed counts primary, engagement sentinels, outcomes O1 to O7 with ADV-404 origin tags; no amount of any compound). Cold read (one sonnet medium delegate, brief only): 38 items, 23 text repairs applied, 10 laboratory-only, 4 design gaps (1 closed), 1 not a defect, clinical 0. Open before the first counted animal: order sheet, calibrated activity index and tolerance, engagement floor with reason, a funder decision on the reach of a FLAT result (SD at most 0.145 at 8 per arm for a 20 percent margin; 14 per arm needs 0.196). Ready for preparation, not for the first counted animal. Perampanel myelin status unchanged: caution and opportunity, both unproven in Wwox."

## Provenance

Read by me: ADV-405, ADV-386 result, ADV-396 addendum, ADV-390 brief and design script, ADV-395 predictions and result, ADV-382 addendum head, ADV-404 summary and map v1.1 sections, ADV-383 table rows, roadmap Standing method bullets. Files in this folder: brief, predictions, `receipts/design_table_adv405.py`, `receipts/design_table_adv405_standalone.py`, `receipts/design_table_adv405.txt`, `own_checks/apply_repairs.py` (the text-repair script, with the replaced fragments), `delegate_input/`, `delegate_output/`, `CLASSIFICATION.tsv`, `build_classification.py`.
