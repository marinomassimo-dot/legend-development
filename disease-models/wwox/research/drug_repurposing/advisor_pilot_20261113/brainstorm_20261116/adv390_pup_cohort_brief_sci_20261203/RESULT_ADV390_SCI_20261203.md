# ADV-390: brief for rank 3, the pre-seizure pup cohort with a per-animal panel (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug anywhere. No mandate bound, no outside contact, no spend, no frozen or sealed item touched (RP-045 untouched), no SCI_CODEX file opened. External-contribution intake: none (no report received).

## Decision first

1. **Rank 3 now has a brief**: `COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md` (about 5,000 words, self-contained, no programme labels). Whether it can be handed to a laboratory is **not yet known**: the ADV-374 cold read (a fresh reader given only the file) was not run here because the assignment allows one delegate and that one was used for the blind recompute. I recommend that cold read as the next step; I ran a vocabulary self-check instead (programme labels and "held"-type words removed, 0 hits left).
2. **Printed variances: none exist for any readout of the panel** in any Wwox preparation (pSer9 is one representative blot with no animal count; the P17 oligodendrocyte counts are plot-read means, three mice per genotype, no printed spread; sterol, 24S-HC, STAT and every pre-seizure datum are unmeasured). The only printed spreads belong to other quantities (provoked-seizure score, log SD 0.54 to 0.94 in 6 to 7 knockouts; evoked-potential latency) and are quoted as context, not transferred. So the sample size is **not a number computed from a variance**: it is fixed by variance-free quantities (exact permutation floors; the standardised difference each size detects) and a **break-even SD** per readout, and the pilot (first 5 pairs of the 8) supplies the variance. For the P17-size differentiation-index effect (log -1.29) the break-even SD is **0.85 at 8 per arm** (0.64 at 5; 0.43 if the early effect is half of the P17 one).
3. **Design**: 8 knockouts and 8 litter-matched controls per cell (the smallest litter-matched size whose floor, 0.0039, clears the Holm threshold 0.0125 for four questions; 7 pairs is the minimum). Stage 1, neuron-targeted line: P6 (3 days before the one documented onset, P9), P12, P17 (counting-assay positive control), P12 with seizure suppression and treated controls, plus a no-tissue video-EEG satellite: 40 knockouts, 36 controls, 76 animals, about 23 litters. Stage 2, germline null: P7 and P17 plus a satellite: 24 knockouts, 20 controls, 44 animals, **53 to 68 litters** at the 6.5 to 5.1 percent frequency (18 if the 19.5 percent of another null line applied). Stage 2 is gated on Stage 1 and on a genotype count at the harvest age.
4. **The one-versus-two-block limit is settled as a table** (brief Section 8): a pre-seizure cross-section answers only "a seizure-independent deficit exists or not"; one block versus two needs P12 (interaction against P6) and the seizure-suppressed arm **with its suppression criterion and treated controls**; if the criterion is not met the question is declared not settled.
5. **A finding not in ADV-380**: in the neuron-targeted line oligodendrocyte-lineage cells keep Wwox, so any stage deficit there is **neuron-mediated, not cell-autonomous**; "primary" in the brief means seizure-independent. The null cannot separate the two. The premise wording of the synthesis (rank 3 "can end the one-versus-two-block question") needs the dated correction ADV-380 proposed; I did not edit the synthesis (proposal in section 4).
6. **The "pre-seizure" claim for the null is an age claim**: nothing was recorded below P12, so P7 has a 5-day margin to the described behavioural seizures but no certified state; the satellite arm and continuous video bound it.

## 1. Predictions (fixed before computing) against what came out

`PREDICTIONS_ADV390_FIXED_BEFORE_COMPUTING.md`, committed first (6b412c246). Scored:

| Prediction | Result |
|---|---|
| P-1 no printed variance for the panel (0.85) | **Hit.** Confirmed by the held notes (pSer9: one blot, ADV-325 class R; counts: plot reads; the rest unmeasured) |
| P-2 8 per cell; floor at 5 unpaired 0.0040, 4: 0.0143, 3: 0.0500 | **Hit** (0.003968, 0.014286, 0.050000); litter-matched needs 7 pairs, 8 gives 0.0039 |
| P-3 5 litters per 8 KO; 18 to 23 (null, 6.5 and 5.1 percent); about 6 at 19.5 percent | **Hit** (5; 18 and 23; 6) |
| P-4 break-even SD about 0.86 at 8 (0.8 to 0.95), about 0.64 at 5 | **Hit** (0.85, 0.64); the effect is -1.288 on the log scale with the index defined as CC1-positive over PDGFR-alpha-positive |
| P-5 three ages in the neuron-targeted line | **Hit** (P6, P12, P17), with the suppressed arm at P12 |
| P-6 null pre-seizure is an age claim, stated explicitly | **Hit** |
| P-7 cold-read gap classes prevented by glossary, one arm table, one budget table | **Partly checked**: vocabulary check done; the cold read itself not run |
| P-8 delegate reproduces everything, differences only in rounding | **Miss in one cell**: see section 2 |

