# ADV-603: claim-level audit of the evidence behind three ADV-599 rows and three corrections

Research use only. Not medical advice. No dose, regimen, weight-based amount, concentration or exposure figure of any drug appears in this folder; no individual-level detail (published case columns are cited only by the paper's own numbering). Written 2026-12-08 by one fresh SCI window (no delegate, no network beyond the held files, no outside contact, no spend, SCI_CODEX not touched, no mandate bound). No safeguard or classifier stop occurred in this window. Prediction fixed before any source was re-opened: [`prediction.md`](prediction.md).

Depth, stated once: every row below was re-opened in the **held full text** (JATS XML or the operator-supplied text of the paper) and, for Fig 7b, on the **publisher PNG** of the figure, read by eye in this window. This is a targeted read of the bearing passages, tables and panels, **not a complete read, and no `FULLTEXT_READ_RECEIPT` was written**. Not seen: the supplements of PMID 32000863 beyond the methods PDF (its strain diagram was read; no seizure section found), and per-animal data of any paper (none is published).

Cost, measured (`session_model_census.py --json`, this window, before this line was written): 48 turns, model claude-sonnet-5-5, effort high, no delegate; peak context 167,832 tokens; cache read 4,898,469; output 49,309.

## 0. The answer, plainly

**Ethosuximide is still the closest compound to the foundation bar, but only in the relative sense, and its A tier falls from A4 to A3; nothing in the audit brings any compound near the bar.**

1. Ethosuximide's A4 rests on an arm that is **present in all three genotypes but never tested for genotype specificity**: the authors mark "not significant" in wild type and heterozygote and significant in the null, which is not a test of a difference between genotypes. ADV-599's own tier text says A3 is the "arm without genotype specificity". Three descriptive details in the row are **not printed in the paper**: the age of the pups (the row says P14-P20), which of the two knockout strains the seizure experiment used, and a human EEG "not absence-type" (the cited paper tests only the Lennox-Gastaut hallmark). One independent origin, unchanged.
2. Memantine (A2c) and clemastine (A2t) **reproduce** at their cited panels; neither changes tier. For clemastine the row **omits the larger adverse datum** in the cited second paper (see 2.3), which bears on axis B, not on A.
3. The three ADV-602 corrections **reproduce at source**; the A2 rule, read literally, under-tiers **eleven** compounds, not six (seven if the four already excluded on safety are set aside).
4. The ADV-600 variance finding **reproduces as arithmetic and fails as a replacement**: its "own arm" number (95-141) uses the one wild-type arm of Fig 7b of which only 37 of 60 minutes could be read; the fully-read treated wild-type arm of the same experiment gives 150-211. The honest range is a **bracket 95 to 318 animals per cell that rests on an assumed within-animal correlation**, not a corrected point. The conclusion that the held design cannot establish genotype specificity stands in every case.

**Where the evidence does not reach the bar (operator correction of 2026-12-08).** (R) robust, solid, independent: **no.** One laboratory, one experiment, 6 null pups per arm, a provoked score, a statistics line ("one-way ANOVA among groups") whose input is not stated, nothing replicated. (P) very promising expected positive effect: **no,** a provoked seizure score in an acute pharmacology assay says nothing about development, and the human record gives no per-drug outcome (ADV-602). (S) no hard-to-manage side effects: **not assessed here** (the brief excludes safety scoring); the ADV-599 S2 label is carried, not re-opened. **No laboratory contact is supported by this audit.**

## 1. Independent origins (same laboratory or lineage counts once)

| Row | Evidence leg | Laboratory / lineage | Independent origins |
|---|---|---|---|
| Ethosuximide | PMID 32000863 Fig 7b | Hsu laboratory, National Cheng Kung University, Taiwan (own knockout lines WD1, WD234) | 1 |
| Memantine (class arm d-APV) | PMID 34634460 Fig 3 | Carlen laboratory, Toronto, **with the Aqeilan laboratory as co-authors and as the source of the Synapsin-Cre Wwox line** (authors and Methods) | 1, and the **same lineage as the clemastine hook** |
| Clemastine (WWOX phenotype) | PMID 33914858 Fig 5 (Brain); the same laboratory's EMBO Mol Med paper (PMID 34747138) shows the same panels in a germline null | Aqeilan laboratory, Jerusalem | 1 |
| Clemastine (drug effect, intact mouse) | PMID 35372341 | Basque Country laboratory; **no WWOX animal** | 1, outside the WWOX lineage |

Across the three rows the WWOX-system evidence has **two independent lineages** (NCKU for ethosuximide; Aqeilan lineage for memantine and clemastine). No row has a second laboratory confirming its own leg.

## 2. The three rows, statement by statement

Labels: REPRODUCED = found as stated at the cited source; PARTLY = found with a qualifier that changes how it reads; NO = not found as stated (with "not found after: strings, corpus, date" where it is an absence). Replicate unit and species stand beside each number. Strings for every absence: PMC JATS XML of PMID 32000863 (held `PMID32000863_Cheng2020_PMC_r2.xml`), 2026-12-08.

### 2.1 Ethosuximide (scorecard A4, A_origins 1)

| # | Statement in the A_basis / B_note | Source read | Reproduced | Unit, species, number |
|---|---|---|---|---|
| E1 | The only genotype-compared intervention arm in a WWOX-null animal (census row 6) | PMID 32000863 Fig 7b panel, legend, Results paragraph | **PARTLY** | The drug was given in all three genotypes (+/+, +/-, -/-). The paper compares each genotype's PTZ arm with its PTZ+drug arm only (marks: n.s. in +/+ and +/-, *** in -/-). **No genotype-by-drug test is reported**; the Results sentence says only that the drug "had no effects" in +/+ and +/- "treated with a low dose of PTZ" (the legend prints one PTZ dose for the panel; the doses are not reproduced here). |
| E2 | Provoked seizure score; 6 null mice per arm | Fig 7b panel text | **REPRODUCED** | Unit = mouse; Racine stage per minute for 60 min (stage 0 to 6), mean ± SEM. N as printed in the panel: -/- control 4, PTZ 6, PTZ+drug 6; +/+ 4, 20, 16; +/- 5, 18, 12. **The caption prints no N**; the Ns exist only inside the image. |
| E3 | "Two targeting strains, one paper" | Methods; Results; supplementary methods | **PARTLY** | The paper made two knockout strains (exon 1, "WD1"; exons 2/3/4, "WD234"). **Not found after: "WD1", "WD234", "strain" in the Fig 7 legend, the seizure Methods paragraph and the seizure Results paragraph**: the strain used in Fig 7 is not stated. The census row 6 and the scorecard carry "two strains" into the seizure result without a source for it. |
| E4 | Pups P14-P20 | Methods, Results, legend | **NO** | **Not found after: "postnatal", "P1x", "pups", "days old", "weeks" in the seizure passages.** The paper states spontaneous seizures after postnatal day 12 and Western blots at day 14 and day 20; the age at the PTZ test is not printed. Nulls die within a month (the paper), so the test was in young animals, but the row's range is not a source statement. |
| E5 | Wild-type arms "at the floor" | Fig 7b read on the PNG | **PARTLY** | The +/+ PTZ curve peaks near stage 1.3 in the first 20 minutes and is near 0.25 later; the authors mark control against PTZ *** in +/+. Low, not zero. The null PTZ curve reaches about 2 to 3. |
| E6 | Effect restricted to the null | Same | **NOT TESTABLE** from the figure | A proportional reduction in +/+ would sit inside the SEM bars (held quantification, 2026-11-15, one reader: undecidable). Lithium, in the same figure, shows the same drug-arm pattern in all three genotypes (marks **** in each). |
| E7 | No blinding, randomisation or sex information | PMC XML | **Absence** | **Not found after: "blind", "random", "sex", "male", "female" in PMC XML of PMID 32000863, 2026-12-08.** Statistics line: "one-way analysis of variance ... among groups"; no post hoc test or input named. |
| E8 | "Human WWOX-DEE EEG is not absence-type" (A_basis; census W2.4) | PMID 36779245 Discussion and Table 2 | **PARTLY** | What the paper says: the 13 patients did not show the Lennox-Gastaut hallmark (slow spike-wave below 2.5 Hz). **Not found after: "absence", "spike-wave" 3 Hz in the text of PMID 36779245.** Table 2 lists no seizure type called absence; ictal EEG is "ND" for 7 of 13 columns. Eyelid myoclonia is listed for three columns (the paper's own abbreviation EM). Absence was neither tested nor excluded; the sentence reads as an inference from the census. |
| E9 | "The one adult case on record, seven drugs" | PMID 39507621 and PMID 36779245 Table 2 | **PARTLY (ADV-602 correction reproduced, see 3.1)** | Two case rows name the drug. |

**Count of independent origins for ethosuximide's A leg: 1.** Replicate unit and species: mouse pups, 6 per null arm; a single experiment.

**Prediction check.** Predicted: reproduced as an arm, not as genotype-specific. Held. Not predicted: that age and strain are unprinted for this experiment.

**New A tier: A3** (arm in a WWOX-null animal, no genotype specificity shown), with the qualifier "arm present in all three genotypes; no interaction test; one laboratory". A reader who keeps the literal wording "genotype-compared arm" may keep A4, but then the tier loses its distinction from A3 and the lithium arm of the same figure would deserve the same label.

### 2.2 Memantine (scorecard A2c, A_origins 1)

| # | Statement | Source read | Reproduced | Unit, species, number |
|---|---|---|---|---|
| M1 | d-APV eliminated spontaneous bursts in neuron-specific Wwox knockout neocortical slices, P13-P17 | PMID 34634460 Results 2.3 and Fig 3 legend | **REPRODUCED** | Mouse, Synapsin-Cre Wwox knockout, ex vivo LFP, superficial neocortex. Fig 3 legend: **51 bursts, 5 slices, 3 animals**; recovery on washout stated. The text says "eliminated"; **no per-slice count (for example 5 of 5) is printed.** The statistics in the legend are on bursts (Bonferroni-corrected unpaired t-tests), so the independent unit is **3 animals**. |
| M2 | The age window is "late-stage" | Discussion | **REPRODUCED** | Recordings at P13-P17; the paper itself says the window "may mimic a late-stage disorder". |
| M3 | Bursts are NMDAR-dependent | Results; Fig 3 | **PARTLY** | The paper calls d-APV "a glutamatergic blocker" and concludes NMDAR dependence from this and from voltage-clamp reversal; "competitive, pan-subunit" is background pharmacology in the scorecard, not a statement of the paper. |
| M4 | Bursts occur in the knockout, not in controls | Results 2.1 | **REPRODUCED** | Spontaneous bursting in **36 of 42 slices (24 knockout mice)**, 0 of 11 slices (7 wild type), **4 of 23 slices (14 heterozygotes)**. The heterozygote 4 of 23 is not in the scorecard row. |
| M5 | Memantine itself was never given to a WWOX system | PMID 34634460 (above) and ADV-602 | **REPRODUCED** | **Not found after: "memantine" in the methods and results of PMID 34634460 (only d-APV, carbenoxolone and a pannexin blocker were applied).** ADV-602: zero human case rows. |
| M6 | Its own activity-signature test failed in untreated WWOX tissue | `memantine_20261123/README.md` | **NOT RE-OPENED** | A re-analysis of held GEO deposits; not an A-tier maker and not re-run here. |

**Independent origins: 1** (Toronto recordings on the Aqeilan line, Aqeilan a co-author). **A2c stands.** Memantine's leg is a **class tool arm**, not a memantine arm.

### 2.3 Clemastine (scorecard A2t, A_origins 1)

| # | Statement | Source read | Reproduced | Unit, species, number |
|---|---|---|---|---|
| C1 | About 55 vs 180 myelinated profiles per callosal field at P17 | PMID 33914858 Results (myelination) and Fig 5B legend | **REPRODUCED, with an internal inconsistency in the paper** | Mouse, neuronal Wwox knockout vs control, **n = 3 mice per group**; text: control 180 ± 40, knockout 55 ± 35 myelinated axons per field of view in corpus callosum (± not defined in the passage); the same paragraph says the reduction is "3.5-4-fold" (180/55 = 3.3), and the Fig 5B legend gives axon totals (2,500 and 1,200) not fields. The number of fields is not stated in the passages read. |
| C2 | Higher g-ratio in the knockout | Same, Fig 5C | **REPRODUCED** | Mouse, n = 3 per genotype; Methods: 600 axons (100 per mouse), the legend states n = 300 per genotype for the optic nerve: **two different n for the same measurement.** |
| C3 | N1 callosal latency longer by about 0.74 ms | Fig 5D legend and Results | **NOT TESTABLE from the text** (a bar reading by this repository) | Slices from mouse: **8 slices from 5 control and 8 slices from 6 knockout mice**, one electrode distance, P13-17. The paper prints a P value for N1 (Wilcoxon, P = 0.0104) and **no millisecond value: not found after "ms", "millisec" in the held text of PMID 33914858, 2026-12-08.** The 0.74 ms was not re-read from the bars in this window. |
| C4 | No clemastine arm in any WWOX system | ADV-602 (zero case rows); PMID 33914858 | **REPRODUCED** | The paper has no drug arm. |
| C5 | In Wwox-intact mice, clemastine raised the mature oligodendrocyte share while N1 velocity fell | PMID 35372341 Results, Fig 2 | **REPRODUCED, and incomplete** | Mouse C57BL/6, wild type, **n = 10 to 12 mice per group**, exposure P5-P20, recording P21; N1 conduction velocity slower (P < 0.01). **The same paper reports fewer myelinated axons, fewer nodes of Ranvier and thinner myelin in corpus callosum after the same exposure** (abstract and Results headings read; panel numbers not re-read). The scorecard row cites only the velocity. |

**Independent origins: 1** for the WWOX phenotype (the EMBO Mol Med paper of the same laboratory shows the same panels). **A2t stands.** What changes is **axis B**: the cited developmental study did not just fail to speed conduction in healthy pups, it reported the **same direction of structural change as the WWOX phenotype** (fewer myelinated axons, thinner myelin). B-dev should read "adverse-direction myelin result in intact mice, larger than recorded".

## 3. The ADV-602 corrections and the ADV-600 variance finding, reopened

### 3.1 PMID 36779245 Table 2, Patient 6: REPRODUCED
Row "ASMs trialed (current)", column Patient 6: fourteen drugs in the printed order **CLB, TPM, CBD, MDZ, PER, PHB, LEV, CLP, OXC, VGB, LAC, ESM, LTG, DZP**; the first four are underlined (the paper's mark for current), **ESM is not underlined**. Ictal EEG for that column is "ND". No outcome is tied to ethosuximide. The adult case (PMID 39507621) is the second row. Neither is a signal. Script and output: [`oliver2023_table2_drug_listing.py`](oliver2023_table2_drug_listing.py), [`.tsv`](oliver2023_table2_drug_listing.tsv) (the one blank-named row in the output is a parsing artefact of a footnote cell, ignored).

### 3.2 Topiramate (PMID 39101447): REPRODUCED
The case report states: levetiracetam and phenobarbital given, "no recurrence for about 3 months"; then "She was treated with topiramate ... and did not experience a recurrence for about 3 months"; vigabatrin added later, seizures "gradually decreased". **Only the second interval followed topiramate;** it is not stated whether topiramate replaced or was added to the earlier drugs. The authors' Discussion nevertheless credits "levetiracetam, phenobarbital, and topiramate" with controlling early seizures. n = 1 child, confounded, no comparator.

### 3.3 The A2 rule and the under-tiered compounds
**Rule text (ADV-599 README section 1, axis A):** "A2 human WWOX case/cohort listing the drug, or a WWOX-tissue datum on the drug's target with direction". Applied literally to ADV-602's listings ([`a2_rule_crosscheck.tsv`](a2_rule_crosscheck.tsv), run by [`a2_rule_crosscheck.py`](a2_rule_crosscheck.py)) every compound with at least one case row meets A2. Those whose scorecard tier is **below** A2: cannabidiol (A1), lamotrigine (A0), zonisamide (A0), lacosamide (A1), oxcarbazepine (A0), brivaracetam (A0) (ADV-602's six, **confirmed**), **plus** pyridoxine (A0, ADV-602 counts 2 rows; **not re-opened here**) and four already excluded on safety by section 6 of ADV-599 (carbamazepine A0, phenytoin A1, perampanel A0, fenfluramine A1). So **eleven, not six**; the four S3 ones are already out of the ten. Source check of the table: in Oliver 2023 Table 2 alone, cannabidiol is named in 4 columns, lamotrigine 4, zonisamide 1, lacosamide 3, oxcarbazepine 2, brivaracetam 1, carbamazepine 3, phenytoin 2 and perampanel 2 (patient columns by the paper's numbering). Phenobarbital, midazolam, diazepam and nitrazepam have case rows but no scorecard row. The consequence is a **wider tie at A2, not a nearer compound**: a listing carries no outcome, no age and no comparator.

### 3.4 The variance source (ADV-600): REPRODUCED as arithmetic, PARTLY as a finding
- N in Fig 7b and 7d re-read on the PNG in this window: 7b -/- 4, 6, 6; +/+ 4, 20, 16; +/- 5, 18, 12; 7d -/- 6 and 7, +/+ 12 and 8, +/- 12 and 12. Marks as ADV-600.
- [`variance_sensitivity.py`](variance_sensitivity.py) (reads the held `sd_bracket_fig7.tsv`; same formula, same effect ratio 0.7, power 0.80, two-sided 0.05 as `interaction_n_check.py`): knockout from 7b+7d with wild type from 7d, **183-318** per cell (ADV-600 reproduced); knockout from 7b with its own wild-type PTZ arm, **95-141** (reproduced).
- **That "own arm" is the one the held bracket had excluded**: in Fig 7b the red PTZ marker is hidden under the green one wherever the two arms coincide, so only **37 of 60 minutes** of the +/+ PTZ arm (27 of 60 for +/-) are readable, and those are the minutes where the arms differ. The arm's mean (0.51) sits above the fully-read treated arm (0.48) and above 7d's +/+ PTZ mean (0.27).
- Using the **fully read** treated wild-type arm of the same experiment (60 of 60 minutes; the drug is n.s. in wild type by the authors): **150-211**. Heterozygote arms: 77-115 (27 minutes read) and 115-167 (60 read). Knockout 7b with wild type from 7d: 183-265.
- **Statement:** the interaction needs **about 100 to 320 pups per cell** depending on which arm supplies the wild-type variance; 95-141 is biased low by the 37-minute selection and is not a corrected value. Both ends rest on an **assumed within-animal correlation of 0.6 to 1.0**; the figure does not measure it, and no per-animal data exist. The lognormal approximation is unreliable where CV exceeds 1 (the +/+ arms). ADV-601 recomputes; nothing here duplicates it.
- Consequence for the brief's remark that the variance source was "the one real error": the mixing of experiments was a **choice made in a bracket**, not an arithmetic error; the correction narrows nothing. The decision it feeds (the provoked-score design cannot establish genotype specificity at any feasible number) is **unchanged**.

## 4. Rows that change, and the new tier

| Row | Was | Now | Reason |
|---|---|---|---|
| Ethosuximide | A4 | **A3** | Arm in a null animal reproduced; no genotype specificity shown (no interaction test, wild-type arm underpowered and partly unreadable); age and strain not printed; one laboratory. Qualifier text in 2.1. |
| Memantine | A2c | A2c (no change) | d-APV arm reproduced: 3 mice, 5 slices; one lineage; add "bursts, not animals, carry the statistics; heterozygote 4 of 23 slices also burst". |
| Clemastine | A2t | A2t (no change) | Phenotype reproduced (3 mice per group); **B-dev note changes** (adverse-direction myelin result in intact mice larger than recorded). |
| Cannabidiol, lamotrigine, zonisamide, lacosamide, oxcarbazepine, brivaracetam | A0/A1 | **A2** | Literal A2 rule (listing in a case table); ADV-602 correction confirmed at source for the Oliver 2023 columns. |
| Pyridoxine | A0 | A2 (**provisional**) | ADV-602's count; not opened here. |
| Carbamazepine, phenytoin, perampanel, fenfluramine | A0/A1 | A2 | Same rule; all four already excluded on safety (S3). |
| Topiramate | A2 | A2 (text correction) | One of two three-month intervals followed topiramate. |
| Ethosuximide human row | "one adult case" | two case rows | Patient 6 column of Oliver 2023 Table 2 plus the adult case. |
| Ethosuximide sizing "180 to 320" | one range | **bracket 95 to 318**, rho assumed | 3.4. |

## 5. Does ethosuximide remain the closest to the foundation bar?

**Yes, relatively, and by a smaller margin than ADV-599 stated.** After the audit it is A3, the highest tier on the scorecard, but the next tier (A2, the listing tier) is the weakest evidence the rule admits, so the gap is real only in that ethosuximide alone had the drug itself given to a WWOX-null animal. It is not near the bar on any clause: (R) fails on replication and independence, (P) fails on the endpoint, (S) is carried at S2, not re-opened. The honest reading of the audit is that **all candidates remain separated by how little is known**, as ADV-599 section 0 already said, and that the **tier difference between the first row and the next ten is narrower than the table suggested**. ADV-604 (the combined re-tier) should read: ethosuximide A3 with the qualifier; seven non-S3 compounds join the A2 tie; clemastine's B-dev note carries the adverse intact-mouse myelin result; the sizing line is the bracket, not a number.

## 6. Limits
- Targeted reads, no complete-read receipts; Fig 7b read by eye on the publisher PNG (the same image used by the 2026-11-15 quantification, whose SHA is in `fig7_quant_.../input_digests.tsv`); the 0.74 ms bar reading was not re-done.
- Pyridoxine and fenfluramine listings, and the human treatment counts beyond Oliver 2023 Table 2, are taken from ADV-602 (one reader) and were not re-opened.
- The A2-rule crosscheck matches scorecard compound names by substring; "Cannabidivarin" and "Pyridoxamine" matched the pattern and were set aside by hand as different compounds.
- Axis C and axis B tiers are not re-scored here (the brief excludes safety scoring); only the clemastine note is changed.
- Not blind-verified by a second reader. A reader who disagrees about A4 versus A3 should read 2.1 rows E1 and E6, not the tier.
- Frozen RP-045 and the sealed ADV-174/175 material not touched.

## 7. Files
[`prediction.md`](prediction.md) · [`a2_rule_crosscheck.py`](a2_rule_crosscheck.py) / [`.tsv`](a2_rule_crosscheck.tsv) · [`oliver2023_table2_drug_listing.py`](oliver2023_table2_drug_listing.py) / [`.tsv`](oliver2023_table2_drug_listing.tsv) · [`variance_sensitivity.py`](variance_sensitivity.py) / [`.tsv`](variance_sensitivity.tsv). All scripts offline, run with `python3 -I`; inputs are held files named in each header.
