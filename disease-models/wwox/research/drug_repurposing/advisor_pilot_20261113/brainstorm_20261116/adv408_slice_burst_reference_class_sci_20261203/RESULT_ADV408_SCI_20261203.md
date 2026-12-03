# ADV-408 result: a literature reference class for slice-burst outcomes under AMPAR and NMDAR block, and what it says about the 0.6 / 0.3 / 0.1 prior of the AMPAR arm (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Rodent slice pharmacology at receptor-class level; no individual-level detail; **no dose, concentration, regimen or exposure figure of any compound appears in this folder** (blocks are named by receptor class; compound abbreviations occur only in the query strings of the scripts). No outside contact, no spend, no mandate bound, `mandate_watch` not touched. SCI_CODEX not contacted, no Codex file opened. RP-045 and the sealed ADV-174/ADV-175 material untouched. No external report was involved, so no report hash applies. Rule, mapping, queries and predictions fixed before any search: `PREDICTIONS_ADV408_FIXED_BEFORE_ANY_SEARCH.md` (commit 9b95ee234fb30383317ac4f546f8275625b0365c).

## Decision first
1. **The reference class exists and is thin where it matters.** 41 counted study cells from 28 papers (13 cells from 9 papers in the strict age tier T1, P7 to P21); 27 cells come from papers published before 2000. Depth: 40 abstract, 1 body. Block verification: none (all 41 are class-standard use, `U`; the ADV-382 prior is conditional on a *verified* near-complete block). Table: `TABLE_ADV408_CODED_ROWS.tsv`; counts: `receipts/compute_counts.output.txt`.
2. **Genetic models: n = 0.** No paper in any route reports a codable spontaneous burst outcome under AMPAR or NMDAR block in a genetic slice model of this age (four genetic-model records surfaced and none states a burst outcome under block; see exclusion log). The stratum closest to the target is empty; the programme's own index preparation (Breton 2021, PMID 34634460: NMDAR block abolished the bursts) is listed and **not counted** (circular).
3. **AMPAR block, acute pharmacological or ionic models (stratum A, n = 14): reduction or abolition 13 of 14 = 0.929 (exact 95% interval 0.661 to 0.998) under M1; abolition alone 10 of 14 = 0.714 (0.419 to 0.916) under M2; persistence 1 of 14; rise 0 of 14.** Split by model: A-other (4-aminopyridine, GABA-A block, penicillin, picrotoxin, muscarinic agonist, high potassium), n = 13: 13 of 13 reduction or abolition (0.753 to 1.000); A-LowMg (low or zero magnesium), **n = 1, and that one row is the persistence**. Other strata: O (injury, culture, developmental), n = 3, 3 of 3 abolished; BOTH (combined block), n = 5 papers, 5 of 5 reduction or abolition, 4 abolished.
4. **NMDAR block, stratum A, n = 14: reduction or abolition 7 of 14 = 0.500 (0.230 to 0.770); persistence 7 of 14; rise 0.** A-other n = 12: 5 of 12 (0.152 to 0.723); A-LowMg n = 2: 2 of 2 (0.158 to 1.000). The pattern is a mirror: in the AMPAR-led models AMPAR block reduces nearly always and NMDAR block half of the time; in the two low-magnesium rows with a block, NMDAR block reduced both and the one AMPAR block did not. That is the direction E2 (the model's own driver) predicts, **at counts too small to score it** (the pre-declared minimum of 4 per sub-cell is not reached).
5. **Against the prior 0.6 / 0.3 / 0.1.** Applying the pre-declared rule (section 4 of the predictions: stratum G if n of at least 5, else A-LowMg if n of at least 5, else A) lands on stratum A, the least similar to the target. Shrunk at n0 = 10: reduction-or-abolition 0.792, persistence 0.167, rise 0.042 (n0 = 5: 0.842, 0.132, 0.026). By the written rule (0.72 or above) that would move the reduction share up by 0.1. **My recommendation: do not apply the rule's mechanical result to the Wwox slice.** The fallback fired because both nearer strata are empty, not because the class speaks to them; the class is an AMPAR-led population (4-aminopyridine and GABA-A block make the burst fast-AMPAR-dependent by construction) and says nothing reliable about a spontaneous, NMDAR-dependent burst at near-physiological magnesium, where the only available class rows (n = 1 for AMPAR) and the nearest precedent (Digby 2017, an evoked Up state, not counted under I3) both point to persistence. ADV decides; my reading is: keep 0.6 / 0.3 / 0.1 as a judgement for the genetic slice, and state that an AMPAR-led-model prior from this class would be about 0.9 / 0.1 / 0.0 (n = 13, abstract depth, unverified blocks).
6. **What the class changes for ADV-382 and ADV-396.** (a) The decisive reading, persistence under a *verified* block, stays decisive: the class contains no verified block, so persistence in the class is not a calibrated rate and a reduction in the class is not a verified-block result. (b) The weight of the nearest precedent is "one of two low-regime data points against 13 AMPAR-led rows": it is not an outlier within its own regime; its regime is nearly empty in the class. (c) The most informative single row the class could still gain is a low-magnesium or genetic slice with a measured AMPAR residual; that is the laboratory experiment, not another literature pass.
7. **Opposite-direction cases, included deliberately.** AMPAR block that did not stop bursts (counted): R31, low-magnesium seizure-like events, rat P9 to P13, hippocampal CA3, "did not block" (PMID 16490284). One more, named and **not counted** (I3): a caesium-induced epileptiform field potential in CA1, independent of NMDA and non-NMDA receptors, rat, 1 to 3 weeks, evoked single potential (PMID 16725129). NMDAR block unchanged: 7 counted cells (R03, R09, R11, R26, R34, R38, R40), mostly in AMPAR-led models. **A block that increased bursts: none found in any row or any route** (Q7 was designed to find it).
8. **Blind recompute** by one delegate (sonnet, medium) from `INPUT_TABLE.tsv` and the rules only: see section 6.

## 1. Routes, each once (route log in `receipts/route_log.txt`; honest client string, no contact details)
| Route | What | Result |
|---|---|---|
| R1 | Europe PMC REST, eight pre-declared queries Q1 to Q8 (abstract-level, one page of up to 100) | hit counts 65, 89, 6, 24, 55, 34, 17, 20 (all fetched; regex screen kept 65, 89, 6, 10, 55, 34, 17, 17); union 134 records; HTTP 200 on all |
| R1 addendum A1 | Q9 (genetic, wider), **post hoc**, written after Q3 returned 6 records and before any genetic row was read | 5 records, 4 screened; no codable row |
| R2 | PubMed connector, three queries | 0, 1 (already in table), 0 records; **0 new eligible rows** |
| R3 | Europe PMC citation lists of Digby 2017 (27838344) and Breton 2021 (34634460) | 9 and 8 citing records; titles only; none a slice-burst receptor-block study |
| R4 | Europe PMC full text of four candidates | PMC5397469 HTTP 200 (read); PMC9744639 and PMC4758894 **HTTP 500, not open access, route ended, not retried**; the fourth (PMC2184932) was not requested after the two failures |

No challenge page. Two non-200 answers (R4). A triage step was added after Q1 to Q8 returned (deviation, labelled): records whose title or abstract carries no age or immaturity token cannot reach I2 at abstract depth and were set aside (30 of 134; list in `receipts/no_age_token_records.txt`); 104 were read at title and abstract level. Predictions note: the identifier I guessed for Breton 2021 before the search (34187982) was wrong; it resolves to **34634460**.

## 2. Table (outcome counts by block class and stratum; M1 = abolished plus reduced; exact intervals)
| Block | Stratum | n | abolished | reduced | unchanged | increased | M1 k/n (95% interval) | M2 k/n (95% interval) |
|---|---|---|---|---|---|---|---|---|
| AMPAR | G | 0 | | | | | not informative | |
| AMPAR | A | 14 | 10 | 3 | 1 | 0 | 13/14 = 0.929 (0.661, 0.998) | 10/14 = 0.714 (0.419, 0.916) |
| AMPAR | A-LowMg | 1 | 0 | 0 | 1 | 0 | not informative | |
| AMPAR | A-other | 13 | 10 | 3 | 0 | 0 | 13/13 (0.753, 1.000) | 10/13 = 0.769 (0.462, 0.950) |
| AMPAR | O | 3 | 3 | 0 | 0 | 0 | not informative (n below 5) | |
| NMDAR | G | 0 | | | | | not informative | |
| NMDAR | A | 14 | 1 | 6 | 7 | 0 | 7/14 = 0.500 (0.230, 0.770) | 1/14 = 0.071 (0.002, 0.339) |
| NMDAR | A-LowMg | 2 | 1 | 1 | 0 | 0 | not informative | |
| NMDAR | A-other | 12 | 0 | 5 | 7 | 0 | 5/12 = 0.417 (0.152, 0.723) | 0/12 (0.000, 0.265) |
| NMDAR | O | 5 | 1 | 4 | 0 | 0 | 5/5 (0.478, 1.000) | 1/5 (0.005, 0.716) |
| BOTH | A | 4 | 3 | 1 | 0 | 0 | not informative (n below 5) | |

Strata are not exchangeable and are not pooled: G (genetic) is empty; A is acute pharmacological or ionic; O is injury, culture or developmental bursting. Species: rat in 39 of 41 counted cells; mouse 3 cells from one paper (somatosensory cortex, P8 to P16); rat and guinea pig in one lesion paper. Replicate unit: one study cell = one (paper, stratum, block class); within a paper regions and ages are merged by modal outcome (tie = reduced). Sensitivities: tier T1 only, AMPAR A n = 4 (3 of 4 reduction or abolition, 2 of 4 abolished) and NMDAR A n = 5 (3 of 5; 0 of 5 abolished); one count per paper, AMPAR n = 17 (16 of 17, 0.941, 0.713 to 0.999), NMDAR n = 18 (12 of 18, 0.667, 0.410 to 0.867); collapsing the five 4-aminopyridine juvenile CA3 rows (one laboratory family, F1) to one, AMPAR A n = 10: 9 of 10 (0.555 to 0.997); adding prevention-design and unresolved-stratum rows (counted = S), AMPAR n = 18: 17 of 18, NMDAR n = 22: 15 of 22 (0.682, 0.451 to 0.861). None of these moves a category by enough to change the reading.

## 3. The two explanations
- **E1 (report bias): not testable.** The AMPAR stratum A has 14 abstract rows and 0 body rows; the NMDAR split is 13 abstract against 1 body. The pre-declared minimum of 4 per depth is not reached. The direction is consistent with E1 (abstracts report successful blocks), and nothing here can show it.
- **E2 (the model's driver): direction supported, count insufficient.** A-LowMg AMPAR n = 1 (persistence) against A-other 13 of 13 (reduction or abolition); NMDAR the mirror (A-LowMg 2 of 2, A-other 5 of 12). The counterexample (A-LowMg share at or above A-other) is not met, at n of 1 and 2. This is where the class would have to grow.

## 4. Prediction scoring (failures first)
| # | Prediction | Outcome |
|---|---|---|
| 3 | AMPAR A: `unchanged` at least 2 (0.80) | **Not met:** 1 |
| 2a | AMPAR A M1 share 0.70 to 0.90 (0.60) | **Not met:** 0.929 (above the band) |
| 2b | its interval contains 0.6 (0.65) | **Not met:** 0.661 to 0.998 |
| 2c | AMPAR A M2 share 0.35 to 0.65 (0.60) | **Not met:** 0.714 |
| 4 | NMDAR A M1 share 0.55 to 0.85 (0.60) | **Not met:** 0.500 (slightly below); the unchanged share is above AMPAR's (7/14 against 1/14), the undirected sub-prediction |
| 1c | T1 alone reaches n of at least 10 for AMPAR in A (0.55) | **Not met:** 4 |
| 12b | a block that increased bursts is found (0.35) | **Not met:** none |
| 6, 7 | E2 and E1 observables when both sub-cells reach 4 | **Unscored:** sub-cells too small |
| 1a,b,d | AMPAR A n at least 10 (0.85); G (0.07); NMDAR A (0.80); NMDAR G (0.30) | Met (14; 0; 14; 0) |
| 2d | AMPAR A point share at or above 0.6 (0.80) | Met (0.929) |
| 5 | G at most 4 codable cells (0.85) | Met (0) |
| 8 | at most 3 rows with a verified block (0.80) | Met (0) |
| 9 | shrunk prior moves the reduction share by 0.05 or more; rise below 0.05 | Met (0.792 and 0.042 at n0 = 10) |
| 10 | a refusal or challenge occurs (0.15) | Met in the broad sense: two HTTP 500 answers on non-open full texts; no challenge page |
| 12a | an AMPAR opposite-direction case in T1 (0.70) | Met (R31) |
| 11 | the blind recompute reproduces every n, k and interval (0.85) | see section 6 |

## 5. Exclusion log (what was read and left out, with the rule)
Outside the age window or not a slice (I1, I2): 10322051 (GDPs, P1 to P6), 10971618 (intact limbic preparation, P0); human tissue (7905030); adult tissue (8740210, 22428538). Not a burst outcome (I3): 8102481 (spreading depression), 8410177 (non-synaptic), 9310412 (propagation velocity), 11731554, 11600686 and 15530891 (oscillations or evoked responses), 16725129 (single evoked potential, listed as R46 to R47, not counted), 18497363 and 20067512 (no block outcome stated). Design not an established-burst block (I4 and I5): chronic-block culture papers 11595029, 15581710, 16836981, 18722467 and 17714191; prevention rows kept as sensitivity (R42 to R44). Abstract does not state the outcome (I5): the AMPAR arm of 1687473 (truncated), 10575254, 10191304, 9051587, 32717394 ("strongly affected", direction not stated), 32577763 and 36054371 (subtype-selective, GluN2C), 29335819 (subtype; broad block reduced events, stratum not codable, kept as sensitivity R45). Genetic-model records (check, none codable): 15013053 (GABA-B1 knockout: burst models compared by genotype, block outcomes not stated), 11683898 (Otx1 knockout: late evoked potentials suppressed by NMDAR block, not AMPAR block; polysynaptic potentials, not bursts), 22875939 (stargazer, thalamic slices), 30256804 (Rett model, regenerative release, not a block outcome). No age token in title or abstract: 30 records (list in receipts).

## 6. Blind recompute
One delegate (`legend-delegate`, dispatched as sonnet, effort medium), one run, given only `delegate_blind/DELEGATE_BRIEF_BLIND_RECOMPUTE.md` and `INPUT_TABLE.tsv` (the coded table without notes, models, titles or any result). **It reproduced every n, k and interval of tables 1 to 6 and the shrunk prior of table 7** (spot-checked against `receipts/compute_counts.output.txt`: AMPAR A 13/14 and 10/14 with 0.661 to 0.998 and 0.419 to 0.916; NMDAR A 7/14, 0.230 to 0.770; A-other 5/12, 0.152 to 0.723; F1 collapse 9/10 and 6/10; paper level 16/17, 12/18, 5/5; sensitivity 17/18 and 15/22; shrunk 0.792 and 0.842 for A, 0.826 and 0.889 for A-other; BOTH A 4/4 with 0.398 to 1.000; T1 3/4 and 3/5). It confirmed the unit is unique on (pmid, stratum, block) and added only presentation assumptions (BOTH reported; empty cells n/a; the collapsed F1 row stays in A-other). No step of the brief was ambiguous in a way that changed a number. Prediction 11 **met**. Output kept as delivered in `delegate_blind/`. The delegate checks arithmetic from the table, not the coding of the 41 cells from the abstracts: that coding is mine, unverified by a second reader.

## 7. Limits
Forty of 41 cells are abstract depth, and 27 of 41 date from before 2000; the classical burst-pharmacology literature is adult tissue and was excluded by the age rule, so the window leaves a small, heterogeneous sample. Every block is unverified, so "unchanged" may be an incomplete block and "abolished" says nothing about a graded residual. The age of recording is not stated in the abstract for six cells (tier T2 by the stated rule). The class counts reports of outcomes, and published studies favour effective blocks (E1 cannot be tested here). The 4-aminopyridine juvenile CA3 cluster is one laboratory family (five AMPAR cells; collapsed in the sensitivity). Pooled sentences (R19 to R20, R23 to R25, R29) give one outcome for several agents. No figure or Results section was read for 40 cells. The Digby 2017 precedent is not a class member (I3). The T1 stratum is a handful of rows. The class cannot say what the AMPAR arm does in a genetic slice at near-physiological magnesium, and was never going to; it calibrates the prior for the models that dominate the literature.

## 8. DEFAULTS_TAKEN and STOP_LOG
- Condition: abstract does not separate agents (pooled sentence). Default: one row per block class carrying the pooled outcome, tie rule `reduced`, flagged in the note. Safe: counted once, and the paper-level sensitivity moves nothing.
- Condition: full text not open (two HTTP 500). Default: abstract depth; route ended, not retried.
- Condition: the genetic stratum is empty. Default: report n = 0, apply the pre-declared fallback rule and state that it fires on the least similar stratum; recommend ADV not apply it mechanically (decision left to ADV).
- STOP_LOG: no reserved act; two R4 non-200 answers ended those routes; no refusal, no challenge page.

## 9. Cost and delegate
This window (`session_model_census.py --json --dir <own project folder>`, read before landing; the transcript is identified as the most recently written one in the folder, so a parallel window could in principle be mistaken for it): 69 turns, model `claude-sonnet-5-5` on all 69, effort read back `high`, no model change, first-turn context 32,246, peak context 180,358 (below the 250k checkpoint line), mean context 122,053, cache creation 169,650, cache read 8,251,915, output 60,487 tokens. One delegate (blind recompute, `legend-delegate`, sonnet, effort medium as dispatched, not read back): 39,814 subagent tokens, 8 tool uses, about 64 s, not included above. No paid service; no spend.

## Files
`PREDICTIONS_ADV408_FIXED_BEFORE_ANY_SEARCH.md`, `TABLE_ADV408_CODED_ROWS.tsv`, `RESULT_ADV408_SCI_20261203.md` (this file), `epmc_route.py` (in the scripts folder), `receipts/` (`compute_counts.py`, `.output.txt`, `route_log.tsv`, query survivor lists, citation lists, `no_age_token_records.txt`), `delegate_blind/` (brief, input table, delegate output as delivered). Third-party raw files are not copied; abstracts were read through public APIs and are not reproduced.
