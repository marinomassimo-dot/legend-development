# Missing-observation shortlist: five experiments the laboratory could take next (SCI, 2026-11-29; hypothesis level; reference genotype class only; no dose, schedule or recommendation for any agent in any person; not medical advice)

**What this page is.** The held-source questions are largely consumed. What remains are observations that no held or public source contains. This page collects them from what the campaign has already registered, removes duplicates, ranks them and gives the five a laboratory should consider first. **Nothing here is a new question**: every item below already stands in a registered list (column "Already stands in"). The added value is the ranking, the pairing of rival outcomes with the decisions they change, and the first falsifier. A laboratory takes one contrast, tests it and returns the outcome, a negative included, to this list.

**Sources:** `research_portfolio.tsv` (the 31 rows not done), the RESULT notes of ADV-298 to ADV-339, route 1 (`n2_internal_control_sci_20261128`) and route 2 (`route2_baricitinib_arms_sci_20261128`) under `brainstorm_20261116/`, the existing ordering `experiment_brief_presidio013_sci_20261116/v2_consolidated_sci_20261119/ORDERING_PAGE.md` (2026-11-19), `x1_discriminating_observations_presidio005_20261115/` and card I01 (`priority_review_it6_20261029.md`). No figure or public text was opened, so no blind reader ran; the DisMech question file was not touched. **Ranking:** (a) open decisions one measurement settles (my count from the registered lines in the table), (b) whether the rivals predict different outcomes, (c) feasibility class.

**Existing row 1 of the ordering page stays first for everything below:** deletion completeness per animal and region at protein level, and sex, litter and cage recorded per animal (its row 14). Without them none of the five can read a null as a null.

## The five

| Rank | Experiment (feasibility class) | Decisions it settles (a) | Already stands in |
|---|---|---|---|
| 1 | **One pre-seizure pup cohort, per-animal tissue panel** (needs Wwox tissue) | 5: GSK3 conditional entry (ADV-322 A); JAK or IL-1 engagement against loss of trophic support (route 2); glial-axis priority (card J01); glucose driver or accompaniment; PV loss or delayed marker | ordering rows 6, 7, 11; RP-016 DREAM line; ADV-309/310, ADV-322, route 2 |
| 2 | **Native E_GABA in juvenile slices, then acute against pre-incubated GABA-A modulator** (needs Wwox slices) | 4: etifoxine against ganaxolone (INV-10, ADV-305/308); whether a chloride lever deserves an arm; the NMDAR-block slice arms that share the preparation (ordering row 2); resume condition (i) of RP-045 | ordering row 4; ADV-305, ADV-308 |
| 3 | **Callosal multi-distance CAP with absolute early recruitment, then EM g-ratio in the same animals** (analysis only if the raw series is obtained, which is operator-reserved; otherwise needs Wwox tissue) | 3: whether conduction can be an endpoint; clemastine and dalfampridine roles; INV-06 onset-offset against propagation | RP-049; ADV-312/314; route 1 |
| 4 | **N-KO against S-KO with equal sampling, per animal** (needs Wwox tissue) | 3: neuron-intrinsic against non-neuronal contribution (RP-017); the myelin levers; which of the observation arms O1 to O5 is worth running | RP-017; x1 O0 to O5; PR3 premise |
| 5 | **PDHA1 Ser293 phosphorylation, total PDH and labelled flux, genotype by PDK inhibitor** (needs a new model: WWOX-deficient neural cells) | 2: the PDH and pyruvate need of card I01; the first WWOX-system row for DCA | card I01 closing condition (2026-10-29) |

## 1. Pre-seizure pup cohort (rank 1)

