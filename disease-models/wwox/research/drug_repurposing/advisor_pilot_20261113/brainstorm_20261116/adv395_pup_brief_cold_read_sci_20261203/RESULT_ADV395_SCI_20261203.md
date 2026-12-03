# ADV-395: cold read of the rank-3 pup brief, repairs, and the pre-mortem check (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug anywhere. No mandate bound, no outside contact, no spend, no frozen or sealed item touched (RP-045 untouched), no SCI_CODEX file opened. External-contribution intake: none (no report received). Cost (session_model_census): see the last section.

## Decision first

1. **The brief is not handover-ready yet, but it is close: it can start breeding and video housing now, and it cannot start the first harvest (A1, B1, A4) until four design questions are closed.** The cold reader answered "could we start without a call: no" for the first harvest arms. After the repairs (33 text repairs applied to the brief, now version 1.1, dated foot section 14) the remaining blockers are design questions, not wording.
2. **Four real design gaps** (the ADV-374 pattern: gaps found on the first cold read, fixed once the gap is named):
   - **G1, reach of ABSENT** (found by me, not by the delegate). At 8 animals per arm, with a true difference of exactly zero, the chance that the equivalence rule at question level succeeds is 0.23 at a margin of 1.0 SD (two one-sided t tests, 100,000 simulated draws; `own_checks/tost_reach_output.txt`); 0.54 at 12, 0.74 at 16, 0.86 at 20 per arm. For log DI with the margin 0.64: 0.76 at an SD of 0.43, 0.23 at 0.64, 0.04 at 0.85. So the "ABSENT (equivalence)" cells of the block table (rows 3 to 5) will mostly read "not settled" at this size. Needs a funder decision: accept and say so (done in the text), 16 to 20 per arm for A1 and A2 (10 litters per 16 knockouts), or a wider margin.
   - **G2, arm A4**. If the compound goes through the dam the litter is the unit (about 5 litters per 8 knockouts, against the 7 units the paired test needs); and the suppression criterion is passable only if the untreated knockouts show enough events in the P9 to P12 window: at least 5 untreated events with no treated event, 7 with one, 9 with two, 10 with three (`own_checks/a4_events_needed_output.txt`; equal pup-days, Poisson, exact interval, overdispersion ignored so these are floors). The untreated rate is unknown. Needs the laboratory's route choice and the untreated rate from the satellite arm and the first A2 litters.
   - **G3, Methods and counts the programme has not read**: mouse-line identity (alleles, Cre driver, background), the camera set-up and event definitions behind the "beginning at P9" sentence, and the neuron-targeted P17 to P18 counts. Not found after: strings (Synapsin, Syn-Cre, floxed, stock, background, generated, crossed, camera, video, P9, P17, P18, CC1, PDGFR) in `disease-models/wwox/**/*.md` on 2026-12-03; the held ingestion of PMID 33914858 (`analysis/repudi2021_complete_bundle_ingestion_20260923.md`) has the supplement figures, the "beginning at P9" sentence and the camera Methods sentence on spontaneous seizures, but no mouse-line generation Methods and no P17 to P18 counts of the neuron-targeted line; the publisher page returned 403 on 2026-09-11 (held note). Needs the Methods read at primary level (a text task) or a question to the authors; no PDF is requested from the operator.
   - **G4, numerical reading of the block table**: "no change", "equals", "smaller", the interval and scale of the age-by-genotype interaction and its power. Needs pilot SDs and one power calculation; until then the table has a default, **not settled**.
