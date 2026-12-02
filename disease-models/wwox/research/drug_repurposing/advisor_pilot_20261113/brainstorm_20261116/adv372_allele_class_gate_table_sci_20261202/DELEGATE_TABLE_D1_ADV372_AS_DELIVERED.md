# D1 ADV-372: allele-class and model-line table for ten open portfolio rows (AS DELIVERED, producer D1)

Hypothesis level; reference genotype class only; no dose or exposure figure (where a source prints one: "figure omitted"); not medical advice. Cells are filled only from the held row text or the named held file; "row RP-nnn" means `research_portfolio.tsv`, with the field and dated note named. Columns: C1 null or null-like human allele (engineered KO of a human line or organoid says "engineered"); C2 Q230P; C3 G137E (c.410G>A, RNA never measured); C4 nonsense or frameshift; C5 germline null mouse; C6 neuron-specific mouse (Syn1-Cre or other neuronal deletion); C7 other allele or line named by the row, with replicate unit.

Short forms: F-PUB = `disease-models/wwox/research/fulltext_dossiers/PMID33914858.md` (Repudi 2021 Brain; S-KO = Syn1-Cre neuronal deletion, line 16); F-214 = `.../brainstorm_20261116/adv214_gsk3b_tau_held_tables_sci_20261124/RESULT_ADV214_...md`, per-table verdict table; F-298 = `.../adv298_functional_vs_structural_myelin_it_20261128/RESULT_ADV298_IT_20261128.md`, lines 28-46; F-ST = `fulltext_dossiers/PMID42397075_partial_locators.md` (Steinberg 2026 Brain); F-142 = `.../adv142_baseline_five_metric_sci_20261121/RESULT_ADV142_...md` table rows 1a-5a; INV-03 = `ranking_it8_p9_20261029/investigations.tsv`, row INV-03.

## 1. The table

### RP-016 | T-type calcium blocker versus general seizure suppression
- C1: ABSENT; no held measurement of a T-type blocker in any human null-like line or organoid; row RP-016 outcome (2026-11-15 SCI) holds only non-Wwox channel rows (efonidipine on Cav3.1: one abstract-level row and one mutant-channel row at a stated concentration, figure omitted).
- C2: ABSENT; no held line applies the row to Q230P; row RP-016 all fields.
- C3: ABSENT; same; row RP-016 all fields.
- C4: ABSENT; same.
- C5: OBTAINED; a T-type blocker suppressed the late phase of the provoked seizure score in the null mouse, one experiment, genotype specificity not established by an interaction; INV-03 (field "WWOX-system"), unit (animals) not printed in the row text I read. Row RP-016 next_action (ADV 2026-11-20) names wild type as the developmental control and states "no genotype-by-treatment contrast on that readout".
- C6: ABSENT; no neuron-specific model readout under a T-type blocker in the row; the row's design adds a "bridge slice panel" whose genotype I did not open (row RP-016 next_action, ADV 2026-11-20).
- C7: OBTAINED in non-Wwox preparations (Cav3.1 channel rows, Tanaka 2010 abstract-level, Hara 2020 mutant channel; frequency-dependence of block, Masumiya 2001, a 500-fold range; Cav3.3 and hERG/QT absent after two routes); row RP-016 outcome 2026-11-15 SCI. Replicate unit not stated in the row. Transfer step for the whole row: channel isoform, species and cell type to Wwox-null brain.

