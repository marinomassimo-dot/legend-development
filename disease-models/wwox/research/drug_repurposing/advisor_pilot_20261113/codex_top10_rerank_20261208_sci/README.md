# ADV-599 — SCI_CODEX queue re-ranked against the foundation bar

Research use only. Not medical advice. No dose, regimen, weight-based amount, concentration or exposure figure of any drug appears in this folder; no individual-level detail. Written 2026-12-08 by a fresh SCI window (one bounded increment, no delegate, no network, no outside contact, SCI_CODEX not touched). Prediction fixed before scoring: [`prediction.md`](prediction.md). Full scorecard: [`scorecard.tsv`](scorecard.tsv) (238 rows: the 225 numbered queue rows plus 13 extras). Scripts: [`scripts/`](scripts/).

## 0. The answer, plainly

**No candidate is near the bar.** The bar has three clauses that must all hold: (R) a robust, solid, independent WWOX-specific analysis; (P) a very promising expected positive effect on the WWOX loss-of-function phenotype; (S) no hard-to-manage side effects (lithium is the named counterexample).

- **Closest: ethosuximide** (a compound of the 2026-11-23 cycle, outside the numbered queue). It is the only compound with an intervention arm that carries a genotype comparison in a WWOX-null animal, and its paediatric safety is established. It is still far: that arm is one paper, one laboratory, a provoked seizure score in 6 null mice per arm; wild-type arms sit at the floor so the genotype-by-drug interaction would need about 180 to 320 animals per cell; the human electroclinical picture is not absence-type; the one adult case on record shows no sustained effect of a seven-drug list; and seizure control has not improved development in published children (N-15). It meets S, meets R only weakly and P only for a symptom.
- **Of the old ten, three stay in the new top ten (clemastine, lacosamide, N-acetylcysteine); seven drop out** (creatine, brivaracetam, taurine, thiamine, acetazolamide, levocarnitine, triheptanoin).
- **Sixteen compounds in the folder set carry a lithium-type safety problem** (column `C_tier = S3`, list in section 6); none is among the old ten.
- **What would separate the closest from the rest** is not another parked-compound dossier. It is a genotype-by-drug result on an endpoint where the control group is not at the floor, with the drug level measured in the same preparation and a matched non-T-type comparator (RP-047 is the standing design). Until then every compound is separated from the others only by how little we know.

## 1. How the bar was operationalised (ordinal, not a score)

Axis tiers are replaceable aids, never efficacy probabilities (roadmap, "Scientific selection").

| Axis | Content | Tiers used |
|---|---|---|
| A | Strength and independence of WWOX-specific support; weakest link named | A4 genotype-compared arm in a WWOX-deficient animal; A3 arm without genotype specificity, single clone or tool-only; A3n same-class arm went the wrong way; A2 human WWOX case/cohort listing the drug, or a WWOX-tissue datum on the drug's target with direction; A2t the same with the WWOX phenotype in the drug's mechanistic space; A2c class-tool arm only (d-APV); A1 transcript only; A1m transcript only and not reproduced; A0 none; A0n the dossier's own WWOX test failed or went the opposite way. A2c is a subdivision added after `prediction.md`; it changes none of the prediction's tests. |
| B | Expected positive effect and in which model/age (`B_class`: B-sym symptomatic circuit, B-dev myelin or developmental, B-met energy/cofactor/redox, B-neg predicted null or adverse) | `B_class` is a coarse keyword label on the queue text; every row's effect is mechanistic only unless the `B_note` of a hand-set row says otherwise |
| C | Safety in children | S3 hard to manage (boxed or irreversible harm, narrow window with mandatory levels, monitoring a child cannot cooperate with); S2 manageable with a named burden or interaction with co-prescribed antiseizure drugs; S? investigational, thin paediatric record; S1 no flag recalled |
| D | The single missing in-silico piece | hand-written for 10 rows; elsewhere "None in silico: the missing piece is a WWOX-specific measurement" (the honest answer for most rows) |
| E | What the verdict paragraph already says about reopening | extracted verbatim from the README verdict paragraph (63 rows print no "Reopen" sentence; the last sentence is shown and marked) |

