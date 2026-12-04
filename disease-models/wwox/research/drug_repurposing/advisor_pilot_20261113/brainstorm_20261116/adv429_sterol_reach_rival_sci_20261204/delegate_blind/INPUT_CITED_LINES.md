# Cited lines (verbatim extracts; the file and line range stand before each block)

## [1] ADV-423 matrix: class definitions, L04 and L08 cards
[MATRIX_STRATEGY_BY_ALLELE_CLASS_ADV423.md lines 21-23]
**Class columns** (the cohorts print only coarser classes; see limits): **DEL** null by deletion (whole-gene or multi-exon genomic deletion; no protein); **NSN** nonsense, predicted NMD-sensitive (23 of 32 held single-nucleotide stop alleles, plus 1 borderline; a position-rule prediction, NMD never assayed in WWOX); **NSE** nonsense, predicted NMD-escape (8 of 32, all exon 9); **FS** frameshift; **SPL** splice-site; **MWW** missense in a WW domain (the held example is the P47T knock-in line); **MSD** missense in the SDR domain (held examples: Q230P, P252A, P282A; G137E is an exon-edge case gated by line L01); **OTH** other (in-frame deletion or duplication, start loss, non-coding); **ANY** (not an A/C/X/U code, not counted) the line's rationale against the allele: **I** independent of the allele by mechanism; **IC** independent by mechanism but with class conditions in the cells; **D** allele-directed (acts only where its cell is not X). In-class evidence for DEL is defined as none by construction: the only deletion preparations held are the mouse nulls and the engineered human null, which carry no human allele.

**Published aggregates used (not recounted; ADV-415).** Replicate unit one patient, human, three series that do not share patients: pooled class sizes in the six fixed outcome cells are missense/missense 7 to 11, null/null 10 to 16, missense/null 7 (denominators of the pooled cells); the in-frame class (PIA supplementary table 1) is 6 patients and is kept apart. These classes are syntactic (variant type as coded), not measured function, and they pool deletion, nonsense, frameshift and splice into "null" (as the 2026-09-21 census also found). They are context for how thin each column is; no code in the grid depends on them.
[MATRIX_STRATEGY_BY_ALLELE_CLASS_ADV423.md lines 56-56]
**L04 AMPAR antagonist, myelination arm (reach 7; evidence 2).** Rests on the myelin deficit of the neuron-specific mouse and on AMPAR-dependent OPC differentiation; coded C in every class, DEL included, whereas L03 codes DEL A: the premise of L03 (hyperexcitability; drug-resistant epilepsy named in 11 of 11 null/null patients, ADV-415 pooled aggregate) is published in the class, the premise of L04 (a myelin deficit) is not (RP-054 note and ADV-417: no myelin by class in any series read; thin corpus callosum, a proxy, named in 5 of 11 missense, 14 of 15 null and 6 of 7 missense/null patients, ADV-415 pooled aggregate; an independent series reproduced the direction only: missense 3 of 4 against null 13 of 15, interval -0.58 to +0.20, RP-054 note on ADV-417). Evidence: Wwox neuron-specific mouse myelin deficit at P17 by electron microscopy, 3 mice per genotype per field (Repudi 2021 Brain, PMID 33914858); a held myelin-stage contrast in the same direction in Wwox deficiency and in an acquired kainate injury model, recalculated independently (computational, not a drug; `cycle_20261123/README.md` line 33 pointer; not opened further). Counter (ADV-405 brief, section 13, with depth labels): genetic removal of AMPAR subunits from the OPC lineage lowers differentiated-cell density about 26 percent at P14, progenitors unchanged (Kougioumtzidou 2017, PMID 28608780, body; mouse, 14 per group); an AMPA/kainate blocker in P8 cortical slice cultures changes neither cell number nor myelin protein (Hamilton 2017, PMID 27796063, body); no effect on normal maturation in vivo and in vitro (Follett 2004, PMID 15128855, abstract); adult remyelination under a local AMPA blocker worse (Gautier 2015, PMID 26439639, body; different age and model); a preterm-rabbit haemorrhage model with myelin protein up and no healthy treated group (Dohare 2016, PMID 26985043, abstract); and in the opposite direction progenitor percentage and BrdU labelling up under a non-NMDA antagonist in P6 rat cerebellar slices (Yuan 1998, PMID 9655812, abstract). Net: the held independent evidence on a blocker's effect on healthy or deficient OPC lineage is flat, mixed in sign, or from injured tissue; no WWOX-deficient datum on a blocker.
[MATRIX_STRATEGY_BY_ALLELE_CLASS_ADV423.md lines 64-64]
**L08 sterol and 24S-HC add-back (reach 7; evidence 1).** Coded C in every class with a premise carried from the null: MSD C (recoded from U after the blind reader) because the supply premise is unmeasured in every class and no sterol datum of any kind exists for an SDR missense. Evidence is RNA only: Sqle log2 change knockout minus control negative in four mouse deletion contrasts (-0.25 to -1.13, TPM, 2 to 4 animals per arm; the cortex set at P17, the age of the other contrasts not printed at the locator or juvenile by the held note) and in the engineered human null organoids (-0.15, CPM, 2 versus 4 libraries), and **positive in the adult P47T knock-in in three forebrain regions (+0.19, +0.27, +0.32, CPM, 5 versus 5 animals, 150 to 280 days)** (ADV-372 decision 2; held `continuous_compounds/soticlestat/regional_alleles.tsv`, Codex-owned, read only). Counter: the supply-limitation step is measured in no column; allele and age are confounded; units differ. MWW coded C, not X: the held sign says the premise is not supported there, but RNA is not flux and one knock-in is one allele. This is the one cell where held data, not construction, say the premise depends on the class. In-class: the P47T RNA (MWW).

