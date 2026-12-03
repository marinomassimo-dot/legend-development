# Measurement brief: a pre-seizure pup cohort with a per-animal molecular and cellular panel (Wwox mouse)

Hypothesis level. Not medical advice; it supports discussion with a treating clinical team and never replaces one. It concerns mouse lines that model WWOX loss of function and carries no human individual-level information. No drug amount, schedule or concentration is given anywhere in this document; compounds appear by class only and every exposure choice belongs to the executing laboratory. Date of this text: 2026-12-03. Version 1, a design brief: no experiment has been run.

## 1. What is asked, in one paragraph

Take pups of two Wwox mouse lines, at an age that lies **before** the first documented seizure of that line, at ages just after it, and (in one arm) after seizure suppression. In every animal measure the same short panel in the same tissue: the phosphorylation state of the kinase GSK-3 and of one of its substrates that does not depend on the Ser9 switch, the STAT inflammatory-signalling phosphorylation, brain cholesterol-pathway sterols (including the neuron-derived oxysterol 24S-hydroxycholesterol, abbreviated 24S-HC, with a synthesis marker and a normaliser for neuron number), and absolute counts of oligodendrocyte-lineage cells by stage. The first purpose is to say whether a molecular or cellular difference between knockout and control animals **exists before the first seizure**. The second purpose is to say whether the delayed maturation of oligodendrocyte-lineage cells seen in these mice is **one block present from the start, or a second, seizure-amplified block added on top of it**. This document fixes the animals, ages, panel, number of animals, primary readouts and decision rules **before** any data exist, so that the result can be read without argument afterwards.

What the document does **not** ask the laboratory to do: choose a drug, show efficacy of anything, or prove that GSK-3 or cholesterol limits myelination. Phosphorylation is not kinase activity, and a sterol difference is not a supply limit; Section 10 states what each outcome can and cannot show.

## 2. Terms used (read this first)