### RP-017 | neuron-dependent versus OPC-intrinsic myelin explanation (X1, INV-06)
- C1: ABSENT for any myelin or oligodendrocyte-lineage measurement; the row cites human material only as week-15 WWOX-null organoids from the Codex lane (bulk receptor-gene transcripts, allele line and unit not stated in the row; engineered status not stated) and as organoid transcripts for the ganaxolone question; row RP-017 next_action, ADV 2026-11-23T09:36Z. The only oligodendrocyte-lineage number in Steinberg 2026 is in external public data (F-ST, line 496).
- C2: ABSENT; no held line applies the row to Q230P.
- C3: ABSENT; same.
- C4: ABSENT; same.
- C5: OBTAINED; Suppl Fig 7F wild type against null: CC1 188.8 against 93.6, PDGFRa 56.7 against 87.6, three sections, n = 3, unit ambiguous; Cheng 2020 Tc-MEP 3-week global KO (amplitude 11.8 against 59.2 uV, latency 2.44 against 1.39 ms; animals); single-nucleus reading: one dataset per genotype, animal number not stated, nuclei are not replicates (row RP-017 next_action, ADV 2026-11-28 ADV-337 note; ADV 2026-11-25 ADV-247 and ADV-285 notes).
- C6: OBTAINED; S-KO (Syn1-Cre) myelinated axons per field 55 +- 35 against 180 +- 40, g-ratio higher, CC1 2-fold lower, n = 3 per genotype, P17 (F-PUB lines 27-31); WWOX loss in S-KO is reduced, not absent (immunofluorescence about 43 to 11 display units; row RP-017 ADV 2026-11-28 ADV-337). Nestin-Cre N-KO Suppl Fig 5G: myelinated axons per field 145.0 against 37.7 by plotted points, n = 3 per genotype in the legend but points are not animals. Callosal N1 latency longer in the neuronal KO, 8 slices from 6 animals against 8 from 5, P13 to 17 (row RP-017 ADV-285 note).
- C7: glial-restricted nulls GFAP-Cre and Olig2-Cre, weight and lethality, n 8 to 11 per arm (Repudi 2021 Fig 1J-O, row RP-017 ADV 2026-11-23 ADV-192 line). Adjacent non-Wwox: Wang 2025 BAF155 OPC deletion (P14 MBP area n = 5 mice, g-ratio n = 3); Peiro-Moreno 2026 myelin fed to rat primary cultures (n = 15 cells, three cultures); Prakash 2026 XDP; ganaxolone adult focal-lesion precedent. P47T hippocampus whole-tissue transcript contrast (no isolated microglia; ADV 2026-11-23T09:36Z).

### RP-018 | integrated stress response / eIF2B direction (INV-02)
- C1: TRANSFERRED; the row's logic requires ISR evidence in WWOX-deficient neural cells; held evidence is non-Wwox; the scoring of an eIF4E/mTOR-dependent against canonical signature in WWOX-deficient neural RNA-seq is "NOT started", gated by E-MTAB-14792 (not before 2026-12-06). Transfer steps: protein (eIF2B/ATF4), species, cell type, assay (row RP-018 next_action, ADV 2026-11-22T11:36Z).
- C2: ABSENT; no held line applies the row to Q230P.
- C3: ABSENT; same.
- C4: ABSENT; same.
- C5: ABSENT; no ATF4, eIF2-alpha-P or eIF2B readout in the null mouse; only a glucose history is held and the row calls the link weak and "not a WWOX effect" (row RP-018, ADV 2026-11-22T04:20Z, DECISION and glucose sentence).
- C6: ABSENT; same.
- C7: OBTAINED in adjacent non-Wwox models: VWM mouse N208Y against WT, drug-maintained, group level across distinct preparations (sterol ratios about 0.81, 0.77; label synthesis about 0.76, 0.77; ADV-160); Hochbaum 2024 T3, adult male mice n = 4 per condition (animal unit inferred; test unit pseudocells); Chen 2025 MEFs and mouse ES cells, 3 experiments, wells as the test unit; one 2025 preprint phosphomimetic S540E (abstract level only). Row RP-018 next_action, dated lines ADV-160/161/168/169 and IT 2026-11-25.