## [2] ADV-352 result: decision and recompute table
[RESULT_ADV352_SCI_20261130.md lines 1-34]
# ADV-352: check of the external report MDT_13 (GSK-3beta, Fbw7, SREBP-2, ketones, myelin) (SCI, 2026-11-30)

Hypothesis level. Not medical advice. Reference genotype class only; no dose, ratio, regimen or exposure figure and no individual-level detail. The report (sha256 0227ccf54c55cf90ce68fe0cac665576bad26b1a439a4aa24c169a6b3090aa04) is an external reference case, never ground truth. Its Monte Carlo outputs, flux control coefficients, probabilities, animal numbers and effect-size multipliers are its own constructions from other systems and are not used here; the report itself states that none is an observation. Its clinical practice point on a diet for infants is NOT imported. Lists, criteria and predictions were committed before any new value (`PREDICTIONS_ADV352_FIXED_BEFORE_ANY_NEW_VALUE.md`, f0185ade2); not blind to ADV-351.

## 0. Decision first

1. **No node qualifies today as a dual-arm (seizure and myelin) target in WWOX.** GSK-3beta is the only one with a WWOX seizure datum (lithium, provoked seizures, germline null mice, one laboratory); none has a WWOX myelin datum for a treatment.
2. **The GSK-3beta to Fbw7 to SREBP-2 chain is a hypothesis with published support for pieces in other cells, not a measured WWOX route.** The report missed the closest brain study (PMID 38719751) and missed that in oligodendrocytes Fbxw7 also degrades MYRF and limits mTOR.
3. **The report is internally inconsistent on sign.** Its synthesis arm needs high GSK-3 (Wnt output low) to destroy SREBP-2; its ApoE arm takes from PMID 42684886 that Wnt ON suppresses APOE (and raises SREBF2). Both cannot act through one pool in one cell without a further assumption (section 3, link e).
4. **The deposits cannot decide the mechanism.** The frozen "SREBP-2-type" criterion is met formally (4 of 5 contrasts), but mouse bulk also lowers the lipogenic (SREBP-1-type) list, cortex more than the SREBP-2 list. Specificity rests mainly on the organoid, where the SREBP-2 score follows the neuron panel library by library. No transcript shows protein degradation.
5. **Proposal to ADV: a dated note only** on UNIT_C v2.2 / RP-054 (add-on readings in the same preparation, section 7). No new row, no card or ranking change.