- **Wwox**: the mouse gene (human WWOX). **Germline null** (here "null"): both copies absent in every cell. **Neuron-targeted line** ("S-KO", Synapsin-promoter Cre crossed to a floxed Wwox allele): the gene is deleted in neurons; oligodendrocyte-lineage cells keep it. **Control** means a littermate that is not a knockout (Section 4 lists the control genotypes).
- **P6, P12**: postnatal day 6, 12 (day of birth = P0).
- **First documented seizure** (earliest documented onset): neuron-targeted line, postnatal day 9, from one sentence of the cited paper describing spontaneous tonic-clonic seizures "beginning at P9" in mice watched by camera in the animal facility; its durations were then measured in six animals aged P14 to P18 (Repudi 2021, Brain, PMID 33914858). Germline null: behavioural seizures are described as "commonly observed after P12" without an onset age, and spike-wave discharges were first **recorded** at P14 and followed to P21 (Cheng 2020, PMID 32000863; the project's note on the null). Nothing has been recorded below P12 in the null, so its onset is unbounded below by lack of observation, not by observation.
- **OPC**: oligodendrocyte precursor cell. **Stages** are read by markers: **PDGFR-alpha** (precursor stage), **Olig2** (all oligodendrocyte-lineage cells), **CC1** (mature, myelinating-stage cell). **Differentiation index (DI)** = CC1-positive cells divided by PDGFR-alpha-positive cells in the same region of the same animal. **Absolute count** = cells per square millimetre of a defined region, never only a ratio.
- **Phospho-ratios**: pSer9 (inhibitory site of GSK-3 beta) over total GSK-3 beta; pTyr216 (activation-loop site) over total; **S9-independent substrate**: beta-catenin phosphorylated at Ser33/37/Thr41 over total beta-catenin (GSK-3 acts on it without the Ser9 switch being the readout; antibody choice and validation are the laboratory's; this choice is background knowledge, not a result of the cited papers). **pSTAT3** (Tyr705) and **pSTAT1** (Tyr701) over total.
- **Sterols**: total cholesterol; **lathosterol** (a cholesterol-synthesis intermediate; the synthesis marker); **24S-HC** (made from cholesterol by a neuron-specific enzyme, so its brain level depends on neuron number and maturity as well as supply). **Neuron-number normaliser**: NeuN-positive nuclei per square millimetre (and as a fraction of all nuclei) in the matching region of the fixed hemisphere, plus DNA per aliquot of the lipid sample.
- **Pre-seizure**, in this brief, means "harvested at an age with a stated margin before the earliest documented onset of that line **and** with no seizure seen on continuous video of that very animal". It is an age claim plus a monitoring claim, never one alone.
- **Exact permutation test**: p-value obtained by re-labelling the animals in every possible way (here, one-sided, in the direction stated before the data). **Holm correction**: step-down correction across the four primary questions (thresholds 0.0125, 0.0167, 0.0250, 0.0500 from the smallest p upward).
- **UNCONFIRMED** marks a feasibility statement that only the laboratory can settle.

## 3. Lines, ages and what transfers from what

| Line | Cross for the knockout (suggestion) | Earliest documented seizure | Ages in this brief | Margin to documented onset |
|---|---|---|---|---|
| Neuron-targeted (S-KO) | one parent Cre-positive and floxed/wild-type, other floxed/floxed: a quarter of pups are knockouts | P9 (camera, one sentence) | **P6** (before), **P12** (after), **P17** (after, assay validation) | P6: 3 days before; P12: 3 days after; P17: 8 days after |
| Germline null | heterozygote intercross | behaviour "commonly after P12"; spike-wave recorded from P14 | **P7** (before), **P17** (after) | P7: 5 days before P12 and 7 days before P14, **but nothing was recorded below P12** |

Transfer steps that this design does **not** take for granted:

1. *Onset P9 belongs to the neuron-targeted line* and is not transferred to the null. For the null, "pre-seizure" at P7 is an age claim; the video-EEG satellite arm (Section 6) exists to bound the null's onset and, if it shows events at or before P7, the null pre-seizure arm is relabelled "post-onset" before any tissue is read.
2. *The camera sentence is not a systematic screen.* The true neuron-targeted onset may be earlier than P9; hence the 3-day margin and continuous video of every harvested animal from P4.
3. *Oligodendrocyte-lineage cells keep Wwox in the neuron-targeted line.* An oligodendrocyte-stage difference there is therefore **not cell-autonomous**: it is mediated by neurons, seizures or the body state. "Primary" in this brief means **independent of seizures**, not "caused by loss of WWOX in oligodendrocyte-lineage cells". The null carries both possibilities and cannot tell them apart.
4. *The only oligodendrocyte-stage counts available to the project* come from the germline null at P17, corpus callosum, counts per field, three mice per genotype, read from plots and therefore approximate (EMBO Mol Med 2021, PMID 34747138; null animals receiving a control vector): CC1-positive about 170 in wild type against 77 in the null, PDGFR-alpha-positive about 53 against 87. They fix a direction (fewer differentiating cells, more precursor cells) at one post-onset age. They say nothing about P6 to P12, and they are used here only as a size scenario (Section 7) and as the positive control of the counting assay (arm A3). Counts for the neuron-targeted line at P17 to P18 are reported in the neuron-deletion paper but are not carried into this text: reading them is step one of the preparation (Section 12).
5. *Seizure suppression has not been shown in the neuron-targeted line.* The only anticonvulsant data in a Wwox-null animal are provoked-seizure experiments (Cheng 2020, preweaning mice, pentylenetetrazol), which are not spontaneous seizures. Arm A4 therefore carries its own efficacy criterion (Section 4).
6. *Mouse ages are not mapped to human ages* anywhere in this document.

## 4. Arms, animals and stages

Unit of analysis is the **animal**. Litter and sex are recorded for every animal. Every cell has **8 knockouts and 8 control littermates** (reason in Section 7). Controls come from the same litters as the knockouts they are paired with (two control genotype classes exist in the conditional cross: Cre-negative floxed/floxed, and Cre-positive floxed/wild-type; record which; the Cre-positive class guards against a Cre-only effect; analysis is on the pooled control class with a sensitivity analysis on each).

| Arm | Line | Age | Treatment | Knockouts | Controls | Purpose |
|---|---|---|---|---|---|---|
| A1 | neuron-targeted | P6 | none | 8 | 8 | pre-seizure difference |
| A2 | neuron-targeted | P12 | none | 8 | 8 | after onset, same read |
| A3 | neuron-targeted | P17 | none | 8 | 8 | oligodendrocyte-count assay validation; late reference |
| A4 | neuron-targeted | P12 | seizure-suppressed (class only) | 8 | 8 treated controls | does the P12 change survive suppression |
| S1 | neuron-targeted | P4 to P17 | none (video-EEG, **no tissue**) | 8 | 4 | bound onset; EEG status per animal |
| B1 | germline null | P7 | none | 8 | 8 | pre-seizure difference in the null (Stage 2) |
| B2 | germline null | P17 | none | 8 | 8 | late reference in the null (Stage 2) |
| S2 | germline null | P4 to P17 | none (video-EEG, **no tissue**) | 8 | 4 | bound onset of the null (Stage 2, but run first if possible) |

**Stage 1** is A1 to A4 plus S1 (40 knockouts, 36 controls, 76 animals, about 23 litters of the conditional cross at the planning value of 1.75 used in the project knockouts per litter of 7; about 5 litters per cell). **Stage 2** is B1, B2 and S2 (24 knockouts, 20 controls, 44 animals) and costs far more breeding because null pups are scarce: at the 5.1 to 6.5 percent knockout frequency printed for pups genotyped at P5 to P12 (Cheng 2020 supplementary methods) 24 knockouts need **53 to 68 litters** (6.5 and 5.1 percent); at the 19.5 percent printed at day 3 for another null line (Ludes-Meyers 2009) 18 litters. **Gate for Stage 2**: count the genotype frequency at the harvest age in the first ten null-cross litters; run Stage 2 only if (a) Stage 1 shows at least one primary question PRESENT, or (b) the operator prefers the null for its own reasons. If the null pre-seizure arm is not run, the brief's conclusions apply to the neuron-targeted line only.

**Seizure suppression (A4).** Use one class of anticonvulsant chosen by the laboratory, started before P9 and continued to harvest, with the exposure chosen and, ideally, measured by the laboratory. Avoid classes with a known direct action on GSK-3 or on oligodendrocyte maturation (lithium-class and valproate-class agents are excluded for that reason; this exclusion is background knowledge). The treated **controls** are part of the arm because the compound itself may change oligodendrocyte maturation. **Suppression criterion, fixed now**: tonic-clonic events per pup-day on continuous video between P9 and harvest in treated knockouts must be at most half of those in untreated knockouts of A2, with an exact 90 percent interval for the ratio that excludes 1. If not met, A4 is declared UNINFORMATIVE for the block question (it still reports the compound's own effect). Allocation to treatment is within litter where the route allows; if the route is through the dam, litter becomes the unit for A4 and the table of Section 7 does not apply to it (UNCONFIRMED; laboratory to state).

## 5. The per-animal record and panel

**Per animal, always:** unique code (assigned by a person who does not score), genotype, sex, litter, date of birth, body weight and crown-rump length at harvest, **blood glucose** (a drop of trunk blood at the moment of decapitation, same method in all animals), milk-spot score (stomach content visible), time of last observed feeding or dam separation, time of day, time from separation to freezing, order of harvest within the litter, video status (hours watched, events seen, any event before harvest), and for the conditional line the neuronal deletion check below.

**Weight, glucose and milk-spot are required covariates**, not optional extras: the germline null has low glucose by P14 (about 95 against about 130 mg/dl in wild type at P10 to P11 and about 58 at P14; plot reads as carried in the project's earlier design text; no value exists below P10), and malnutrition could produce any of the readouts.

**Tissue map (one animal, one brain).**

| Piece | Used for | Priority if tissue is short |
|---|---|---|
| Left hemisphere, immersion-fixed, cryo- or paraffin-sectioned | oligodendrocyte stage counts (PDGFR-alpha, Olig2, CC1), NeuN counts and nuclei fraction, WWOX double-stain for deletion check, GFAP and Iba1 density as glial-composition covariates | **1 (never dropped)** |
| Right hemisphere cortex (fronto-parietal block) with underlying white matter taken as one piece, snap-frozen, weighed, then split by weight into two aliquots | aliquot P: protein (phospho-ratios, STAT, total WWOX lane for deletion); aliquot L: lipids (sterols by mass spectrometry with isotope-labelled internal standards) and DNA | 2 (P), 3 (L) |
| Remaining right hemisphere (hippocampus, cerebellum, rest) | frozen archive for the laboratory's follow-up | 4 |

Regions for the counts: corpus callosum body at a defined coronal level (the P17 counts in Section 3 are callosal), and a defined cortical field of the same sections. Counts are made on at least 3 sections per animal and at least 3 non-overlapping fields per section; field and section are subsamples and are averaged **within** animal before any test.

**Readouts, definitions and direction fixed now.**

| Readout | Definition | Expected direction in knockouts if the premise holds |
|---|---|---|
| R1 GSK-3 pattern | pSer9/total GSK-3 beta (**primary**); pTyr216/total and beta-catenin pSer33/37/Thr41/total (**secondary, descriptive**); Akt pSer473/total as upstream context | pSer9 lower; pTyr216 higher or unchanged; beta-catenin phospho-ratio higher |
| R2 sterols | lathosterol per microgram DNA of aliquot L, adjusted for the NeuN-positive nuclei fraction of the matched fixed region (**primary**); 24S-HC per microgram DNA and per cholesterol, total cholesterol per mg and per microgram DNA (secondary) | lathosterol lower |
| R3 oligodendrocyte stage | log DI = ln(CC1-positive / PDGFR-alpha-positive) per animal, callosum body (**primary**); absolute densities of PDGFR-alpha-, CC1- and Olig2-positive cells (secondary, always reported) | log DI lower |
| R4 inflammatory signalling | pSTAT3 Tyr705 / total STAT3 (**primary**); pSTAT1 Tyr701/total (secondary) | higher |

*If control animals have very few CC1-positive cells at an early age* (a floor decided **before unblinding** from the wild-type age series only), log DI is undefined; the primary R3 at that age is then the PDGFR-alpha-positive fraction of Olig2-positive cells (direction: higher in knockouts) and the change of primary is reported. Phosphorylation is **not** activity, and the bulk lysate is dominated by neurons: R4 reflects glia and R1 neurons, which is why the glial-density covariates are measured.

**Assay validity (positive and negative controls, per run).** Phospho-readouts: a lysate treated with phosphatase (loss of signal), a lysate from stimulated cells for STAT, a lysate in which GSK-3 is inhibited ex vivo for beta-catenin phosphorylation, antibody validated on a knockdown or peptide block; total-protein normalisation; every litter on one gel or plate with genotypes interleaved. Sterols: authentic standards, deterministic limit of quantification **stated per sterol and age** (24S-HC may be near it at P6); a **wild-type age series** (controls of P6, P12, P17 from A1 to A3, no extra animals) shows each marker moves with age as expected and gives the slope used for the delay estimate below. Counts: **A3 is the counting positive control**: a null or neuron-targeted deficit in log DI at P17, direction as in Section 3 step 4; if A3 shows none, R3 is UNINFORMATIVE at all ages.

**Delay versus pathway.** A knockout that is simply slower will differ in every age-dependent readout. For each readout the wild-type age series gives a slope per day; the knockout-minus-control difference divided by that slope is reported as **delay-equivalent days**, beside body weight. A difference smaller than about 1 delay-equivalent day with matched weight is reported as "consistent with delay".

**Harvest protocol.** Written before the first animal: same time-of-day window (+/-2 h), genotype-interleaved harvest order within each litter from a pre-generated random list, identical method, rapid dissection, phosphatase and protease inhibitors, interval from separation to freezing recorded for every animal and used as a covariate; a target for that interval is set by the laboratory in its pilot (UNCONFIRMED).

**Deletion completeness, per animal.** Neuron-targeted: NeuN-positive cells with WWOX signal as a fraction, from the fixed hemisphere, against control animals (partial loss is expected because glia keep WWOX); null: absence of the WWOX band in aliquot P. The laboratory fixes, before unblinding, the exclusion threshold; excluded animals are listed. An animal that fails is excluded **before** the codes are broken.

## 6. Certifying "pre-seizure"

1. Continuous video of every animal (harvested and satellite), litter-housed with the dam, from P4 to harvest, scored blind for tonic-clonic and wild-running events; absence of events is reported as "none seen in N hours", not as a certification of absence of electrographic events.
2. A pup of A1 or B1 with **any** event on video before harvest is excluded from the pre-seizure arm and reported (it becomes a post-onset animal).
3. **Satellite arms S1 and S2**: video-EEG, implanted from P5 to P7 if the laboratory can (UNCONFIRMED; pup surgery is demanding), animals never used for tissue because surgery contaminates tissue markers. If implantation is not feasible, the fall-back is video only and the null's "pre-seizure" stays an age claim; the satellite then reports the youngest age at which events are seen. With 8 knockouts and no event before a given age, the exact one-sided 95 percent upper bound on the proportion with earlier onset is 0.31 (n = 8; 0.39 at n = 6).
4. Spike-wave discharges of the null are electrographic and invisible on video: video-only data cannot show their absence.

## 7. Sample size (from printed variances: none exist for this panel)

**What variance is printed?** For none of the primary readouts is a per-animal spread printed in any Wwox preparation at any age: the pSer9 datum is one representative immunoblot per genotype with ratios printed under it ("four independent experiments", animals per genotype not stated); the oligodendrocyte counts are means read from plots with three mice per genotype and no printed spread; no sterol, 24S-HC, STAT or pre-seizure measurement exists. The only printed spreads in this model belong to **other quantities** (the provoked-seizure score: a log SD of about 0.54 to 0.94 in 6 to 7 knockouts per group, and a motor-evoked-potential latency) and are **not transferred** here; they are quoted only to show that between-animal spread in this strain is not small.

So the number of animals is fixed by what **can** be computed without a variance, and the pilot must supply the variance. (All numbers below are from a script, `design_table.py`, with output `design_table.txt`, delivered with this brief; exact noncentral t and exact permutation counts; no estimate is simulated.)

1. **Smallest attainable one-sided p.** Unpaired animal-level exact permutation test with k animals per arm: k = 3: 0.0500; 4: 0.0143; 5: 0.0040; 6: 0.0011; 8: 0.000078. Litter-matched (sign-flip, one knockout per control pair) test with k pairs: k = 5: 0.031; 6: 0.016; 7: 0.0078; **8: 0.0039**. Holm over four questions needs a smallest threshold of 0.0125, so the **litter-matched analysis needs at least 7 pairs**; **8 per cell** is adopted.
2. **Break-even SD.** For power 0.80 (two-sided 0.05, t test), the smallest standardised difference detected is **1.51 with 8 per arm unpaired (1.16 for a paired analysis, 8 pairs)**; 2.02 at 5 per arm; 1.33 at 10; 1.20 at 12. Dividing a log effect by that number gives the largest between-animal SD of the log quantity the cell tolerates. For the P17 differentiation index (DI = CC1-positive / PDGFR-alpha-positive; wild type 170/53 = 3.21, null 77/87 = 0.89; the log of the null-to-wild-type ratio of DI is -1.29; approximate reads, germline null, callosum, per field, 3 mice per genotype) the break-even SD is **0.85 at 8 per arm** (0.64 at 5, 0.97 at 10). If the true effect at the early age is **half** of the P17 effect it is 0.43; a quarter, 0.21. For single counts the tolerance is smaller (log PDGFR-alpha density, effect 0.50: break-even SD 0.33 at 8 per arm; log CC1 density, effect -0.79: 0.53), which is why the primary uses the ratio. For comparison the seizure-score log SD of 0.54 to 0.94 would put an early-age effect at the P17 size at the edge of what 8 per arm detects.
3. **Pilot rule, stated before data.** The first 5 knockout-control pairs of A1 and A2 (these are part of the 8, not extra) give the SD of each primary readout. R3 is **pre-declared underpowered** if the observed SD of its pair differences exceeds the break-even SD for the P17-based effect (0.85 for the full P17 size, 0.43 for half). For R1, R2 and R4 no P17-based effect size exists, so the pilot report states the difference each can detect in its own units (1.16 times the pilot SD of the pair differences at 8 pairs) and the laboratory writes down, before unblinding, the smallest difference it would call worth acting on; a readout whose detectable difference exceeds that is pre-declared underpowered. An underpowered readout reports an effect size with an interval, is classed NOT SHOWN, and can never be ABSENT.
4. **Breeding.** Litters for 8 knockouts: conditional cross 5 (1.75 per litter); germline null 18 (6.5 percent), 23 (5.1 percent), 6 (19.5 percent); for 24 knockouts, 14, 53, 68, 18 respectively (7 pups per litter; rounded up). Only 31 to 38 percent of null-cross litters (7 pups at 5.1 to 6.5 percent) contain any null pup, so the matched design pairs each null with its own littermates and uses litter as a stratum.

## 8. Primary readouts and decision rules (fixed before data)

**Per question** (R1, R2, R3, R4): the primary readout of Section 5, one-sided exact permutation test, in the stated direction, **animal level**, Holm over the four. A question is:
- **PRESENT** if its Holm-adjusted p is at most 0.05, the litter-stratified analysis has the same direction with one-sided raw p at most 0.05, and the animal exclusion rules of Section 5 and the assay validity rules were met;
- **ABSENT** if equivalence is shown: both one-sided tests against the margins -delta and +delta have p at most 0.05, with delta = 0.64 log units for log DI (half of the P17 effect) and a standardised 1.0 for R1, R2 and R4 (a convention, UNCONFIRMED as to relevance), and the assay was valid and not pre-declared underpowered;
- **NOT SHOWN** otherwise (no pass and no equivalence; read as UNINFORMATIVE for that question).

**Whole cohort** (the three categories of the project's pre-registered forecast sheet (a draft dated 2026-12-03) against which this brief's outcome will be scored): **PRESENT** if at least one question is PRESENT in a valid pre-seizure arm (A1, or B1); **ABSENT** (valid cohort, positive controls pass, no readout passes) if no question is PRESENT; within ABSENT the finer grade (all four ABSENT, or some NOT SHOWN) is reported alongside; **UNINFORMATIVE** if a seizure is seen on video in any harvested animal before its harvest age and the arm is not relabelled, if deletion completeness cannot be shown, if A3 shows no deficit (R3 only), if the positive controls fail, or if fewer than 5 knockout-control pairs survive. The forecast sheet's own test (animal-level permutation, Holm over four, at least 5 per arm) is the primary test here; the sheet's "pSTAT1/3" is read as pSTAT3 primary with pSTAT1 reported, and the sheet's "sterol synthesis markers lower after neuron normalisation" as R2.

**One block or two** (read on log DI only; the readout of R3). The pre-seizure age alone gives only "a primary block exists or not". The four cells of the decision table need A1, A2 and A4:

| A1 (P6, before) | A2 (P12, after) | A4 (P12, suppression criterion met) | Reading |
|---|---|---|---|
| deficit PRESENT | not larger than A1 (genotype x age interaction not different from zero, and its interval excludes an extra deficit of half the A1 deficit or more) | no change from A2 | **one block, seizure-independent** |
| deficit PRESENT | larger than A1 | smaller than A2 by at least half of the extra deficit | **two blocks: a primary one plus a seizure-amplified one** |
| ABSENT (equivalence) | deficit PRESENT | A4 deficit smaller than A2 | **one block, seizure-dependent** |
| ABSENT | deficit PRESENT | A4 equals A2 | an **age-dependent, not seizure-dependent** block that begins after P6 |
| ABSENT | ABSENT | n/a | **no differentiation-index block** at these ages and sites |
| any | any | suppression criterion **not** met | the one-versus-two-block question is **not settled**; only A1 versus A2 is read |

The interpretation of a block as "primary" holds for the neuron-targeted line **as seizure-independent and neuron-mediated** (Section 3, step 3).

## 9. Blinding, randomisation, controls

Codes assigned by a person who neither harvests nor scores; harvest order within a litter drawn from a pre-written random list; assay plate and gel layout interleaves genotypes with each litter together; counts by a scorer blind to genotype with a **fixed detection algorithm and thresholds frozen on animals of another litter before the study animals are analysed**; the analysis file (all codes, exclusions, covariates) is locked and time-stamped before the codes are broken; any change after unblinding is reported as exploratory. The laboratory states how many animals it could not genotype blind (the neuron-targeted line has a visible phenotype late; at P6 none is expected, UNCONFIRMED). Sex is balanced within litter where possible and analysed as a covariate; the study is **not powered for sex differences**, which are reported descriptively.

## 10. What each outcome would and would not show

| Outcome | Would show | Would not show |
|---|---|---|
| PRESENT in any question, pre-seizure arm (A1 or B1) | a difference in that readout exists in the knockout before the first documented seizure of that line, at that age, in mouse | that GSK-3 is more active (phosphorylation is not activity), that a sterol fall limits myelination (neuron number and maturity move 24S-HC), that the effect is cell-autonomous in oligodendrocyte-lineage cells (the neuron-targeted line keeps Wwox in them), or any effect in a treated animal |
| PRESENT only post-onset (A2, A3, B2), not in A1/B1 | the readout follows seizures or later development | that seizures cause it (needs A4 with the suppression criterion met) |
| ABSENT (valid cohort) | no pathway difference detected before the first seizure at this age and line, at the power stated; JAK- and GSK-3-directed compounds would fall to symptom-level probes as a premise for this stage | absence at other ages, other regions, or in the null if only the neuron-targeted line was run; an age with no event is not a proof of a state with no event |
| UNINFORMATIVE | the design failed on a named criterion | anything about the biology |
| Block table (Section 8) | the stated reading of log DI only | a human-age window, therapeutic benefit, or the status of other oligodendrocyte-stage markers |

## 11. Guards, in the order the pre-mortem listed the failure reasons

1. *Pre-seizure not certifiable*: ages with margin, continuous video, satellite EEG, null labelled an age claim (Sections 3, 6).
2. *No design*: this document. 3. *One versus two blocks*: A2, A3 and A4 added (Section 8).
4. *Delay mimics a pathway difference*: weight, age series, delay-equivalent days (Section 5).
5. *Nutrition or glucose as the driver*: glucose, weight, milk-spot as required covariates; if a readout moves with glucose, report it adjusted and unadjusted.
6. *Harvest handling changes phospho-readouts*: fixed protocol, interleaved order, time-to-freeze covariate, total-protein normalisation.
7. *Surgery contaminates tissue*: EEG only in the satellite arms.
8. *Phospho is not activity; bulk is neuron-dominated*: secondary substrate readout, glial covariates, limits written in Section 10.
9. *24S-HC near the limit of quantification; its normaliser moves with age*: age series first, limit stated, DNA and NeuN normalisers.
10. *Scarce knockouts*: litter counts and Stage 2 gate (Sections 4, 7).
11. *Deletion completeness, litter, sex, positive controls*: Sections 5 and 9.
12. *Seizure-suppressing compound acts directly on oligodendrocyte maturation*: treated controls in A4, class restrictions, suppression criterion.

## 12. What the laboratory returns, and what stays the laboratory's choice

Return: the per-animal table (all fields of Section 5), the locked analysis file and its time stamp, the video log, the pilot SDs, the decision for each question and for the block table, excluded animals with reasons, and a list of departures from this document.

Laboratory-only choices (not specified here, by design): breeding scheme details, anticonvulsant class and exposure, euthanasia and dissection method, antibody clones, mass-spectrometry platform, section thickness, time-to-freeze target, deletion-check thresholds, whether the surgery is feasible. Each of these is stated by the laboratory **before** unblinding.

Preparation step before the first animal (no animals needed): read the neuron-targeted line's published oligodendrocyte-stage and myelin counts at P17 to P18 (PMID 33914858) and write them next to Section 3, step 4; settle the CC1-positive floor from a wild-type age series.

## 13. Sources and identifiers (resolved against PubMed metadata, 2026-12-03)

- Repudi S et al., Brain 2021;144:3061-3077, PMID 33914858, DOI 10.1093/brain/awab174 (neuronal deletion; onset sentence; reduced oligodendrocyte maturation in the neuron-targeted lines).
- Repudi S et al., EMBO Mol Med 2021;13:e14599, PMID 34747138, PMC8649866, DOI 10.15252/emmm.202114599 (germline null; P17 callosum counts; glucose plots).
- Cheng YY et al., Acta Neuropathol Commun 2020;8:6, PMID 32000863, PMC6990504, DOI 10.1186/s40478-020-0883-3 (null; seizures after P12; spike-wave P14 to P21; pSer9 blot; knockout frequency; provoked-seizure data).
- Ludes-Meyers 2009 (knockout frequency at day 3 of another null line), as quoted in the project's earlier design text; the paper itself was not re-opened for this brief.
- All numbers taken from earlier project notes are quoted from the project's own notes; those read from plots are labelled approximate; none is a printed spread.