**Independence rule.** GSE158681, GSE158682, GSE158684 and the organoid deposit GSE156243 are one laboratory's neuronal-deletion and organoid work (repo record: `discovery_ledger_current.md`, GEO search of 2026-10-22). They count as one origin. Of the 225 numbered dossiers, 122 cite at least one of them; 7 cite the one second-laboratory deposit held (GSE126075, differentiated H9 cells after WWOX knockdown, one library per condition); 4 cite the adult P47T deposit (GSE215425). So the roughly 110 "A1" rows are not 110 independent supports; they are one origin read 110 times.

**Ordering rule for the new top ten.** (1) Any S3 is excluded from the ten (listed in section 6). (2) Then by A tier, A4 first. (3) Within a tier, by whether the expected effect is on the disease phenotype or only on a symptom. (4) Then by safety burden. Ranks inside a tier are a convenience, not a measured difference.

## 2. Prediction check (E1 against E2; fixed in `prediction.md` before scoring)

| Quantity (scorecard.tsv) | First ten | Rest of the numbered queue (215) |
|---|---|---|
| A tier | A1 ×5, A0 ×2, A0n ×2, A2t ×1 (median A1) | A0 ×89, A0n ×2, A1 ×111, A1m ×1, A2 ×7, A2c ×4, A3n ×1 (median A1) |
| Share with any WWOX-tissue transcript or stronger | 6 of 10 | 124 of 215 |
| Any A3 or A4 (the counterexample that would break E1) | none | none (A3n probenecid is the wrong-way arm) |
| Safety S3 or S? | 0 of 10 | 40 of 215 (12 S3, 28 S?) |

**E1 (order of analysis, not promise) is supported on axis A**: the first ten are not higher than the rest, and the pre-stated counterexample is absent. On safety the first ten are all S1 or S2, which would fit a mild preference for benign-looking compounds, but zero of ten against 18.6% of the rest has a chance probability near 0.13, so it is not a finding. The ranking by promise that E2 predicts is not there. Caveat: A and C were set by one reader from verdict paragraphs; a second reader has not checked them.

## 3. New top ten, by distance to the bar

| New | Compound (old position) | A | B | C | Why it is above the next |
|---|---|---|---|---|---|
| 1 | **Ethosuximide** (cycle 2026-11-23; not numbered) | A4 | B-sym: provoked seizure score in Wwox-null mice; effect bound crosses zero under widened graphical tolerance | S2 | The only genotype-compared in-vivo arm in the literature (census row 6, `analysis/downstream_wwox_independent_rescue_census_20260921.md`); safety known in children. Above memantine because its own compound was given to a WWOX-null animal. |
| 2 | **Memantine** (cycle 2026-11-23; not numbered) | A2c | B-sym: the competitive tool d-APV eliminated spontaneous bursts in P13-P17 neuronal-null slices (PMID 34634460) | S2 | Cleanest tool arm in the field, but memantine itself was never given to a WWOX system and its own transcription-signature test failed in untreated WWOX tissue (`memantine_20261123/README.md`). Above clemastine because a measured WWOX arm exists for the mechanism. |
| 3 | **Clemastine** (old 5) | A2t | B-dev: mechanistic; the hypomyelination phenotype is measured (about 55 vs 180 myelinated callosal profiles per field at P17), a drug effect on it is not | S2 | The only candidate whose hook is the disease phenotype, not a symptom. Below memantine: no drug arm, and in Wwox-intact mice clemastine raised mature oligodendrocyte share while N1 velocity fell (`clemastine/callosal_propagation.md`). Above topiramate because its expected effect is on development. |
| 4 | **Topiramate** (32) | A2 | B-sym | S2 | One WWOX child with two roughly three-month intervals without recurrence (n = 1, confounded) and Grik1 lower in knockout inhibitory nuclei (one pool per genotype); the infant placebo-controlled trial was negative. Above levetiracetam because it carries a target-state datum as well as the case. |
| 5 | **Levetiracetam** (33) | A2 | B-sym | S2 | Listed in WOREE cohort rows with no per-drug outcome; fewer co-drug interactions than clobazam or rufinamide. |
| 6 | **Clobazam** (45) | A2 | B-sym | S2 | Same listing; sedation and tolerance; levels raised by stiripentol and cannabidiol, which these children may take. |
| 7 | **Rufinamide** (14) | A2 | B-sym | S2 | Same listing, plus Wwox S-KO pyramidal first-spike amplitude and input resistance differ from wild type, so a firing readout cannot be read as in other models. |
| 8 | **Lacosamide** (old 10) | A1 | B-sym | S2 | Target-state datum (more depolarised null pyramidal cells); a post-kainate rat crossover showed no seizure-rate difference on drug versus vehicle. |
| 9 | **Radiprodil** (216) | A2c | B-sym | S? | Class-tool arm through d-APV; RP-024 and RP-059 already design the slice comparison; paediatric safety record thin, so the S clause is unassessable. |
| 10 | **N-acetylcysteine** (old 4) | A1 | B-met | S1 | The best-supported compound with no recalled safety flag: SLC1A1, SLC7A11 and SLC1A2 RNA all lower in three bulk deposits, but that is one origin, and SLC1A2 reversed in a pooled astrocyte-enriched subset. |