## 1. Own recompute on the held deposits (animals for mouse bulk, libraries for organoid; own code and a blind delegate agree)

Rank-biserial of each set against all other filtered genes (negative = lower in knockout); rank = position among all sample-label reassignments.

| Contrast (control v knockout) | SREBP-2 targets (20) | lipogenic SREBP-1 list (10) | difference, rank | SREBP-2 non-synthesis (4) |
|---|---|---|---|---|
| cortex, Synapsin-I deletion (4v3) | -0.47, 4/35; 19 of 20 down | -0.69, 2/35; 10 of 10 | +0.22, 28/35 | -0.48 |
| hippocampus, same deletion (2v3) | -0.55, 3/10 | -0.19, 3/10 | -0.36, 3/10 | -0.54 |
| hippocampus, Nestin deletion (2v2) | -0.71, 1/6 | -0.49, 1/6 | -0.22, 2/6 | -0.69 |
| hippocampus, global null (3v2) | -0.60, 1/10 | -0.29, 2/10 | -0.31, 2/10 | -0.22 |
| human organoid (2v4) | -0.53, 2/15 | -0.19, 4/15 (8 genes; -0.07 if SCD is mapped, a deviation) | -0.34, 3/15 | -0.07 |

- No set difference reaches its label floor: the contrast between the two programmes is not established at the replicate unit.
- The SREBP-2 list overlaps the 19 sterol genes already known to fall (ADV-351); it is not an independent confirmation.
- Single genes, log2 knockout minus control, order cortex / hippo S / Nestin / null / organoid (`results/gene_effects.tsv`): Srebf2 -0.68 / -0.36 / -0.15 / -0.35 / -0.17; Srebf1 -0.58 / -0.32 / +0.02 / -0.01 / -0.17; Fbxw7 -0.22 / -0.41 / -0.14 / -0.05 / -0.24; Gsk3b -0.28 / -0.20 / +0.04 / +0.05 / +0.04; Insig1 -0.48 / -0.44 / -0.47 / +0.10 / -0.14; Scap flat except +0.43 (Nestin); Mbtps1 -0.19 / -0.99 / -0.26 / -0.62 / +0.62. No transcript sign of raised GSK-3 or Fbw7.
- Beta-catenin target transcripts (a proxy of Wnt output, not of GSK-3 activity): Axin2 -0.73 / -0.65 / +0.15 / -0.25 / +0.94. No consistent sign.
- Organoid, six libraries: SREBP-2 score against neuron panel r 0.98 (0.94 after removing genotype means), against astrocyte panel -0.38 (-0.84). Lineage or maturity is not excluded.
- Composition only (nuclear class shares, control profiles; one pool per arm): predicts median -0.11 (SREBP-2 list) and -0.02 to -0.05 (lipogenic) against -0.81 and -0.54 in hippocampal bulk, under one fifth. The delegate's own rule gives -0.15 and -0.10. This bounds a share-only effect from nuclei; it does not show the rest is within-cell regulation.
- Nuclei per class: set shifts are tiny (mean rank-biserial about 0.05 or less in size); Srebf2 detection falls in excitatory (0.42 to 0.26), astrocyte (0.30 to 0.20) and committed/newly formed nuclei (0.22 to 0.12), not in OPC or oligodendrocyte nuclei. Descriptive only.

**Which of the four readings fits.** "Lower nuclear SREBP-2 by degradation": NOT TESTABLE FROM THE DEPOSIT. "Lower SREBP-2 transcript": observed (all five), compatible with degradation plus autoregulation and with lower transcription alone. "Composition": a small part. "Lineage maturity": not excluded (organoid). A GSK-3/Fbw7 route acting on both SREBP isoforms would predict both lists to fall: seen in three of four mouse contrasts, not in the organoid by the frozen threshold (-0.19 against -0.2).