### RP-019 | parvalbumin population and circuit change (PV not a target on held data)
- C1: ABSENT; the interneuron-cluster question in the human KO organoids is "untestable by bulk" and the Brain 2026 clusters are dorsal with no interneuron cluster (row RP-043 outcome, ADV-142; F-142 row D); no human PV measurement is held.
- C2: ABSENT; no line applies the row to Q230P.
- C3: ABSENT; same.
- C4: ABSENT; same.
- C5: OBTAINED for one PV count, Hussain 2019, no denominator (row RP-019 next_action, ADV-085 first pass; model class of that paper not printed in the row, see section 3); blood chemistry in the systemic null at P18 only (CLAIM 036, n 3/3/4; row RP-019 ADV 2026-11-28 note).
- C6: OBTAINED; GSE158684 hippocampal nuclei, Syn-Cre deletion, one pooled specimen per genotype, 46 control and 58 knockout inhibitory nuclei, Pvalb detected in 1 against 2, no value, no test (row RP-019 next_action; F-214 table; `repurposing_10h_scientist-b_20261022d.md`, GSE158684 line); P17 bulk RNA-seq S-KO against control, cortex plus hippocampus pooled 6 v 6, Pvalb log2 -0.75, adjusted P 0.034 (row RP-019 ADV 2026-11-28 note). Transcript level only; nuclei are not replicates (row ADV 2026-11-25 ADV-247).
- C7: P47T knock-in serum chemistry (PMID 36828035, Suppl Table 2, n 9/16/16 serum samples, all ns; draw age and fasting not printed) (row RP-019 ADV 2026-11-28 ADV-330). Adjacent non-Wwox: Dirkx 2026 human iPSC NGN2 neurons, KCNQ2 variant G290D against isogenic control, patch cells 25 against 38 (lower early only); Fazio 2026 Kcnq3 +/- and -/- mouse thalamus, 8 cells per group from 3 or 4 mice. Mouse cortical-interneuron detection fractions, aggregate unit, no per-animal replication (row ADV 2026-11-21 ADV-157).

### RP-023 | genetic suppressor screen in a Wwox-null background (I21)
- C1: ABSENT; the screen is specified for MEF or neuronal screening in a Wwox-null background; no human null-line screen is held and the operator question about a collaborator is open (row RP-023 next_action).
- C2: ABSENT; the design is a null background, no line applies the row to Q230P.
- C3: ABSENT; same; applies to G137E only if G137E is null-like (see section 2).
- C4: ABSENT; no nonsense or frameshift line named.
- C5: ABSENT as a screen result; null mouse enters only as the source of the transcript readouts and of the pup brief sizing sentence (row RP-023 outcome, ADV-144; per-arm numbers are a planning estimate, not a measurement).
- C6: OBTAINED at transcript level for Ldha and Ldhb in excitatory nuclei of "both held sets": one animal or pool per arm in the S-line set; the PV-Scn1a neocortex set (3 v 3) is non-Wwox (row RP-023 next_action, SCI 2026-11-17). Whether "S-line" is the Syn1-Cre line is not stated in the row (section 3).
- C7: OBTAINED in fly: the one existing genetic hit, Ldh lowering (PMID 42909904 Fig 5E), vials, has no Wwox-intact or Ldh-alone arm and the double-RNAi arm reaches or exceeds control; label "NON-SPECIFIC OR UNTESTED"; the lactate rise is amyloid-conditional (Fig 5C) (row RP-023 next_action, ADV 2026-12-01). Transfer step to mammalian neurons: species, cell type, amyloid context.

### RP-038 | ErbB4/NRG1 handle in PV interneurons
- C1: OBTAINED, engineered knockdown (not knockout): hNPC shWWOX, GSE126075, one sample per genotype per stage, one shRNA population per arm in one cell line; the deposit "cannot carry an ERBB4 comparison" (WWOX not lower in the silenced progenitor sample); protein never measured (row RP-038, ADV 2026-11-22T23:15Z ADV-185; ADV 2026-11-25 ADV-247). Zeng 2024 hNSC WWOX-silenced proteome (total protein, ERBB4 not listed in the row; F-214 table).
- C2: ABSENT; no held line applies the row to Q230P.
- C3: ABSENT; same.
- C4: ABSENT; same.
- C5: ABSENT; no ErbB4 protein or phospho-ErbB4 measurement in any Wwox-deficient neural cell is held (row RP-038, ADV 2026-11-25 ADV-263). H-ADV-1 "Wwox-KO snRNA pseudobulk" Erbb4 -16% and -13% in interneuron-like nuclei: the Cre line is not named in the row; the held single-nucleus deposit GSE158684 is a Syn-Cre set (F-214; section 3).
- C6: OBTAINED if the pseudobulk is GSE158684 (C5 note): one pooled specimen per genotype, nuclei not replicates; Erbb4 change not decided at protein level (row RP-038 ADV-247 line). GSE158682 bulk cortex neuron-restricted deletion 4 control / 3 KO, RNA only (F-214).
- C7: OBTAINED, P47T knock-in bulk RNA-seq, 5 against 5 per region, four regions, Erbb4 log2 -0.24, +0.08, -0.13, +0.08, FDR >= 0.4: "no clear Erbb4 change (absolute log2 up to 0.21)", point mutant not a null (row RP-038 ADV-187 correction and ADV-239). Adjacent: Sun 2016 mice P27 to P31, n = cells (row IT 2026-11-25); Aqeilan 2007 556 breast tumours, one WT MEF clone against three null clones, no quantification (row ADV 2026-11-22T23:03Z); NRG1 peptide benefit in adult rodent models by intraventricular delivery (outcome 2026-11-21).