Remaining S1/S2 compounds with only A1 or A0 support are not ranked; clonazepam and valproate-class compounds are tied with 5-8 on A and are held out (clonazepam: tolerance burden; valproate: S3).

## 4. Plain statement on the old ten

Closest: ethosuximide. Stays: clemastine (3), lacosamide (8), N-acetylcysteine (10). Drops: creatine (A0n, its own prespecified WWOX screen failed), brivaracetam (no experiment in WWOX tissue; the occupancy figure is a calculation on adult volunteer imaging), taurine (B-neg: net excitation at P2-P4 in a non-WWOX preparation), thiamine, acetazolamide, levocarnitine (A0n, normal acylcarnitine screens in published WWOX cases without values), triheptanoin.

## 5. The next most rigorous analysis without a laboratory, for the new top three

Feasibility of each is **UNCONFIRMED** until the source figures are opened; each states a prediction and a counterexample before any number. ADV decides whether to assign.

1. **Ethosuximide: size a spontaneous spike-wave endpoint.** Use per-animal continuous-ECoG values from PMID 42422765 (the paper that reports spike-wave discharges in Wwox-null pups; per-animal values may only be extractable from figures) to compute the number of null animals per arm needed to detect a pre-stated reduction in daily discharge count, with the over-dispersion read from the data, not assumed. Prediction: the number is smaller than the 180 to 320 per cell needed for the provoked-score interaction, because a count endpoint at P14-P21 is not at the floor. Counterexample: discharge counts are rare or zero-inflated, which makes the endpoint unusable and ends the justification for a laboratory test. Duplicate check by content: no sizing of this endpoint was found after grep of `drug_repurposing/**/*.md` for SWD or spike-wave (194 files) intersected with sizing words (8 files; only grep lines of the T-type and ADV-531 hits were read); the PTZ sizing sits in `fig7_quant_ethosuximide_lithium_sci_20261115/README.md` (2026-12-08).
2. **Memantine: kinetic prediction before the slice experiment.** Using published recombinant use-dependent-block parameters and the burst conditions of the P13-P17 slice, predict the burst-frequency reduction by a use-dependent blocker at an estimated free juvenile brain exposure and compare it with the measured d-APV elimination (the exposure estimate is computed from held sources and stays out of repo files). Prediction fixed first: the predicted reduction is at least half of the d-APV elimination. Counterexample: below half, which means the class arm does not transfer and memantine is dropped to A1. This is the question RP-024 holds open; it adds the computation that tells the slice experiment what to expect.
3. **Clemastine: a signed paired comparison from held figures.** Compare, at animal level, the Wwox-intact dissociation (more mature oligodendrocytes, lower N1 velocity) with the genotype N1 latency difference (about 0.74 ms, read from bars by this repository). Prediction: the drug-induced velocity change in the intact mouse is larger than the genotype difference and of opposite sign, so a conduction readout could not show rescue even if myelin improved. Counterexample: the intact-mouse change is smaller than the genotype difference. If `clemastine/callosal_propagation.md` already contains this comparison, there is no further in-silico step and the next piece is a measurement.