* **Question.** Before the first seizure, does the Wwox-null brain already differ from +/+ in kinase-substrate phosphorylation, JAK-STAT signalling or glial state?
* **Rival outcomes and what each changes.** *R1, a pathway difference exists before the first seizure* (a lower GSK3 pSer9 or higher substrate phosphorylation with an S9-independent substrate; raised pSTAT1 or pSTAT3 or a cytokine rise): the GSK3 and JAK arms get an engagement premise, the compounds stay candidates and the next experiment is a same-animal arm. *R2, no pathway difference before the first seizure, trophic markers lower*: the JAK and GSK3 compounds drop to symptom-level probes, the glial axis falls behind trophic support and myelin timing. This is the contrast route 2 left open: held developmental data do not separate target engagement from loss of trophic support.
* **Minimum design (my judgement; no power basis exists: held sources give no per-animal variance for these readouts).** Constitutive Wwox-null mouse and +/+ littermates, same-day sampling, P7 (before the earliest reported onset, P9), P14 and P20; at least 6 animals per genotype per age from at least 3 litters, litter as cluster; one animal, one age: each animal carries blood glucose and the seizure stage (and a provoked-seizure challenge where the age allows) and, at the end, the tissue panel (pSer9 and pTyr216 with total, an S9-independent substrate, AKT pSer473, pSTAT1 and pSTAT3, a cytokine or ligand multiplex, GFAP and Iba1); marker animals and seizure animals must not be different cohorts (they were at every age in the Cyfip2 series, ADV-165). Control: +/+ littermate, deletion completeness per animal.
* **First falsifier.** No genotype difference in any phospho-readout at P7 or P14 beyond the +/+ animal-to-animal spread.
* **Label.** DIRECT for the question (the rat series gives group-mean state markers only, route 2); TRANSFER for every readout except the rat means: the lithium and GSK3 background is wild-type developing brain (ADV-327) and the ADV-325 phosphosite census (its deciding item, per-animal pSer9 densitometry, is not printed).

## 2. Native E_GABA, then modulator timing (rank 2)

* **Question.** Is the GABA reversal potential of Wwox-null cortical neurons different from age-matched control, and is the etifoxine response fast-conductance or delayed and precursor-dependent?
* **Rival outcomes.** *Depolarised E_GABA*: chloride levers earn an arm; fast GABA-A modulators may be less useful or excitatory in these cells; ganaxolone ranks below a chloride probe. *E_GABA equal to control*: fast modulation stays the leading reading, a delay-dependent effect is the interesting one and the pre-incubation arm becomes the main test.
* **Minimum design.** Mouse neocortical slices of the same preparation as the held slice work (layer II/III, P13 to P17, Synapsin-I-Cre line and age-matched control); perforated-patch or gramicidin recording; at least 6 animals per genotype with cell numbers printed per animal (the held neocortical slice work prints 14 cells from 7 animals against 9 cells from 5 animals, and its sIPSC animal components do not sum, Breton 2021 Fig 4 legend, so per-animal counts are the first requirement). Stage two: one convulsant and one fixed burst counter, acute against pre-incubated arms of etifoxine, ganaxolone and XBD173, each with and without a neurosteroid-synthesis block, at matched free exposure (ADV-305/308 registered observation; the held sources give no exposure that can be reused here).
* **First falsifier.** E_GABA within the control animals' own spread and acute and pre-incubated responses equal.
* **Label.** DIRECT preparation; no Wwox E_GABA exists in held or public material (ordering row 4, 2026-11-19; unchanged by any RESULT note since). The compound arms are TRANSFER from other systems.

## 3. Callosal multi-distance CAP (rank 3)