### RP-043 | human organoid benchmark (Steinberg 2026) and the PV/inhibitory question
- C1: OBTAINED; engineered WWOX-KO organoids (week 7 cell-attached neurons WT 30, KO 30; GSE156243 bulk 15 weeks, 2 control / 4 KO organoid samples) and patient-derived WOREE lines (two lines: WSM S, LM-iPS; week 7 neurons 24 and 14; week 16 regions 40 from 6 organoids pooled over genotype) (F-142 rows 1a, 1b, 4a; F-214 table). Allele identity of the WOREE lines is not stated in the held text I read (section 3).
- C2: ABSENT; the SCAR12 lines are named only as "relatively milder disease" (F-ST line 507) and no allele is named; Q230P is not tied to them in any file I read.
- C3: ABSENT; no line applies the row to G137E.
- C4: ABSENT; allele not stated for WOREE (section 3).
- C5: ABSENT; mouse enters only as the Wwox-null OPC preprint pointer (row RP-043 ADV-162 note, not read).
- C6: ABSENT; the AAV9-SynapsinI-WWOX construct is a neuron-promoter rescue in organoids (row RP-043 opportunity, 2026-11-21 correction), not a neuron-specific mouse.
- C7: SCAR12 patient-derived lines (two: WPM D, WPM S; week 7 neurons 21 each; week 16 regions 30 from 3 to 6 organoids pooled). Adjacent: SCN2A GoF and LoF organoids, one line per genotype, organoids 8/16/16 (ADV-191); mESC organoids with clone analysis (ADV-179); DR-D01-001 restoration row n 4, 4, 6, 7 organoids against 6, 11, 24, 15 plotted points (ADV-284). Unit: neurons, regions or organoids as in F-142; never animals.

### RP-047 | genotype-by-compound factorial with measured compound
- C1: ABSENT as a compound-arm measurement; the row names "human WWOX-knockout organoids with network recordings" as a candidate host, with the baseline organoid data held under RP-043 and none with a drug arm (row RP-047 decision; F-214).
- C2: ABSENT; no line applies the row to Q230P.
- C3: ABSENT; same.
- C4: ABSENT; same.
- C5: OBTAINED for lithium only: one provoked-seizure assay, suppression in wild-type, heterozygous and knockout alike, "not shown on-mechanism" (F-214 "What lithium's result means now"); no concentration or measured compound level; the row asks for the measured level and none is held.
- C6: ABSENT; "slice from neuron-specific ... Wwox mice" is a named candidate preparation, "nobody holds the preparation inside LEGEND" (row RP-047 next_action).
- C7: "hypomorphic" mice (P47T) named as a candidate host; no compound arm held; GSK3B-Tau limb: no held table has a phospho-protein measurement in WWOX-deficient material (F-214 answer first). Replicate unit planned: three animals or lines per arm (row next_action); not an observation.