Cross-cutting, cheap, and serving ranks 4 to 8: one structured extraction of every published WWOX case with its antiseizure-drug timeline, co-medication and outcome denominators. Today the cohort rows give only lists and confounded combinations (census W2.5).

## 6. Excluded on safety (`C_tier = S3`; a drop is ADV's decision)

Lithium (narrow window with serial levels: the named counterexample), valproate, felbamate, vigabatrin, perampanel, dantrolene, deferiprone, mefloquine, fenfluramine, baricitinib, ketamine, D-cycloserine (the dossier itself notes the epilepsy contraindication), bexarotene, carbamazepine, phenytoin, BTX-A51. The hazard text per row is in column `C_hazard` and is **SCI background knowledge, not from the dossiers**; whoever acts on it checks the current labelling. Perampanel and vigabatrin are the two most clinically relevant to these children, and the first has the nearest direct hook among the excluded (a seven-drug list in the one adult case).

## 7. What the old order hid, and why the old queue did not see it

1. **The only arms in WWOX systems sit outside the numbered queue.** Ethosuximide and memantine are archived in the 2026-11-23 cycle folders; lithium and BTX-A51 have no queue number; radiprodil is 216; probenecid, whose same-class arm went the wrong way, is in the middle. The queue was ordered by which mechanism had a discriminating public-data test ready, so a compound with an existing arm did not rank higher for having one.
2. **The bar's third clause was never scored.** The word "boxed warning" appears in 8 of the 236 dossier folders; "adverse" appears mostly as efficacy denominators. Sixteen compounds with a lithium-type problem sit in the folder set unmarked.
3. **Shared origin read as many.** 122 of 225 dossiers rest their WWOX leg on the same laboratory's four deposits; 7 use the one second-laboratory deposit. Counting dossiers that cite WWOX RNA overstates independence about 17-fold (122 against 7).
4. **Which parked compounds look stronger than the first ten.** Ethosuximide and memantine (arms), topiramate, levetiracetam, clobazam and rufinamide (cohort or tissue hooks, but all symptomatic and several interaction-laden) and radiprodil (class arm, slice experiment designed). Of the first ten only clemastine has a WWOX-phenotype hook. This is stronger on axis A, **not** stronger on the bar: no parked compound clears P, because acute symptom suppression has not been shown to change development in published children.

## 8. Limits and depth (what was and was not read)

- **Depth.** Verdict paragraphs: all 238 in `continuous_compounds/README.md`, each read to about 950-1,200 characters; the longest ones (for example tideglusib, ganaxolone, fingolimod, bexicaserin, relutrigine, soticlestat, rufinamide, lacosamide, creatine, radiprodil) were cut and their tails not read. The Reopen sentences in the scorecard were extracted by script from the full paragraph. Linked evidence files opened: ethosuximide, memantine, ethosuximide severity-bounds (heads), `fig7_quant_ethosuximide_lithium_sci_20261115/README.md` lines 50-66, `clemastine/callosal_propagation.md` (head), `lithium/reviewed_delta_20261204.md`, `diranersen/README.md` (head), the intervention census (sections 2-3, W2.0, W2.5-W2.6). **For the other rows the assignment asked for the linked evidence file; it was not opened here.** Their A tier comes from the verdict paragraph plus a text search of the dossier's top-level `.md` files for the six deposit identifiers; the 41 `reviewed_delta` notes were counted but not read.
- **Axis C is not in the dossiers**; it is SCI's recollection of general pharmacology and may contain errors. S1 means only that no flag was recalled.
- **PMIDs and numbers are carried from the dossiers and census**, labelled by file; none was re-opened on PubMed in this window, so they are not verified against the papers here. The ethosuximide figures are Fig 7b of PMID 32000863 (null mice, 6 per arm), as printed in the repository's own extractions.
- **Counts of 'A' tiers beyond the 20 hand-set rows are rule-based** (deposit cited yes/no) and can misread a dossier whose own test went against the target.
- The scorecard has **not been blind-verified**; ADV-469 already found coverage, not extraction, the weak point of Codex dossiers.
- Frozen RP-045 and the sealed ADV-174/175 material were not touched; no mandate bound; no spend.
- A safeguard or classifier stop did not occur in this window.