## 2. Blind recompute (one delegate, sonnet, effort medium)

Delegate saw only `DELEGATE_BRIEF_BLIND_RECOMPUTE.md` (arithmetic inputs; no gene, variant or purpose beyond the numbers). Output `delegate_blind/compute.py` and `RESULT_BLIND_RECOMPUTE.md` (sha256 `d94c50c144f370a10f4a1dc52c7f340de4d572ea169a41e3c6b8b98a89abbb0a`). It reproduced **every** floor, litter count, budget total, zero-event bound and break-even table, and every d at k = 4 to 12 to three decimals. **One difference**: paired d_z at k = 3: delegate 3.309, mine 3.264. I tested both with an independent log-spaced quadrature: power at 3.264 is 0.79999 and at 3.309 is 0.8085, so mine is the 0.80 solution and the delegate's Simpson step is coarse for 2 degrees of freedom. k = 3 is not used in the brief; the brief's paired value (k = 8, 1.156) matches. Delegate cost: 31,313 tokens, 5 tool uses, about 62 seconds as reported by the harness.

## 3. What was read, and at what depth

Held notes, full text of the ADV-380 result and ADV-365 synthesis sections, ADV-381 rank-3 section, the ADV-374 classification table, the RP-054 row, the pup text at the lines on frequencies, glucose, SEM and sample size (not all 160 kB), the germline-null window note and the Repudi 2021 ingestion note (onset and oligodendrocyte-count lines). PMIDs resolved against PubMed metadata on 2026-12-03: 33914858 (Repudi 2021, Brain, DOI 10.1093/brain/awab174; abstract confirms reduced oligodendrocyte maturation in neuron-deleted mice), 34747138 (Repudi 2021, EMBO Mol Med, PMC8649866, DOI 10.15252/emmm.202114599; the source of the P17 counts, a different paper from the Brain one), 32000863 (Cheng 2020, PMC6990504, DOI 10.1186/s40478-020-0883-3). Not opened: the full texts, the Ludes-Meyers 2009 paper (frequency quoted from the pup text), the Repudi 2021 Brain neuron-line P17 to P18 counts (listed as preparation step one in the brief). The P17 counts carried (CC1-positive about 170 against 77, PDGFR-alpha-positive about 53 against 87, per field, germline null, three mice per genotype, plot reads) are approximate and are used only as a size scenario and as the counting positive control.

## 4. Proposals (ADV decides; fallback: leave as is)

1. Apply the dated correction to ADV-365 section 3, rank 3: "a pre-seizure cross-section settles whether a seizure-independent deficit exists, not one versus two blocks; one-versus-two needs a post-onset age and a seizure-suppressed arm; pre-seizure needs an age with a margin before the earliest documented onset".
2. A cold read of the new brief by one fresh delegate (the ADV-374 pattern), then a repair pass for the gaps it finds.
3. Preparation step before any animal: extract the neuron-targeted line's P17 to P18 oligodendrocyte counts and fix the CC1-positive floor (computation and reading only).
4. Forecast sheet scoring: the brief's primary test is the sheet's (animal-level permutation, Holm over four, at least 5 per arm) with pSTAT3 as the primary and pSTAT1 reported; the sheet's ABSENT is the brief's "no question PRESENT in a valid cohort" and the brief grades it finer.

## 5. Limits

All feasibility statements are UNCONFIRMED (pup surgery, tissue split, sterol limits of quantification, the antibody choices and the beta-catenin substrate, which is background knowledge, not a result of the cited papers). The equivalence margins (half the P17 effect; a standardised 1.0 for three readouts) are conventions. Suppression of spontaneous seizures in the neuron-targeted line has never been shown; the class restriction (no lithium- or valproate-class agents because both act on GSK-3) is background knowledge. No laboratory capacity was examined.

## 6. Cost

Footer, measured (session_model_census.py, 2026-12-03, read back from the transcript): this window 42 turns at the time of the census, model `claude-sonnet-5-5` on all 42, effort high on all 42, cache creation 165,841, cache read 4,140,656, output 62,254, first-turn context 32,418, peak context 176,549, no model change mid-run. Delegate: see section 2.