### RP-049 | functional (conduction) versus structural myelin readouts
- C1: OBTAINED as single-patient evoked-potential rows (class count: 11 rows with an evoked-potential or nerve-conduction measure; 5 with a stated abnormal direction, of which 3 are patient VEP or BAEP, no values; 6 abnormal and 5 normal in the patient set; no author attributes an abnormal one to myelin) (F-298 lines 28-46). Allele class of those patients not stated in the file portions I read (section 3).
- C2: ABSENT; no row names Q230P.
- C3: ABSENT; same.
- C4: ABSENT; allele class of patient rows not recorded here (section 3).
- C5: OBTAINED; Cheng 2020 Tc-MEP, latency 2.44 +- 0.37 against 1.39 +- 0.13 ms, Fig 2c, supramaximal stimulus, 3-week global KO; heterozygote 2.13 +- 0.22 ms n = 5 against n = 10 (row RP-049 ADV 2026-11-28, SEM per legend; unit "n" not stated as animals in the row). Not a callosal velocity (no distance).
- C6: OBTAINED; Repudi 2021 callosal N1 latency longer in the neuronal KO, but "does NOT print a conduction slowing" (one distance, no stimulus-response curve) (row RP-049 next_action, ADV-314; row RP-017 ADV-285 note gives 8 slices / 6 animals against 8 / 5, P13 to 17). The N2 contrast is "NOT DECIDABLE" (ADV 2026-11-28 20:2xZ line).
- C7: Adjacent non-Wwox: cuprizone mouse callosum (PMID 31140740) counterexample; Crawford 2010 EAE callosal slice; 7 structure-and-conduction sources from 7 laboratories, no rank agreement (rho -0.32 to +0.07) (row ADV-312/313).

### RP-055 | Src-family kinase lowering as a protein-directed lever for WW1-retaining missense alleles
- C1: N/A; the lever acts on a protein; a null-like allele has no WW1 target (row RP-055 opportunity "WWOX missense alleles that may retain a WW1 domain").
- C2: TRANSFERRED; the row says "Q230P keeps the question" (row RP-055 next_action); no Tyr33 or Src measurement is held in a Q230P protein. Transfer steps: allele class and protein (wild-type WW1 phosphorylation data to a missense protein), assay (co-IP and in vitro affinity to cells). The only held Q230P measurement is abundance, protein not detected in patient fibroblasts, soluble lysate (Johannsen 2018, as carried in ADV-356 RESULT line 24; not about Src).
- C3: TRANSFERRED, conditional; "not moot until the RNA outcome of c.410G>A shows G137E to be null-like" (row RP-055 next_action); no measurement; step: allele class (G137E RNA unknown) and protein.
- C4: N/A; no protein-directed target named (row text does not discuss a retained WW1 in truncations).
- C5: N/A; no WW1 protein-directed target in a null.
- C6: N/A; same.
- C7: OBTAINED in non-allele preparations: Tyr33 phosphorylation by cell co-IP inference (2004) against an in vitro affinity decrease (2020), opposite sign; binding of Src-family and ACK1 compounds (saracatinib; dasatinib and bosutinib not independent chemotypes) (row RP-055 opportunity; IT11 P2.4). Replicate unit not printed in the row (section 3).

## 2. Premise lost if the RNA of c.410G>A is aberrant (null-like) / kept if normal / class-independent

- RP-016: class-independent; the question is whether a T-type blocker's seizure signal is WWOX-specific, a null-mouse comparison that does not use G137E.
- RP-017: class-independent as a statement about the null and neuronal-null mouse; for G137E it extends to that allele only if the RNA is aberrant (null-like), and is not applicable to a folded protein without a residual-function step.
- RP-018: class-independent; the ISR comparison reads any WWOX-deficient neural preparation.
- RP-019: class-independent; PV state and the blood-chemistry confound are from null and neuronal-null mice; extends to G137E only if null-like.
- RP-023: premise kept for G137E only if the RNA is aberrant (null-like): the screen is built in a Wwox-null background; for a normal-RNA folded G137E the null background is not the allele.
- RP-038: class-independent; the open premise (less ErbB4 without WWOX) is unmeasured at protein level in every class.
- RP-043: class-independent for the identity-versus-trajectory wording; the organoid benchmark applies to G137E only if null-like.
- RP-047: class-independent (a factorial design); the choice of host preparation depends on the allele class and on the RNA outcome.
- RP-049: class-independent; the slope readout reads myelin and conduction in any Wwox-deficient preparation.
- RP-055: premise lost if the RNA is aberrant (null-like), because no WW1-retaining protein is left to target; kept if normal; Q230P keeps the question regardless (row RP-055 next_action).

## 3. Cells I could not decide