## 9. Files

In this folder: [`prediction.md`](prediction.md) (written before scoring) and [`scorecard.tsv`](scorecard.tsv). Scripts in [`scripts/`](scripts/): `build_base.py` parses the queue table, `build_table.py` maps rows to dossier folders and verdict paragraphs, `make_scorecard.py` applies the explicit overrides and writes the scorecard. Run the three in that order from the repository root with `python3 -I`, each with the paths its header states; the intermediate JSON files are not kept in the repository.

---

**Dated corrections, ADV 2026-12-08 (history above is not edited; each line cites its source and says how far it was checked).**

1. Ethosuximide has TWO published human case rows, not one (ADV-602, `case_treatment_adv602_20261208_sci/RESULT.md`: PMID 36779245 Table 2 Patient 6 was missed by section 0 of this README and by the census W2.5). One reader, not yet re-opened by ADV. The human record still gives no per-drug outcome for it.
2. Topiramate case: only one of the two three-month intervals was on topiramate (ADV-602, one reader).
3. Under this README's own A2 rule, cannabidiol, lacosamide, lamotrigine, zonisamide, oxcarbazepine and brivaracetam are under-tiered (ADV-602). The ranking is therefore provisional until a combined re-tier after ADV-600b (blind scoring) and ADV-601 (ethosuximide sizing).
4. Variance source (ADV-600 window, `blind_scoring_adv600_20261208_sci/interaction_n_check.py`, one reader, recomputation by ADV-601 pending): the 180-320 animals per cell took its wild-type variance from the lithium experiment (Fig 7d); with the ethosuximide experiment's own wild-type arm (Fig 7b) the same calculation gives 95-141.

5. **PMID 42422765 is not a spike-wave paper (ADV, 2026-12-08, from the PubMed record, abstract depth).** It is Obeid et al. 2026, Mol Ther Adv, "Neuron-specific WWOX gene therapy produces dose-dependent, durable rescue" (AAV9-hSynI-WWOX in the severe Wwox-null mouse; Aqeilan laboratory with Mahzi Therapeutics co-authors; survival, growth, behaviour, myelination; "early neuronal hyperexcitability was suppressed following treatment"). The statement above that it "reports spike-wave discharges in Wwox-null pups" and the ADV-601 plan to size an ethosuximide spontaneous-endpoint from its per-animal ECoG rest on a premise ADV carried from section 0 without opening the record; it is withdrawn. Whether the paper holds per-animal ECoG of any kind is unknown. ADV-601 is closed (two windows stopped at step 1, 2 of 2; no analysis done); the sizing bracket of ADV-603 (about 100-320 pups per cell, Fig 7b/7d of PMID 32000863) stands.

6. **Retraction of item 5 (ADV, 2026-12-08, after ADV-606; checked by ADV in the held full text).** Item 5 withdrew the statement that PMID 42422765 reports spike-wave discharges in Wwox-null pups, on the strength of its PubMed abstract alone. That was wrong: the held PMC XML (`files/deepening_downloads/clonazepam_20261128/PMC13343157.oa.xml`) has 15 matches for spike-wave / SWD, with the per-pup analysis in Fig 7D-E, and the 2026-11-20 SWD note had already sized it. An abstract that does not mention a finding does not show that the paper lacks it. The original statement stands; the identity of the paper (Obeid 2026, AAV9-hSynI-WWOX) stands as an additional fact.