3. **Predictions** (file `PREDICTIONS_ADV395_FIXED_BEFORE_THE_DELEGATE.md`, written before the delegate was dispatched): E2 (new gap classes, analysis-level) held; E1 (the brief's own controls prevented the old gap classes) held for arithmetic only. Scored in section 2.
4. **Pre-mortem** (ADV-380, rank 3): of the 8 NOT GUARDED reasons, **7 are now GUARDED and 1 PARTLY** (the one-versus-two-block reasoning, residual G1 and G4). Section 3.
5. **Hits on the safety search**: 0 individual-level details, 0 drug amounts, 0 clinical-advice sentences in version 1 and in version 1.1 (section 4).

## 1. The cold read

One fresh delegate (`legend-delegate`, sonnet, effort medium; the census reads back the model actually run), given only `delegate_input/BRIEF.md` (sha-256 `a85f1d114edcc4bcc35673090afb2cd83082f6b5c235337458f027395114f1f6`, version 1 of the brief), the five lists of ADV-374 and the order to recompute all arithmetic. Report: `delegate_output/COLD_READ_PUP_BRIEF.md`. Counts: QUESTIONS 24, TERMS 12, CONFLICTS 9, NEEDS 14, CLINICAL 0. Its arithmetic checks held (animal and litter counts, permutation floors, the 0.31 and 0.39 bounds, the DI ratios, Holm thresholds); the one failed check is C4 (the pilot rule compares the SD of pair differences with unpaired break-even SDs), which I re-derived: 1.288 / 1.16 = 1.11 and 0.644 / 1.16 = 0.56 for the paired analysis. The delegate used a central-t approximation for the break-even table (no scipy); the exact noncentral t was recomputed in ADV-390 and was not redone here.

Item classification: `CLASSIFICATION.tsv` (built by `build_classification.py`). Of the 59 delegate items: **33 TEXT_REPAIR (56 percent), 7 DESIGN_GAP, 19 LAB_ONLY, 0 NOT_DEFECT**; with my 4 own items: 35 / 9 / 19 / 0. For comparison ADV-374: brief 1 had 39 percent text repairs and 6 design gaps in 56 items; brief 2, 30 percent and 8 in 61. The share of repairable text is higher here (a longer, denser brief), the number of distinct design gaps is 4 (ADV-374: one gap cluster in brief 1, three in brief 2).

## 2. Predictions against what came out

| Prediction | Result |
|---|---|
| P-1 45 to 70 items, CLINICAL 0 | **Hit** (59; 0) |
| P-2 items about files the laboratory does not have | **Hit** (T2, T3, T4, N13) |
| P-3 a count item on the control genotype classes | **Hit** (Q2: the cross gives three non-knockout genotypes; version 1 said two). I added that the Cre-positive heterozygous class is heterozygous in neurons (O2) |
| P-4 the equivalence rule's reach, raised by the delegate in under 50 percent | **Delegate raised the label conflict only** (C2); the reach limit (G1) is mine |
| P-5 vendor and protocol items, class laboratory-only | **Hit** (N1 to N14 except N13) |
| P-6 text-repair share 30 to 45 percent, design gaps 3 to 7, laboratory-only 30 to 45 percent | **Partly missed**: text-repair share 56 percent (above range), design-gap items 7 (in range), laboratory-only 19 of 59 = 32 percent (in range) |
| P-7 at least 6 of 7 NOT GUARDED rows become GUARDED; the remainder is the block reasoning | **Hit** (7 of 8 reasons GUARDED, 1 PARTLY: the block reasoning) |
| P-8 safety search: 0 hits of the first two kinds | **Hit** |

Explanation test: E1 (the brief's own glossary, arm table and budget prevented the earlier gap classes) holds for arithmetic (every listed check held except C4, a wrong comparison rather than a wrong number) and for terms (12 items, mostly references to programme files and notes). E2 (new, analysis-level gaps) holds: G1, G2 and G4 are analysis-level (statistics and trial design), which the ADV-374 classification did not record for the RNA brief. Counterexample sought: an arithmetic conflict (found: C4, a wrong comparison, not a wrong number) and a design gap found only by the delegate (found: G2's passability; G3 is a reading gap). Both explanations stand.

## 3. Pre-mortem check (ADV-380, rank 3)

The assignment says 8 NOT GUARDED reasons; the ADV-380 result table has 7 rows with that label because the delegate's items 3.2 and 3.10 are merged in one row ("no design"). At the delegate's item level the 8 are 3.1, 3.2, 3.3, 3.6, 3.7, 3.10, 3.11 and 3.12. Status now (version 1.1; section numbers are the brief's):

| ADV-380 item | Reason | Now | Where, and residual |
|---|---|---|---|
| 3.1 | "Pre-seizure" cannot be certified | **GUARDED** | Sections 3, 6: margins, continuous video, satellite EEG, null stated as an age claim; the arm's relabelling number is the laboratory's (Section 8); the EEG implant is UNCONFIRMED |
| 3.2 | No design | **GUARDED** | The brief itself (Sections 4 to 8) |
| 3.3 | One versus two blocks | **PARTLY** | Section 8 table with A2, A4 and the suppression criterion; residual G1 (ABSENT cells hard to reach), G2 (A4 passability), G4 (numerical rules); default "not settled" |
| 3.6 | Harvest handling | **GUARDED** | Section 5: written protocol, interleaved order, time-to-freeze covariate; the target interval is the laboratory's (UNCONFIRMED) |
| 3.7 | EEG surgery contaminates tissue | **GUARDED** | Sections 4 and 6: satellite arms, no tissue |
| 3.10 | Multiplicity and no definition of a difference | **GUARDED** | Section 8: Holm over four, PRESENT, ABSENT and NOT SHOWN defined; the reach of ABSENT is G1 |
| 3.11 | Phospho is not activity; STAT in bulk reflects glia | **GUARDED** | Sections 5 and 10: secondary substrate, covariates (version 1.1 adds the oligodendrocyte-lineage densities to the covariates of R1 and R4), limits written |
| 3.12 | Oxysterol near the quantification limit | **GUARDED** | Section 5: age series, limit stated per sterol and age, DNA and NeuN normalisers |

The eight reasons that were PARTLY in ADV-380 (3.4, 3.5, 3.8, 3.9, 3.13 to 3.16): 3.4, 3.5, 3.13, 3.15 and 3.16 GUARDED by Section 5 and 9 text (delay-equivalent days, required covariates, deletion check, littermate pairing, positive controls and age series); 3.9 GUARDED as a budget (pilot rule, with the repaired paired and unpaired SDs); 3.8 (per-animal panel in one pup) GUARDED by the tissue map, with the minimum mass per assay left to the laboratory; 3.14 GUARDED as a stated limit ("primary" means seizure-independent, neuron-mediated).

## 4. Search of the brief by topic

Corpus: `COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md`, version 1 (sha-256 `a85f1d11...`, as delegated) and version 1.1 (sha-256 `32fd86460270eaf0b4f31e236da7674da1d91eb1436e78f5cf6508925d2ffb0a`), 2026-12-03, searched by topic with regular expressions run in the shell and not saved. Topics (the word lists are deliberately not recorded): individual-level detail, variant or database identifiers of a person, drug amounts (a number followed by a mass, volume, molar or dose unit), clinical-advice phrasing addressed to a person. Result: no person-level terms; no variant identifiers; one amount-like numeral in both versions, `130 mg/dl`, which is a blood glucose value of wild-type mice, not a drug; the only treatment words describe experimental animal arms (treated knockouts, treated controls) and the disclaimer ("supports discussion with a treating clinical team"). The word "family" appears only as "Holm family" in version 1.1. Delegate's own CLINICAL check: none found (quoted places in its report).

## 5. What I did not do, and limits

- One delegate only; no second reader and no verification of the repairs by a fresh reader. A repaired brief has not been cold-read again (ADV-374 did the same). Whether a second read is worth it before the funder decides G1 to G4: I would wait, because the open items are decisions, not wording.
- G3 is a not-found after the strings above in the held Markdown corpus; I did not open the publisher page (403 on 2026-09-11 in the held note) and did not look for an open-access copy of the Methods of PMID 33914858; a PMC or preprint copy may exist (unverified).
- The reach calculation uses t tests; the brief's own test is an exact permutation test of the same size. The conclusion (equivalence at 8 per arm is rare) does not depend on that choice, but the exact figures would differ slightly.
- The repaired brief proposes six rules that are mine (blinded pooled SD in the pilot, genotype and marking at P3 to P4, extra table rows and catch-all, the A4 comparison wording, the Cre-positive control sensitivity, the cohort-level scope of video exclusion). ADV may veto any; the fallback is to restore the version 1 sentence (kept in `delegate_input/BRIEF.md`).
- ADV-380 and ADV-365 files and the synthesis premise correction were not edited.

## 6. Proposals (ADV decides; fallback: leave as is)

1. Treat the brief as "handover-ready for breeding, video and the stage-1 pilot; not for the first tissue harvest" until G1 to G4 are closed; record the four gaps and what each needs in RP-054.
2. G3 first, because it is a text task: read the Methods of PMID 33914858 at primary level (open-access route first), then add the line identity and the event definitions to Section 3 and 6; do not ask the operator for a PDF.
3. G1 is a funder decision between three options (accept, 16 to 20 per arm for A1 and A2, wider margin); my recommendation: raise A1 and A2 to 12 per arm only if the equivalence reading matters for the block table, otherwise accept and keep the default "not settled" because equivalence needs about 20 per arm to reach 0.86.
4. A second, cheaper step: a pilot-only first release (the first 5 pairs of A1 and A2) which fixes the SDs that G1, G2 and G4 depend on.

## 6b. Measured cost (session_model_census.py, read back from the transcripts)

| Window | Model run | Turns | Effort read back | Cache creation | Cache read | Output | Peak context |
|---|---|---|---|---|---|---|---|
| This session (own project folder, `--json --dir`) | claude-sonnet-5-5 (all turns) | 52 | high | 168,791 | 5,668,758 | 74,157 | 179,497 |
| The single delegate (its subagent transcript) | claude-sonnet-5-5 (all turns) | 6 | medium (as asked) | 49,378 | 205,482 | 24,801 | 58,310 |

The census was taken before the commit and the message to ADV, so a few turns after it are not counted. Census of the session covers only the transcript in the own project folder (no earlier part exists in another folder).

## 7. Files

`PREDICTIONS_ADV395_FIXED_BEFORE_THE_DELEGATE.md`; `delegate_input/BRIEF.md` (version 1, kept); `delegate_output/COLD_READ_PUP_BRIEF.md` (delegate's report as delivered); `CLASSIFICATION.tsv` and `build_classification.py`; `own_checks/tost_reach.py` and output; `own_checks/a4_events_needed.py` and output; the repaired brief `../adv390_pup_cohort_brief_sci_20261203/COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md` (version 1.1, Section 14).