- RP-016 C5 and C6: unit of the provoked-seizure experiment, and the genotype of the bridge slice panel, are not in the row text; INV-03 field does not print the unit.
- RP-017 and RP-043 C1: allele identity of the WWOX-null organoids (week-15, Codex lane) and of the WOREE/SCAR12 lines is not in the held text I opened, so C2 and C4 for organoids stay ABSENT rather than known-not-applicable. A held file on the lines' variants would change C2 (if SCAR12 lines carry Q230P) and C4.
- RP-019 C5: the genotype of Hussain 2019's single PV count is not printed in the row.
- RP-023 C6: "S-line set" not defined in the row; I read it as the Syn-Cre line but did not open `RESULT_5_UNREAD_GENES_SCI.md`.
- RP-038 C5/C6: the Cre line of the "Wwox-KO snRNA pseudobulk" (H-ADV-1) is not named in the row; split between C5 and C6 undecided.
- RP-049 C1, C2, C4: allele class of the patient evoked-potential rows is not in F-298 lines 28-46; the 3 patient rows with a stated abnormal direction cannot be assigned to a class.
- RP-049 C5: unit of n in Cheng 2020 (animals assumed, not printed in the row).
- RP-055 C7: replicate units for the 2004 co-IP, the 2020 affinity assay and the binding results were not read (README `ack1_it11_p24_20261031` not opened).
- RP-016 C7, RP-018 C7, RP-019 C7: replicate units come from dated notes and some are printed only as SCI's figure reading in the sources (not re-checked).

## 4. Process facts

- Read in full by `dumprow.py`: the rows RP-016, 017, 018 (truncated at about 12,300 characters, whole row seen), 019, 023, 038, 043, 047, 049, 055. For RP-018 and RP-019 the middle portion (characters 6,000 on) was printed in a second call; the first 6,000 were read in the first call. No part of a row was left unread.
- Held files opened: `PMID33914858.md` lines 1-50 (via grep, S-KO lines 16-33 shown); `PMID42397075_partial_locators.md` (grep-driven, about 20 lines); `.../adv142_baseline_five_metric_sci_20261121/RESULT_ADV142_...md` (grep, table rows 1a-5a and summary lines 6-13); `.../adv214_gsk3b_tau_held_tables_sci_20261124/RESULT_ADV214_...md` (first 40 lines); `.../adv298_functional_vs_structural_myelin_it_20261128/RESULT_ADV298_IT_20261128.md` (grep lines 12-46); `.../adv356_mdt15_sci_20261201/RESULT_ADV356_SCI_20261201.md` (grep lines 1-47 of Q230P and G137E rows); `.../leap_sci_20261116/ADV_HYPOTHESES_PRETEST_SCI.md` (grep, H-ADV-1 line 12, 43); `repurposing_10h_scientist-b_20261022d.md` (one GSE158684 line); `ranking_it8_p9_20261029/investigations.tsv` row INV-03 (one grep, first 1,800 characters of the line). Per row at most three held files per the brief: RP-017 and RP-019 used `PMID33914858.md`, F-214 and one scientist-b line; RP-043 used the two Steinberg-related files; RP-049 used F-298; RP-016 used INV-03.
- Not opened: any Codex or SCI_CODEX folder (the Codex lane statements are carried in ADV notes in the rows only); `continuous_compounds/clemastine/callosal_propagation.md` cited by RP-049; `RESULT_5_UNREAD_GENES_SCI.md`; `RESULT_ADV213_UNMAPPED_PHENOTYPES_SCI_20261124.md`; `ack1_it11_p24_20261031/README.md`; any PDF, supplement or figure of any paper; the two large registries were not grepped (CLAIM 036 and the ADV-356 Part statements are quoted only through the row notes and the ADV-356 result).
- Not done: no PubMed resolution call was needed; no external contact; no dose or concentration figure is reproduced (one channel-assay concentration and one drug concentration printed in sources are "figure omitted"). No patient number, age or case narrative is given: patient rows are counted as a class only.
- Epistemic labels: the OBTAINED, TRANSFERRED and ABSENT calls are readings of dated row notes, not of the underlying papers; "ABSENT" means no held line in the row text or the opened files, not that nothing exists.