## [3] ADV-352 set_statistics.tsv (all rows)
contrast	set	n	n_down	median_log2	rank_biserial	label_rank_rb	label_rank_median	labelings
cortex_S	SREBP2_TARGETS	20	19	-0.477	-0.471	4	2	35
cortex_S	SREBP2_NOT_SYNTHESIS	4	4	-0.517	-0.482	5	3	35
cortex_S	SREBP1_LIPOGENIC	10	10	-0.637	-0.687	2	2	35
cortex_S	EXAMPLE_SREBP2	4	4	-0.614	-0.755	6	5	35
cortex_S	EXAMPLE_SREBP1	3	3	-0.545	-0.586	4	2	35
cortex_S	rb_SREBP2_minus_SREBP1_LIPOGENIC				0.216	28		35
hippo_S	SREBP2_TARGETS	19	19	-0.807	-0.549	3	1	10
hippo_S	SREBP2_NOT_SYNTHESIS	3	3	-0.807	-0.544	3	1	10
hippo_S	SREBP1_LIPOGENIC	10	9	-0.537	-0.190	3	1	10
hippo_S	EXAMPLE_SREBP2	4	4	-0.863	-0.601	3	1	10
hippo_S	EXAMPLE_SREBP1	3	3	-0.402	-0.104	4	1	10
hippo_S	rb_SREBP2_minus_SREBP1_LIPOGENIC				-0.359	3		10
hippo_Nestin	SREBP2_TARGETS	19	19	-0.992	-0.708	1	1	6
hippo_Nestin	SREBP2_NOT_SYNTHESIS	3	3	-0.897	-0.687	2	1	6
hippo_Nestin	SREBP1_LIPOGENIC	10	10	-0.563	-0.485	1	1	6
hippo_Nestin	EXAMPLE_SREBP2	4	4	-1.011	-0.761	1	1	6
hippo_Nestin	EXAMPLE_SREBP1	3	3	-0.447	-0.263	1	1	6
hippo_Nestin	rb_SREBP2_minus_SREBP1_LIPOGENIC				-0.222	2		6
hippo_null	SREBP2_TARGETS	19	18	-0.553	-0.599	1	1	10
hippo_null	SREBP2_NOT_SYNTHESIS	3	2	-0.361	-0.216	3	1	10
hippo_null	SREBP1_LIPOGENIC	10	10	-0.302	-0.289	2	1	10
hippo_null	EXAMPLE_SREBP2	4	3	-0.509	-0.417	2	1	10
hippo_null	EXAMPLE_SREBP1	3	3	-0.523	-0.589	1	1	10
hippo_null	rb_SREBP2_minus_SREBP1_LIPOGENIC				-0.310	2		10
organoid	SREBP2_TARGETS	20	17	-0.278	-0.529	2	1	15
organoid	SREBP2_NOT_SYNTHESIS	4	2	0.056	-0.067	7	9	15
organoid	SREBP1_LIPOGENIC	8	4	-0.083	-0.193	4	3	15
organoid	EXAMPLE_SREBP2	4	2	-0.058	-0.205	6	5	15
organoid	EXAMPLE_SREBP1	2	1	-0.154	-0.321	5	4	15
organoid	SREBP1_LIPOGENIC_with_SCD_deviation	9	4	0.024	-0.068	7	9	15
organoid	rb_SREBP2_minus_SREBP1_LIPOGENIC				-0.336	3		15
organoid	rb_SREBP2_minus_SREBP1_LIPOGENIC_with_SCD_deviation				-0.460	2		15


