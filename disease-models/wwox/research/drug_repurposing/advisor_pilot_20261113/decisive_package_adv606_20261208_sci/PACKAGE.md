# Decisive-experiment package for a laboratory with a Wwox-null colony (ADV-606)

Research use only. Not medical advice. A design for a laboratory to judge; it is not a contact, a request or a promise of benefit. No dose, titre, concentration or regimen appears: vector levels are "low" and "high" relative to the published reference arm; the drug is given "at an exposure the laboratory confirms in a satellite subset". Numbers are labelled: **[B]** = carried from a paper or card, **[C]** = computed here (`package_sizing.py`, `OUTPUT_package_sizing.txt`), **[A]** = assumption (UNCONFIRMED). Species: mouse, germline Wwox-null (constitutive knockout), pups from het-by-het crosses. Unit of count: pups alive at treatment, unless stated.

## 1. The question each arm answers, and what each outcome changes

**Arm A, gene addition (replication).** Does an independent laboratory reproduce, in Wwox-null pups, the rescue of survival to P90 and of weight at P10 by neuron-directed AAV9 carrying human WWOX given at P1 to P5, at the high but not the low vector level? [B: Obeid 2026, PMID 42422765, PMC13343157, DOI 10.1016/j.omta.2026.201791; one laboratory, high level closes 0.86 of the survival gap at P90, low level 0.00 (ADV-120).]

| Outcome (rules fixed in advance) | What it changes for the Foundation's decision |
|---|---|
| **Replicated**: at least 12 of 20 high-level pups alive at P90, at most 1 of 20 low-level alive, and weight at P10 closes at least half the null-to-wild-type gap in the high arm | A second origin: "robust and independent" (R) is reached for the first time for any candidate. P stays "partly" (treatment only in the first postnatal days, never after onset) and S stays "not established" for an infant (nothing held for intraventricular AAV9 in a WWOX infant). The next question becomes a post-onset model and a safety programme, not a human step. |
| **Not replicated**: at most 5 of 20 high-level pups alive at P90 | The one-laboratory result is not supported; gene addition falls back to hypothesis level; the candidate leaves the closest-to-the-bar position. |
| In between | Uninformative; no verdict; check vector titre, injection quality and genotype before any reading. |
| Safety readouts (antibodies, ganglion histology, per-region expression, liver enzymes) | No pass rule. Any finding moves S, never R or P. A positive antibody finding against the transgene product, or ganglion pathology above control, moves S further from the bar. |

**Arm B, ethosuximide.** Two designs exist; only one is recommended.
- **B1 (recommended): spontaneous spike-wave.** Does ethosuximide, started before the recording week, lower the rate of spontaneous spike-wave discharges per hour in null pups against drug-vehicle null pups? [B: Obeid 2026 Fig 7D-E, 5 null pups, 0.33 to 0.80 events per hour per pup, wild type 0.00 to 0.07, one laboratory; ADV-601 closure of 2026-12-08 says this paper reports no spike-wave: wrong, see RESULT section 2.]
- **B2 (not recommended): provoked-score genotype-by-drug** (Cheng 2020, PMID 32000863, PMC6990504, Fig 7b), sized in ADV-603 at about 95 to 318 pups per cell [B]. Computed here: two null cells, 190 to 636 nulls, 760 to 2544 pups born, 103 to 530 litters [C]. Not realistic for any laboratory; stated so that nobody mistakes B1 for it.

| B1 outcome | What it changes |
|---|---|
| Rate ratio (treated/vehicle) at most 0.5 with the 95% interval excluding 1 | P moves from "not met" to "partly" for ethosuximide on a spontaneous endpoint; a second origin gave the drug itself. R stays "partly" at most: wild type has almost no spike-wave, so **genotype specificity cannot be asked** on this endpoint. S is carried unchanged (S2, ADV-603; not re-opened here). |
| Rate ratio at least 0.85 | No effect on this endpoint at a size the arm can see; ethosuximide's only animal evidence stays a provoked score from one laboratory. Not a refutation of smaller effects. |
| In between | Uninformative. |