* **Question.** Is a Wwox callosal latency difference an onset offset or a change in propagation speed?
* **Rival outcomes.** *Intercept shift, equal slope across at least three distances*: conduction speed is not the deficit; the myelin levers lose their conduction endpoint and the next experiment is the early-recruitment readout. *Steeper latency-against-distance slope with unchanged absolute early recruitment*: propagation is the deficit; clemastine and dalfampridine keep conduction as an endpoint. A peak-slope change with a different responding-fibre proportion is neither (SCI_CODEX dalfampridine replay, cited in the operator brief of 2026-11-28).
* **Minimum design.** Wwox-null and +/+ mice at one stated age; N1 and N2 area or amplitude, half-width, stimulus intensity and an input-output curve at three or more distances, recording site inside the callosum, from named animals; EM g-ratio by calibre and myelinated-axon density from the same animals; at least 6 animals per genotype.
* **First falsifier.** Equal slopes with matched early recruitment. The cuprizone callosum already shows the dissociation: myelinated axons 72 to 89 percent lower with the N1 velocity not significantly different at one distance (PMID 31140740), and seven counted sources show no rank agreement between structure and conduction (rho -0.32 to +0.07, ADV-312/313).
* **Label.** DIRECT is absent: no held Wwox row has a distance series or intensity (route 1, searched 2026-11-28: two PubMed queries, not exhaustive); whole-path Tc-MEP 2.44 +/- 0.37 against 1.39 +/- 0.13 ms (PMID 32000863, Fig 2c) is a different quantity. The cuprizone data are TRANSFER.

## 4. N-KO against S-KO with equal sampling (rank 4)

* **Question.** Do nestin-Cre and Synapsin-Cre deletions reproduce the same phenotype when sampled identically?
* **Rival outcomes.** *Equal phenotype per animal*: the neuron-intrinsic reading stands, the OPC-intrinsic reading loses a premise it needs (not rejected) and arms O1 to O5 wait. *N-KO worse than S-KO on a shared readout*: a non-neuronal or earlier-progenitor contribution exists and O1 to O5 become the next experiment.
* **Minimum design.** Both lines, same readouts as rank 1 at P14 and P20, same counting rule (animals per cell and cells per animal printed), at least 6 animals per genotype per line, Cre-negative littermates.
* **First falsifier.** The two lines overlapping on every shared readout. Note: the held lines are not sampled alike (death by 4 weeks is stated for the nestin line only; PR3).
* **Label.** DIRECT, Repudi 2021 (PMID 33914858) and Breton 2021 (PMID 34634460); held sampling differs between lines, so no held comparison is equal-sampled.

## 5. PDHA1 pSer293 and flux (rank 5)

* **Question.** Is PDH phosphorylation higher in WWOX-deficient neural cells, and does a PDK inhibitor change it in a genotype-dependent way?
* **Rival outcomes.** *Higher pSer293 and a genotype-by-inhibitor interaction*: the first WWOX-system row for DCA on the metabolic need, the glucose and neuropathy signals stay as tags. *No genotype difference in pSer293 or total PDH*: the PDH axis closes as an experiment and card I01's closing condition is met negatively.
* **Minimum design.** WWOX-deficient against isogenic control neural cells, three independent cultures per cell, pSer293, total PDH, activity and one labelled-flux readout, inhibitor and vehicle; a glycaemia arm only in the constitutive null (glucose about 95 against about 130 at P10 is the card's figure, not rechecked here).
* **First falsifier.** No pSer293 or total-PDH difference between genotypes.
* **Label.** TRANSFER: the support is human fibroblast precedent.

## Registered, ranked below the five

Per-animal PV fate-map count (ordering row 6); total CO2 or pH, age at draw and fasting state in P47T homozygotes (ADV-330); genotype counts at birth and at assay age (ADV-311); a deficient-tissue control for WWOX immunostaining (ADV-333/335); the dead-form arm and S540A beside S540E for eIF2B (ADV-319); S-KO lactate series (RP-023); heterozygote carrier latency (row 10); EEG or ECoG before P14 (row 11, the prerequisite of rank 1 where video-EEG is possible). Access items (row 13) stay on the operator's supply list.

## Dated correction, 2026-11-29 (same day)

The minimum of "at least 6 animals per genotype" in ranks 1, 2 and 4 fails the check in `sizing_from_printed_effect_sci_20261129/RESULT_SIZING_SCI_20261129.md`: use 8 to 12 per genotype with at least 4 cells or samples per animal, and let the first cohort estimate the animal-to-animal variance.

## What would reorder this page

A neocortical single-nucleus table of a Wwox-null background or AES poster 1.019 (5 December 2026) would move rank 4 and the per-animal EEG rows. A laboratory that already holds a slice preparation takes rank 2 before rank 1.