## [4] ADV-160 answer first
[RESULT_ADV160_LIN2025_STEROL_SCI_20261121.md lines 5-9]
## Answer first
1. **They track the same contrast for the chronic genotype contrast, and they do not for the acute withdrawal contrast in the CNS.** Within the 2BAct-maintained state (N208Y against WT, same drug, spinal cord and cerebellum): sterol transcripts are lower, free cholesterol is lower (about 0.81 spinal cord, 0.77 cerebellum) and the labelled de novo fraction is lower (about 0.76 and 0.77). Within N208Y, 2BAct withdrawal (2 to 3 days) lowers the CNS sterol transcripts a little further (z -0.13 cerebellum, -0.42 spinal cord) but free cholesterol (ratio 0.92 spinal cord, 1.02 cerebellum) and labelled synthesis (0.996 and 0.98) do not move. In the same animals' peripheral tissues (kidney, liver, spleen) withdrawal lowers the transcripts by about one z unit. In cultured MEFs, with a hours-scale window, transcripts and labelling both fall on washout (labelled fraction 0.171 to 0.127, n = 3).
2. **Reading (interpretation T for the chronic contrast, D for the acute one):** within this model a transcription readout is a valid directional stand-in for the chronic fall of the cholesterol pool; it is NOT a stand-in for its magnitude or for an acute change, because a transcript can move for days while a slow-turnover CNS pool (the authors' own explanation) and a 2-week label do not. A transcript shift alone, as the pre-registration said, leaves the pool and function claims unresolved; here the pool is measured and agrees for the chronic contrast only.
3. **What it changes for INV-06 (the lipid-synthesis comparator beside the muscarinic one):** it should read a measured pool (absolute free cholesterol by LC-MS with a labelled standard) and a labelled synthesis rate with a window matched to turnover, beside the sterol transcripts, in the same preparation; the transcript must be labelled a chronic-lesion directional readout, not a pool. Bridge to WWOX stays **CONDITIONAL** (see below) and the ONE differentiating observation is named.


## [5] ADV-161 answer first
[RESULT_ADV161_STEROL_SPECIFICITY_SCI_20261121.md lines 5-11]
## Answer first
1. **By the pre-registered rule 3 the sterol set was NOT moved by T3 in any of the three named oligodendrocyte-lineage states** (OPC, Oligo.Enpp6_2, Oligo.Opalin_2): 0 of 19 core cholesterol-synthesis genes and 0 of 7 regulator genes appear in Table S1 for those states, while the T3 responsiveness controls do (Klf9 and Ier5 in OPC; Klf9 and Hr in Oligo.Opalin_2) and the maturation baseline does (Bcas1 and Ugt8a in OPC; Mbp and Enpp6 in Oligo.Enpp6_2; Bcas1 in Oligo.Opalin_2). P1 and P2 held; the rule-3 pattern (S) is met.
2. **That absence is weak evidence, and I do not read it as "T3 leaves the sterol set alone".** Table S1 is a thresholded list (adjusted P below 0.05), and in these nuclei the sterol genes are barely detected: median fraction of nuclei with any counts is 1.6 percent (OPC) and 4.5 percent (oligodendrocytes) for the 19 core genes, none at or above 20 percent, against 70 percent for the myelin baseline in oligodendrocytes (CELLxGENE WMG, T3 and vehicle nuclei pooled; coverage only). The control Hr is itself detected in 0.9 to 3.5 percent and was listed in only one of the three states. A single-nucleus sterol readout in oligodendrocyte-lineage cells therefore has little power to show a T3 effect, with this design (n = 4 animals per condition, a pseudocell test).
3. **One unplanned observation where the genes are detectable (descriptive, post-hoc to the named states):** in the astrocyte state Astro.Aqp4_Gfap (970 nuclei) T3 lowers two core rate-limiting genes, Hmgcr (log FC -0.59, adjusted P 0.0018, robustness -0.875) and Hmgcs1 (-0.35, 0.040, -0.625), in the same state that carries Klf9 and Thrb as T3 targets; no set-A gene is listed in the other astrocyte state (10,771 nuclei) or in neurons. About 0.06 core genes would be expected by chance among 40 listed genes (two or more: about 2 in 1000 for one state, about 4 percent across 21 states). A sterol shift in a tissue or a mixed single-nucleus table can therefore be moved by a thyroid-type signal in an astrocyte state.
4. **Decision for ADV (the question's two parts).** (a) The sterol score cannot be promoted to a discriminator between the ISR-dependent glial-maturation route and a neuron-dependent or ISR-independent route on the strength of this dataset; the dataset does not vary the ISR at all, it only shows that a thyroid-type perturbation did not produce a listed sterol change in oligodendrocyte-lineage nuclei, at low detection. Keep it as an **exploratory marker**, read within a named glial state (the ADV-160 caveat), not as the separator. (b) A neighbouring-programme comparator is needed beside it **only where INV-12 reads a sterol transcript in a preparation that contains astrocytes**; in the neuron plus precursor-cell co-culture the INV-12 row describes, the vehicle arm of the agonist experiment already is that comparator, and the better partner for the sterol readout is the maturation baseline read within state (item 5). No new assignment follows.
5. **The maturation baseline is not unidirectional under T3**: in OPC and Oligo.Opalin_2 Bcas1 rises (+0.33, +0.24) and in OPC Ugt8a rises (+0.46), but in the immature oligodendrocyte state Oligo.Enpp6_2 (428 nuclei) Mbp falls (log FC -1.69, robustness -1.0) and Enpp6 falls (-0.74). A "simple maturation-marker" comparator must be read per state; a pooled marker score would cancel.


## [6] pup brief: lines, arms, readouts
[COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md lines 29-37]
| Line | Cross for the knockout (suggestion) | Earliest documented seizure | Ages in this brief | Margin to documented onset |
|---|---|---|---|---|
| Neuron-targeted (S-KO) | one parent Cre-positive and floxed/wild-type, other floxed/floxed: a quarter of pups are knockouts | P9 (camera, one sentence) | **P6** (before), **P12** (after), **P17** (after, assay validation) | P6: 3 days before; P12: 3 days after; P17: 8 days after |
| Germline null | heterozygote intercross | behaviour "commonly after P12"; spike-wave recorded from P14 | **P7** (before), **P17** (after) | P7: 5 days before P12 and 7 days before P14, **but nothing was recorded below P12** |

**Line identity is not given here.** The alleles, the Cre driver, the genetic background and the supplier are not stated in this brief, because the programme behind it has not read the Methods of the cited papers (their full texts could not be retrieved by the programme on 2026-12-03). The laboratory takes them from the Methods of the cited papers (Section 13) or from their authors; which parent carries Cre is the laboratory's choice.

Transfer steps that this design does **not** take for granted:

[COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md lines 51-60]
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
[COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md lines 66-66]
## 5. The per-animal record and panel
[COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md lines 70-87]
**Weight, glucose and milk-spot are required covariates**, not optional extras: the germline null has low glucose by P14 (null about 95 against wild type about 130 mg/dl at P10 to P11, and null about 58 at P14, the wild-type value at P14 not carried; approximate plot reads from the programme's earlier notes, not re-read for this brief; no value exists below P10), and malnutrition could produce any of the readouts.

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
[COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md lines 121-124]
**Per question** (R1, R2, R3, R4): the primary readout of Section 5, one-sided exact permutation test, in the stated direction, **animal level** (an unpaired exact permutation over all animals of the arm; this is the test whose p enters Holm over the four), with the litter-stratified (paired sign-flip, pairs as in Section 4) test as a confirmation. A question is:
- **PRESENT** if its Holm-adjusted p is at most 0.05, the litter-stratified analysis has the same direction with one-sided raw p at most 0.05, and the animal exclusion rules of Section 5 and the assay validity rules were met;
- **ABSENT** if equivalence is shown: both one-sided tests against the margins -delta and +delta have p at most 0.05, with delta = 0.64 log units for log DI (half of the P17 effect) and a standardised 1.0 for R1, R2 and R4 (a convention, UNCONFIRMED as to relevance), and the assay was valid and not pre-declared underpowered. The standardised margin is taken in units of the blinded pooled SD of the pilot animals of that readout and age, fixed and recorded before unblinding. **Reach limit**: at 8 animals per arm, with a true difference of zero, the chance of showing equivalence at a margin of 1.0 SD is about 0.23 (about 0.54 at 12, 0.74 at 16 and 0.86 at 20 per arm; two one-sided t tests, simulated); for log DI with the margin 0.64 it is 0.76 at an SD of 0.43, 0.23 at 0.64 and 0.04 at 0.85. A question-level ABSENT is therefore expected to be rare at this size, and a question that is not PRESENT will usually be NOT SHOWN; Section 14 lists this as an open design question;
- **NOT SHOWN** otherwise (no pass and no equivalence; read as UNINFORMATIVE for that question).
[COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md lines 126-126]
**Whole cohort** (three categories fixed in advance by the programme behind this brief, against which its outcome will be scored; the programme's own sheet is not needed to run the study): **PRESENT** if at least one question is PRESENT in a valid pre-seizure arm (A1, or B1); **ABSENT** (valid cohort, positive controls pass, no question PRESENT) if no question is PRESENT; this is "not detected at the power stated", **not** equivalence, and the finer grade (all four questions ABSENT at question level, or some NOT SHOWN) is reported alongside; **UNINFORMATIVE** if deletion completeness cannot be shown, if A3 shows no deficit (R3 only; "no deficit" means that the PRESENT test of log DI, one-sided exact permutation in the direction of Section 3 step 4, has raw p above 0.05), if the positive controls fail, or if fewer than 5 knockout-control pairs survive in the pre-seizure arm. **Events on video** apply to the pre-seizure arms only (A1, B1): an animal with any event before harvest is moved to the post-onset class and reported (Section 6), and the arm's outcome then follows the 5-pair rule above; events in A2, A3, A4 and B2 are expected and do not affect the label. How many early events would show that the assumed onset age is wrong (so that the whole arm is relabelled post-onset) is not fixed here: the laboratory states a number before the first harvest, and the satellite arm informs it. The test used is the one of this section (animal-level permutation, Holm over four, at least 5 per arm); the cohort-level forecast reads pSTAT3 as primary with pSTAT1 reported, and the sterol synthesis marker (lathosterol, normalised for neuron number) as R2.

## [7] fulltext dossier PMID21444760, item 4
[PMID21444760.md lines 25-25]
4. **The knockout-mouse sentence cannot be traced to its citation.** The Discussion says the Wwox knockout mouse "has previously been shown to exhibit hypercholesterolemia (39)" and infers raised HDL. Reference 39 is the 2007 Wwox deletion paper; its own Discussion says serum lipids were altered "(data not shown)" and prints no cholesterol value (checked on the rendered page of the local PDF). The companion HDL-genetics paper read in this lot (Saez 2010) describes the same mouse as hypotriglyceridemic and hypocholesterolemic and cites a different paper (the 2008 one). Two secondary descriptions of the null mouse's cholesterol have opposite sign. The 2008 paper's serum chemistry was not re-opened here (its artefacts are not in this checkout), so which description is right is open; what is established is that Leduc's citation does not support its sentence.

## [8] GEO GSE158681 design text (fetched 2026-12-04, public series page)
!Series_title = Understanding the transcriptional changes in Hippocampi of the mutant Wwox mice models
!Series_geo_accession = GSE158681
!Series_overall_design = RNA was isolated from whole hippocampi of the Wwox mutant along with their corresponding controls at P17. Total of 14 samples are analyzed, 7 samples are control. Samples are grouped. WT (n=3) vs KO (n=2), S-Ctrl (n=2) vs S-KO (n=3), N-WT (n=2) vs N-KO (n=2)


## [9] P47T set statistics (computed in this window)
region	n_wt_v_ki	set	n_genes	n_down	median_log2	rank_biserial	perm_rank_ge_obs	perm_rank_le_obs	labelings
PFC	5v5	SREBP2_TARGETS	20	4	0.091	0.450	62	191	252
PFC	5v5	SREBP2_NOT_SYNTHESIS	4	0	0.216	0.725	42	211	252
PFC	5v5	SREBP1_LIPOGENIC	10	4	0.061	0.339	46	207	252
CTX	5v5	SREBP2_TARGETS	20	2	0.206	0.568	46	207	252
CTX	5v5	SREBP2_NOT_SYNTHESIS	4	0	0.276	0.801	9	244	252
CTX	5v5	SREBP1_LIPOGENIC	10	6	-0.124	-0.209	213	40	252
HPC	5v5	SREBP2_TARGETS	19	2	0.102	0.404	92	161	252
HPC	5v5	SREBP2_NOT_SYNTHESIS	3	0	0.181	0.526	86	167	252
HPC	5v5	SREBP1_LIPOGENIC	10	6	-0.082	-0.102	150	103	252
CB	4v3	SREBP2_TARGETS	19	1	0.278	0.609	1	35	35
CB	4v3	SREBP2_NOT_SYNTHESIS	3	0	0.313	0.690	3	33	35
CB	4v3	SREBP1_LIPOGENIC	10	5	-0.012	-0.015	21	15	35


## [10] P47T run facts
duplicate_symbol_rows_collapsed	110
genes_after_collapse	54900
libraries	37
PFC_Sqle_log2_ko_minus_wt	0.175
PFC_corr_sterolset_vs_matureOL_pooled_centred_koonly_wtonly	-0.103 0.127 0.400 -0.100 (n 10; set genes 20, mature genes 11)
PFC_mean_z_diff_sterol_and_matureOL	0.477 -1.331
CTX_Sqle_log2_ko_minus_wt	0.294
CTX_corr_sterolset_vs_matureOL_pooled_centred_koonly_wtonly	-0.673 -0.600 -0.800 -0.300 (n 10; set genes 20, mature genes 11)
CTX_mean_z_diff_sterol_and_matureOL	0.683 -1.149
HPC_Sqle_log2_ko_minus_wt	0.236
HPC_corr_sterolset_vs_matureOL_pooled_centred_koonly_wtonly	0.236 0.224 0.000 0.500 (n 10; set genes 19, mature genes 11)
HPC_mean_z_diff_sterol_and_matureOL	0.270 -0.330
CB_Sqle_log2_ko_minus_wt	0.343
CB_corr_sterolset_vs_matureOL_pooled_centred_koonly_wtonly	0.964 0.964 0.500 1.000 (n 7; set genes 19, mature genes 11)
CB_mean_z_diff_sterol_and_matureOL	1.491 1.400


## [11] tier cells
line	class	T1_RNA	T2_protein	T3_metabolite	T4_function	T5_rescue	note
L08	DEL	H_down	N	N	phenotype_H_link_N	N	P17 mouse x4, 15-week engineered human null; ADV-352 set_statistics
L08	NSN	T	N	N	N	N	carried from DEL; NMD predicted never assayed
L08	NSE	T	N	N	N	N	carried
L08	FS	T	N	N	N	N	carried
L08	SPL	T	N	N	N	N	carried
L08	MWW	H_UP	N	N	N	N	adult P47T 4 regions, set rb +0.40 to +0.61
L08	MSD	T	N	N	N	N	carried; no sterol datum for any SDR missense
L08	OTH	N	N	N	N	N	nothing held
L04	DEL	N	N	N	phenotype_H_link_N	N	EM P17 neuron-targeted; P17 germline-null counts
L04	NSN	N	N	N	N	N
L04	NSE	N	N	N	N	N
L04	FS	N	N	N	N	N
L04	SPL	N	N	N	N	N
L04	MWW	N	N	N	N	N	human proxy thin corpus callosum pooled missense only (ADV-415, ADV-417)
L04	MSD	N	N	N	N	N	same proxy, pooled missense
L04	OTH	N	N	N	N	N


## [12] PubMed 18974271 abstract (retrieved 2026-12-04; PMC returned no full text)
Targeted ablation of the WW domain-containing oxidoreductase tumor suppressor leads to impaired steroidogenesis. Endocrinology 2009;150(3):1530-5. DOI 10.1210/en.2008-1087. Abstract: ...Wwox-deficient mice display impaired steroidogenesis. Mutant homozygous mice are born with gonadal abnormalities, including failure of Leydig cell development in testis and reduced theca cell proliferation in ovary. Wwox-/- mice displayed impaired gene expression of key steroidogenesis enzymes. Affymetrix microarray gene analysis revealed differentially expressed related genes in steroidogenesis in knockout mice testis and ovary. (No cholesterol statement in the abstract.)