Operating characteristics of the B1 rules are **not computed** here (a count model needs the laboratory's own spread, and the treated arm is more dispersed than the untreated one, CV 0.75 against 0.29 in the benchmark [B]).

## 2. Groups, ages, windows, endpoints, controls, blinding, numbers

Genotype is determined at P1 to P5 before any treatment (rapid tail genotyping). Allocation is randomised **within litter**; litter is a random effect in every analysis, and the litter, not the pup, is the unit wherever the laboratory finds a litter intraclass correlation above 0.1 (unmeasured in any held source [B: none]). Each litter yields only about 1.5 to 2 null pups [A: 0.25 x litter size 6 to 8; no Wwox source holds litter size], so within-arm clustering of nulls is small, but litters are incomplete blocks and cannot be balanced by hand.

**Arm A groups** (counted at injection; injection in the first postnatal days, the published window):

| Group | n | Variance source behind the number |
|---|---|---|
| Wild type, control vector (procedure control) | 20 | benchmark wild type given the control item plateaus at 71.8 percent alive [B]; separates procedure effect from ceiling |
| Null, reference item (vehicle) | 15 | weight, clasping, glucose comparator; nulls die by about P17 so survival is not informative here [B, ADV-121] |
| Null, low level | 20 | the partial band; the only arm that discriminates dose from procedure |
| Null, high level | 20 | the bar |
| **Total 75; 55 nulls; 55 wild type are born with them** | | |

Endpoints (scored blind to treatment; genotype is visible from size, so blinding covers treatment and vector level, not genotype): survival to P90 (primary), then P180; weight at P10 (primary) and P15; clasping at P18; blood glucose at P20; **safety subset at P30 and P90**: anti-AAV9 and anti-WWOX antibodies, liver enzymes, dorsal-root-ganglion histology, WWOX protein per region against wild type (cortex, hippocampus, midbrain, cerebellum). Numbers: survival, exact binomial: if the true high-level alive fraction is the benchmark's 0.77 (10 of 13 implied at risk; exact 95% interval 0.46 to 0.95 [C]), the 12-of-20 rule is met with probability 0.975; if the truth were 0.50 it is met with probability 0.25 [C], so the rule is a replication screen, not a proof of equality. Weight at P10: 12.6 per arm at the observed spread, 48 at its upper bound; clasping 16.3 and 64 [B, ADV-121; spreads contain hidden-marker ceilings]. **n = 20 per arm answers the observed-spread question only; the upper-bound question costs 48 to 64 per arm.** No ECoG in this arm: surgery in the same pups would contaminate the survival primary.

**Arm B1 groups** (separate pups from the same colony):

| Group | Enrolled | Analysable | Variance source |
|---|---|---|---|
| Null, drug vehicle | 26 | 17 | knockout per-pup log spread 0.284, 4 degrees of freedom (5 pups) [B, SWD note 2026-11-20]; 17 per arm detects a halving even at the upper bound of that spread (2.37 times) [C]; 12 per arm detects 0.7 only at the observed spread; 58 per arm detects 0.7 at the upper bound [C] |
| Null, ethosuximide | 26 | 17 | same |
| Wild type, untreated, implanted | 6 | 6 | baseline only; not powered for any contrast |

Enrolled = analysable x 1.5 for implant surgery and deaths inside the recording week [A: no held source]. ECoG from about P14 for seven days [B: same recording as the benchmark]; treatment starts before the first recording day and continues through it; exposure confirmed in a satellite subset. Endpoint: spike-wave events per hour **per day** (not pooled; the benchmark pooled seven days), with the event definition, duration, and pups alive and recorded per day fixed and reported in advance. Scoring: automatic detection with the rule fixed before unblinding, treatment code held by a third person. Secondary: weight and survival under treatment. Survivors fall from about 90 percent at P10 to about half at P15 in the benchmark's untreated nulls [B, ADV-121], so the recorded window overlaps the death window; the laboratory should report survivors per day and may wish to start the recording earlier.

## 3. Shared controls, and whether the arms can share one cohort

- **Null pups cannot be shared.** A null pup given the vector is rescued and alive at P90; a null pup in B1 must be untreated by vector and carries an ECoG implant. Each null is used once. **Null pups are the scarce item** (one pup in four) and they add: 55 + 52 = 107 nulls.
- **What sharing saves:** the breeding programme, genotyping, randomisation scheme, blinding procedure and the statistician; wild-type littermates are born in excess (one in four) so no wild type has to be bred for either arm. Nothing else.
- **Honest answer:** the two arms can share one **colony** and one breeding programme, in one study office, but they are **two cohorts with separate controls**.
- Colony yield [C]: Arm A full needs 55 nulls = 220 pups = **35 to 46 litters** (litter size 8 to 6, with a 1.25 margin; 32 to 43 with no margin for a 90 percent chance of enough nulls). ADV-605's "at least 12 litters" is true but not binding: 12 litters is the floor for the random effect, not the number needed to obtain the nulls. B1 needs 52 nulls = 208 pups = 33 to 44 litters. **Both: 107 nulls = 428 pups = 67 to 90 litters.**

## 4. What the package cannot show; safety readouts; stop rules

**Cannot show.** (i) Treatment after onset: Arm A treats in the first postnatal days, and the authors state that later treatment was not feasible [B]; B1 starts near the first recording day, before the nulls' death window, not in established disease. (ii) One strain, one constitutive null: no missense allele is tested. (iii) No human exposure: no human neonatal or infant intraventricular AAV9 record was found (ADV-605, abstract depth); no exposure of ethosuximide in a Wwox-null pup is held. (iv) Durability beyond P180 and tumour surveillance (the transgene is a tumour suppressor expressed several-fold above wild type at P30 [B, ADV-412]) need a separate long arm. (v) The spike-wave rate is a mouse surrogate with an undefined "event" [B]. (vi) A replicate is a second origin, not proof of transfer to a child.

**Safety readouts added for gene addition:** immune (antibodies to the capsid and to the transgene product in a null background; the null child's reaction is an inference, not a published fact), dorsal-root-ganglion histology (subclinical ganglion toxicity is reported in infant primates after intra-CSF AAV9, PMID 31017018), liver enzymes, per-region WWOX against wild type (cerebellum expresses far less than cortex in the benchmark [B]).

**Stop rules (proposed here; the laboratory may change a threshold before enrolment, never after).**
- Arm A, run invalid: wild-type control-vector arm less than half alive at P90; or more than 2 of 15 reference-item nulls alive at P30 (colony or genotype not as published).
- Arm A, pause: 2 or more of the first 6 high-level pups die within 48 hours of injection (procedure review before more pups); any severe liver or neurological sign in a high-level pup (histology review before more pups).
- Arm B1, redesign: more than 30 percent of implanted pups lost before the first recording day [A]; recording not possible in at least 10 pups per arm for 4 days.
- Either arm: the assigned litter yield falls below half of the planned null count after the first third of litters, then stop and resize rather than continue underpowered.

**Total animals, and the smaller package.** The full package is 107 nulls and 428 pups born over 67 to 90 litters [C], plus wild-type littermates: **not realistic for one laboratory in one breeding season unless its colony is large (UNCONFIRMED)**. B2 alone would be 760 to 2544 pups. **Smaller package that still decides one candidate: Arm A minimal**: wild type with control vector 12, null reference item 10, null high level 20 (low level dropped); 42 pups, 30 nulls, 120 pups born, **19 to 25 litters** [C]. It decides the replication question on survival and weight; it loses the low-level discrimination and the dose-response. B1 follows only if the laboratory wants it, and its small version (12 analysable per arm, 36 nulls, 23 to 30 litters) sees only effects of 0.7 or stronger at the observed spread.

## 5. Plain-language page for the Foundation

**What is being asked.** Nothing is requested of anyone. This describes an experiment that a laboratory with its own Wwox-null mice could run to find out whether two ideas hold up. The Foundation is not being asked to contact a laboratory, pay for anything or endorse a treatment.

**The two ideas.** (1) A gene-delivery approach: one laboratory has shown that delivering a working copy of the gene into the brains of newborn mice that lack it kept most of them alive and healthier. Nobody else has repeated it. (2) An existing anti-seizure medicine, ethosuximide: the only animal evidence is one experiment with a chemically provoked seizure, from one laboratory, with six mice per group.

**What each result would mean.** If a second laboratory repeats the gene-delivery result, it would be the first idea to be supported by two independent laboratories; it would still be a treatment given in the first days of life in mice, with no information on treating after seizures start and no information on safety in a child. If it does not repeat, the first result should be treated as unconfirmed. For ethosuximide, the proposed test counts spontaneous seizure-type discharges in affected mouse pups with and without the drug; a clear drop would justify further study, no drop would mean this test saw no large effect.

**What is not claimed.** That either idea would help a child. That the doses, timing or route would transfer to a child. That this design makes either idea meet the Foundation's bar: it does not. By the Foundation's own rule (very robust and solid analysis, very promising expected effect, no hard-to-manage side effects; lithium is the example of the last), neither idea qualifies today: the evidence comes from one laboratory, in newborn mice, without treatment after onset, and the safety of delivering the gene into the brain of a baby is not established. **This package is therefore a design to hold ready, not grounds for a contact.** It becomes relevant if an independent laboratory reports the gene-delivery result, or if the Foundation decides that a one-time, monitored gene treatment is not "hard to manage" in the lithium sense; that decision is not made here.

**Size.** The full programme needs more than 400 newborn mice from at least 67 litters, probably too much for one laboratory in one season; a smaller version tests only the gene-delivery result with about 120 newborn mice from 19 to 25 litters.
