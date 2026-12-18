# ADV-604: combined re-tier of the ADV-599 scorecard after the ADV-602 and ADV-603 audits

Research use only. Not medical advice. No dose, regimen, weight-based amount, concentration or exposure figure of any drug appears in this folder; no individual-level detail (published case columns are cited only by the paper's own numbering). Written 2026-12-08 by one fresh SCI window (no delegate, no outside contact, no spend, SCI_CODEX not touched, no mandate bound). No safeguard or classifier stop occurred in this window. Prediction and thresholds fixed before the corrections were applied: [`prediction.md`](prediction.md), with one amendment written before any labelling text was read (and one disclosed ordering slip: the abstract of PMID 38407561 had been requested in the same step as the first, refused save of that file, so the pyridoxine prediction was not blind to that abstract).

Depth, stated once: the 238-dossier scorecard was **not** re-read (as ordered). Re-opened in this window: PMC full text of PMID 30362252 (main text; supplements not seen), abstracts of PMID 38407561, 40126049, 35372341, 42422765, 32037574, **Table 2 of PMID 40126049 in the open PMC XML**, and the current US drug labels of 17 compounds as headings only. Everything else is carried from ADV-602 and ADV-603 and carries their depth (targeted reads, no complete-read receipts, no `FULLTEXT_READ_RECEIPT` written here). Not blind-verified by a second reader.

Cost, measured: last line of this file.

## 0. The answer, plainly

**No candidate meets or approaches the foundation bar on the evidence held; nothing in the corrected scorecard justifies a laboratory contact now.** Ethosuximide is still the closest compound, by a smaller margin than ADV-599 stated, and "closest" means only that it alone was given to a WWOX-null animal.

- **(R) robust, solid, independent: not met by any compound.** The best leg, ethosuximide's, is one experiment of one laboratory, 6 null mouse pups per arm, with no genotype-by-drug test.
- **(P) very promising expected positive effect: not met by any compound.** The only drug arm is a provoked seizure score; no published child shows a developmental gain attributed to a drug (ADV-602); clemastine's only drug datum in a developing brain is adverse.
- **(S) manageable side effects: met on the label for eight of the ten, but for a different question.** It tells nothing about effect and is read from US labelling, not from WWOX children (section 5).
- **Correction of the ten.** Ethosuximide A3, not A4. Eleven compounds rise to A2 under ADV-599's own rule (pyridoxine now re-opened and confirmed). The A2 tier is therefore a wide tie of **listing-only** compounds, which gives no robustness and no effect size. Brivaracetam, cannabidiol and oxcarbazepine **enter** the ten and clobazam, radiprodil and N-acetylcysteine **leave** it; every one of these moves is produced by the ordering rule applied to a listing, not by new evidence about the compound.

**What the evidence cannot do (the operator's bar, said plainly).** The one kind of evidence that would move the closest compound to "partly met" on both R and P is a genotype-compared experiment (section 6). It needs a laboratory. No in-silico analysis of public data can supply it, because no dataset holds an ethosuximide-treated WWOX-deficient sample other than the experiment already counted. So the bar as the operator states it (contact a laboratory only when the in-silico analysis is already very robust) **cannot be met for any candidate by in-silico work from the material held**; the honest consequence is that no contact is supported now and that the question is which independent publication or dataset would change that, which a literature watch can detect without contact.

## 1. Prediction check (fixed in `prediction.md` before the corrections)

| Fixed | Result |
|---|---|
| E1: the corrections widen the tie and move nothing nearer the bar | **Held.** No compound reaches "met" or "partly" on P. Ethosuximide reaches "partly" on R only under one reading that this window does not adopt (section 4). The former top three keep ranks 1 to 3. The set of compounds themselves given to a WWOX-deficient system (ethosuximide, lithium, the BTX-A51 clone) is unchanged. |
| Counterexample (a): one of the seven promoted compounds has a by-name benefit **with a comparator** in WWOX cases | **Not found.** The nearest are one by-name benefit row for zonisamide in a published cohort table (PMID 37583270 row 39, not re-opened, no comparator) and a 3-patient cannabidiol row (below). |
| Counterexample (b): one of the seven has its own arm in a WWOX-deficient model | **Not found after:** the intervention census (`analysis/downstream_wwox_independent_rescue_census_20260921.md`, dated 2026-09-21: the compounds appear only in case lists at its lines 571 and 586); PubMed query `WWOX AND (ethosuximide OR memantine OR clemastine OR cannabidiol OR lamotrigine OR zonisamide OR lacosamide OR oxcarbazepine OR brivaracetam OR pyridoxine OR topiramate OR levetiracetam OR rufinamide)`, run 2026-12-08, 3 records, all case reports (PMID 31353122, 38407561, 32037574). **That query is weak:** it does not return PMID 32000863, the one known ethosuximide arm, so the negative rests on the census and on ADV-602's searches, not on this query. |
| Pyridoxine: both publications name B6 and neither reports benefit | **Held.** PMID 30362252 main text: "optimized to a regimen of phenobarbital, topiramate, and pyridoxine" after "little relief"; PMID 38407561 abstract: "Vitamin B6 and zonisamide were administered ... however, the seizures were not relieved". A2 by literal listing confirmed; it is a listing of non-response. |

## 2. Corrections applied (the rows that change are in [`scorecard_v2.tsv`](scorecard_v2.tsv); old tiers read from the ADV-599 scorecard by [`build_v2.py`](build_v2.py))

| Compound | Old | New | Why | Depth |
|---|---|---|---|---|
| Ethosuximide | A4 | **A3** | arm in all three genotypes, no genotype-by-drug test; age, strain, "not absence-type" unprinted; second human row (PMID 36779245 Table 2 Patient 6); sizing bracket about 100 to 320 pups per cell | ADV-603 held text and PNG |
| Cannabidiol, lamotrigine, zonisamide, lacosamide, oxcarbazepine, brivaracetam | A0 or A1 | **A2** | listed in a published case table (Oliver 2023 Table 2 columns re-opened by ADV-603) | table re-opened |
| Pyridoxine | A0 | **A2** | two single cases listing it, both without benefit | re-opened here |
| Carbamazepine, phenytoin, perampanel, fenfluramine | A0 or A1 | A2, **still excluded (S3)** | same rule; fenfluramine's listing was not re-opened by anyone | table / ADV-602 |
| Clemastine | A2t | A2t | B-dev note now carries the larger adverse datum (PMID 35372341: fewer myelinated axons, fewer nodes of Ranvier, thinner myelin, in intact mice, with the velocity result already recorded) | abstract re-read here |
| Topiramate, memantine | A2, A2c | unchanged | text corrections only | ADV-603 |

Two further observations from this window that change nothing in the tiers but belong to the record:

1. **The ethosuximide dossier carries a developmental hypothesis the scorecard row omits** (`ethosuximide_20261123/README.md`: four cell-cycle transcripts induced by the drug in a mouse cell line are collectively lower in untreated WWOX-knockout organoids, with partial support in a second laboratory's differentiated H9 cells, and no ethosuximide-treated WWOX sample in any of them). The row reads only as a seizure-score compound.
2. **The cannabidiol row of the cohort paper does not differ from its cohort.** PMID 40126049 Table 2, WWOX (3 patients): mean seizure reduction 41.7% (SD 38.2), 2 of 3 at least halving, 2 of 3 with global improvement; the whole cohort (266 patients, 77 genes): mean 38.6%, 47.5% at least halving. The study required 3 months or more on treatment, so patients who stopped earlier are not in it. Rows are not persons: patients may be counted in two publications and nothing is matched here.

## 3. The new top ten, by distance to the bar

Ordering rule (fixed in `prediction.md` and its amendment): S3 out; S "not met" after every other; then (1) the compound itself given to a WWOX-deficient system, (2) a class tool given to one, or the disease phenotype itself in the drug's mechanism, (3) human listing plus a second kind of WWOX observation, (4) human listing only; inside a level, S met before partly, then the lower labelled paediatric age floor, then the number of publications that list the compound; a harm signal in the drug's own mechanism puts it last in its level. By-name benefit counts are not used (ADV-602: no comparator). **Ranks inside level 4 (6 to 10) are a convention, not a measured difference.**

| New | Compound (ADV-599 rank) | Level | A v2 | Why it is above the next |
|---|---|---|---|---|
| 1 | **Ethosuximide** (1) | 1 | A3 | Only compound given to a WWOX-null animal; S met on the label. |
| 2 | **Memantine** (2) | 2 | A2c | Its class tool eliminated bursts in slices from 3 mice; clemastine's only drug datum is adverse. Amantadine and dextromethorphan carry the identical class datum (A2c) and are **not given slots**: their own dossiers park them as weaker probes and the datum is about the class, not about them (ADV-599 left them out without a stated reason). |
| 3 | **Clemastine** (3) | 2 | A2t | Last in level 2 because its drug datum in developing intact mice is adverse (this is the weakest step of the ordering, see below). Above lacosamide only because level comes before safety. |
| 4 | **Lacosamide** (8) | 3 | A2 | Human listing plus a second observation (more depolarised null pyramidal cells); labelled from 1 month against topiramate's 2 years. |
| 5 | **Topiramate** (4) | 3 | A2 | Human listing plus one RNA datum (Grik1, one pool per genotype). |
| 6 | **Levetiracetam** (5) | 4 | A2 | Listed by 10 publications; labelled from 1 month. |
| 7 | **Brivaracetam** (out) | 4 | A2 | Same age floor as levetiracetam; listed in one table column only. |
| 8 | **Cannabidiol** (out) | 4 | A2 | Labelled from 1 year; 3 publications. Carries the only gene-level group figure (3 patients, no different from its cohort). |
| 9 | **Rufinamide** (7) | 4 | A2 | Labelled from 1 year; 2 publications. |
| 10 | **Oxcarbazepine** (out) | 4 | A2 | Labelled from 2 years, with seizure aggravation named in the label. |

Out of the ten: clobazam (boxed warning, so S "partly" and below every S-met compound), radiprodil (S not met: thin paediatric record), N-acetylcysteine (A1 only, below the A2 pool). After the ten, level 4 with S "partly": zonisamide, pyridoxine, clonazepam, lamotrigine; then amantadine and dextromethorphan (class datum shared with memantine), tideglusib, diranersen and radiprodil (investigational).

**Weak points of the ordering, said once.** (i) Clemastine at 3 depends on level coming before safety; if its adverse intact-mouse datum is read as removing the level-2 credit it falls to the bottom of the ten and oxcarbazepine's slot moves up. (ii) Brivaracetam entering on a single table column shows how little the A2 listing tier contains. (iii) If non-response rows were counted against a compound, pyridoxine (two non-response rows) and clonazepam would fall further, and nothing would rise.

## 4. Bar table for each of the new top ten

Thresholds (fixed beforehand): R met = the compound itself in WWOX systems in at least two independent laboratories, same direction, with a genotype-specificity test; partly = one laboratory with such a test, or two independent origins of which one gave the compound itself to a WWOX system. P met = the compound itself improves a disease phenotype in a WWOX-deficient model or a controlled human comparison, replicated; partly = once, or a genotype-specific effect on a provoked readout. S as amended (met = a labelled paediatric indication and no boxed warning; US labelling read 2026-12-08, headings only).

| # | R | P | S |
|---|---|---|---|
| 1 Ethosuximide | **Not met.** One laboratory, one experiment, 6 null pups per arm, no genotype-by-drug test. *A reading that counts the organoid and H9 transcript inference as a second independent origin would give "partly"; I do not adopt it: it is a different endpoint, comes from a drug experiment in a non-WWOX cell line, and its own dossier says "partly supported".* | **Not met.** Provoked seizure score; no genotype specificity shown; no human outcome tied to it (two listing rows). | **Met on the label:** no boxed warning, labelled from 3 years, blood counts and liver and kidney tests advised, lupus and suicidality named. Below 3 years, where WWOX-DEE begins, not established. |
| 2 Memantine | **Not met.** Class tool (d-APV) in 3 mice, one lineage, memantine itself never applied. | **Not met.** Ex vivo bursts at P13-P17; symptom-level circuit datum; no human case row. | **Partly:** paediatric safety not established on the label. |
| 3 Clemastine | **Not met.** Phenotype measured by one laboratory (3 mice per group); no drug arm in any WWOX system. | **Not met, and adverse:** in intact mice the drug reduced myelinated axons, nodes of Ranvier and myelin thickness (PMID 35372341). No human case row. | **Partly:** syrup labelled from 6 years; chronic developmental exposure has no record and the intact-mouse datum is a harm signal. |
| 4 Lacosamide | **Not met.** One table, three columns, no outcome. | **Not met.** A listing carries no outcome, age or comparator. | **Met:** no boxed warning, labelled from 1 month; PR interval and syncope named. |
| 5 Topiramate | **Not met.** One confounded case plus one pooled RNA datum; a negative infant trial of the drug is on record. | **Not met.** One of two three-month intervals followed it. | **Met:** labelled from 2 years; myopia and glaucoma, oligohidrosis, metabolic acidosis, bone and growth effects, kidney stones named. |
| 6 Levetiracetam | **Not met.** Listed in 10 publications, favourable by name in 2 and unfavourable in 3 (ADV-602). | **Not met.** No comparator. | **Met:** labelled from 1 month; behavioural and psychotic symptoms named. |
| 7 Brivaracetam | **Not met.** One table column. | **Not met.** | **Met:** labelled from 1 month; psychiatric reactions named. |
| 8 Cannabidiol | **Not met.** Gene-level figure is 3 patients, no comparator, no different from the cohort. | **Not met.** Uncontrolled add-on figure only. | **Met:** labelled from 1 year; hepatic injury and sedation named. |
| 9 Rufinamide | **Not met.** Listed in 2 publications; a WWOX electrophysiology datum makes firing readouts unusual rather than supportive. | **Not met.** | **Met:** labelled from 1 year; QT shortening named. |
| 10 Oxcarbazepine | **Not met.** Two table columns plus one self-contradicting row. | **Not met.** | **Met:** labelled from 2 years; hyponatraemia and seizure aggravation named. |

## 5. Safety flags that the first scorecard did not make (ADV decides; nothing is re-tiered in the ADV-599 C column)

- ADV-599's S3 definition reads "boxed or irreversible harm". The current US labels of **clobazam, clonazepam and lamotrigine carry boxed warnings** (benzodiazepine opioid, abuse and dependence for the first two; serious skin rash, higher in children, for lamotrigine), yet the scorecard has them at S2. None is lithium-type (no narrow window with serial levels); the literal wording and the operator's counterexample point different ways, which ADV should settle once for the whole queue.
- **Zonisamide**: label paediatric use under 16 not established, oligohidrosis and hyperthermia named in children, metabolic acidosis that can reduce growth.
- **Source and limit:** [`label_check.py`](label_check.py) and [`label_followup.py`](label_followup.py) read the public openFDA label endpoint (generic name only) and keep headings; a sentence with a unit of amount is dropped before writing, and the output was scanned for amounts. [`label_safety.tsv`](label_safety.tsv) and [`label_followup.txt`](label_followup.txt) hold the output. The US label is not the WWOX population: it does not describe infants with a DEE, interactions among their co-prescribed drugs, or tolerance over years. For pyridoxine no single-ingredient label was returned, so S is "partly" by the pre-fixed rule.

## 6. The single kind of evidence that would move ethosuximide to "partly" on R and P

**A genotype-compared experiment on a spontaneous seizure endpoint, with ethosuximide given to WWOX-deficient and matched control animals and the genotype-by-drug interaction tested, ideally in a second laboratory; it needs a laboratory, and no in-silico work on held or public data can produce it** (no dataset or paper contains an ethosuximide-treated WWOX-deficient sample beyond the provoked-score experiment already counted). The sizing of that endpoint (ADV-601, not landed when this was written) is the only in-silico step, and it can only say whether the experiment is feasible, not move R or P. Even a positive result would reach "partly", not the operator's bar, which asks for very robust and very promising; seizure suppression has not been shown to change development in published children (ADV-602). The sizing for the provoked score is about 100 to 320 pups per cell (95-318 across wild-type variance sources; the 95-141 end rests on an arm of which only 37 of 60 minutes are readable; within-animal correlation assumed, not measured), so that design cannot establish genotype specificity at any feasible number.

## 7. Limits and cost

- Safety is the US label, one reader, headings only; no efficacy or interaction analysis.
- PMID 42422765 (WWOX gene therapy in null mice, abstract only here) was not re-opened for ADV-599's statement that it reports spike-wave discharges; its abstract speaks of early neuronal hyperexcitability. Not verified here.
- The A2 count rests on ADV-602's one-reader tabulation outside Oliver 2023 Table 2; fenfluramine's and the non-Oliver rows were not re-opened. PMID 40875931 (50 individuals, 403 at the publisher) may tabulate medication and could change counts.
- No complete-read receipts; no second reader; the thresholds for R, P and S are mine, fixed beforehand, and ADV may set others.
- Frozen RP-045 and the sealed ADV-174/175 material not touched.

Files: [`prediction.md`](prediction.md) · [`scorecard_v2.tsv`](scorecard_v2.tsv) · [`build_v2.py`](build_v2.py) · [`label_check.py`](label_check.py) · [`label_safety.tsv`](label_safety.tsv) · [`label_followup.py`](label_followup.py) · [`label_followup.txt`](label_followup.txt). Run the two builders from the repository root with `python3 -I`, each with the arguments its header states.

Cost, measured (`session_model_census.py --json`, this window, before this line was written): 33 turns, model claude-sonnet-5-5, effort high, no delegate; peak context 180,402 tokens; cache read 3,458,950; output 58,873.
