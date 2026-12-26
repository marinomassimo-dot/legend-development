# WOREE | What would a response to pyruvate actually identify?

**Decision.** First compare vehicle, nicotinamide (NAM), pyruvate and both only where initial firing is comparable, recovery fails and pyruvate uptake is measurable. Maintain glucose. Compare each component against the pair on the next evoked response. A gain in ATP alone cannot distinguish oxidation of supplied carbon, redox recycling, a chemical effect in the medium or lower workload. If pyruvate alone restores the response and NAM adds no reproducible benefit despite verified engagement, keep the simpler explanation. These are experimental alternatives in developing WWOX-deficient models. No evidence of pediatric efficacy.

## 1. Challenge the apparent mitochondrial entry defect

**Prediction before checking the new shuttle panel.** The earlier [Mpc1 result](reads.md) prompted a specific rival. A wider loss of the malate–aspartate shuttle (MAS) might reduce endogenous substrate availability before mitochondrial pyruvate entry. We expected a larger relative fall of Mpc1 than Slc25a12 across three P17 excitatory selections. We would redirect the question toward the shuttle if Slc25a12 fell at least as far and all six MAS transcripts were reduced against mitochondrial references throughout. This was an exploratory check after seeing Mpc1, with no concealed study or prospective validation.

**P17 result.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/). One hippocampal pool per genotype. Ratios compare neuronal Wwox loss with control. The three filters reuse nuclei. The first uses exact excitatory marker patterns and depth bands, the second raises the marker requirement, the third adds state and regional marker indicators to the first. The MAS summary divides the geometric mean of Slc25a12, Slc25a11, Got1, Got2, Mdh1 and Mdh2 by that of Sdha, Vdac1, Tomm20 and Ndufs1 in each arm. Mdh2 is excluded from the reference here because it belongs to the test set. No enzyme activity is inferred.

| Source | MPC1/MPC2 | MPC1/SLC25A12 | MAS / mitochondrial reference | MAS members below reference | LDHB/LDHA |
|---|---:|---:|---:|---:|---:|
| P17 excitatory pattern | 0.588 | 0.635 | 0.929 | 4/6 | 0.715 |
| P17 stringent | 0.577 | 0.615 | 0.927 | 4/6 | 0.801 |
| P17 state | 0.649 | 0.720 | 0.950 | 3/6 | 0.773 |
| P17 hippocampal bulk, coding | 2.198 | 0.860 | 0.963 | 3/6 | 0.787 |
| P17 cortical bulk, coding | 1.767 | 1.270 | 0.993 | 3/6 | 0.970 |
| Human cerebral organoids | 0.993 | 0.752 | 0.898 | 4/6 | 0.777 |

**Counterevidence.** The result in selected nuclei passes the stated relative test. Whole-tissue MPC1/MPC2 moves the other way in both [hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), also with all annotated transcripts. Nuclear and bulk measurements sample different compartments and cell mixtures. In [human organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), the geometric KO/control ratio of MPC1/MPC2 is 0.993 (omit one library 0.927–1.036). A [separate assignment rule](reads.tsv) gives 0.883/0.915 ≈ 0.965 using ratios of arithmetic per-million means. Each result reuses the same WiBR3 samples, four KO and two WT. A selective, general MPC1 lesion is poorly supported. A functional MAS limitation remains possible without a coordinated RNA fall.

**Independent age comparison.** In [GSE118697](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE118697), [PMID 36202854](https://pmc.ncbi.nlm.nih.gov/articles/PMC9537523/), two H9 libraries at one month and two at five months, compare early versus late after the [identity match](challenge_state.md). MPC1/MPC2 is 0.578 in GAD-enriched profiles and 0.593 in VGLUT-enriched profiles (188 and 79 matched weight per library). Across four matching choices the range is 0.534–0.593. Earlier stage can reproduce this sign without WWOX perturbation. However LDHB/LDHA runs in the opposite direction from the WWOX contrasts, early/late 1.238 and 2.554. Individual GAD libraries overlap. Libraries differ in age, processing and cell composition. These are separate age references, with no assumption that H9 development equals WiBR3 or P17 development.

## 2. Does the LDH observation point to a shared mechanism?

**Denominator check.** For [WiBR3, PMID 34268881](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/) LDHB/LDHA remains below one on all single omissions (0.660–0.916). Both genes are higher relative to the four mitochondrial genes, 1.204 and 1.549 respectively. In P17 pattern-matched nuclei the corresponding numbers are 0.863 and 1.207. In bulk P17 hippocampus they are 0.713 and 0.906. The quotient can agree while the components disagree. The LDH reaction is reversible. Subunit RNA cannot identify its net direction.

**Regional challenge.** Revisit the [postnatal mosaic preprint, PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), using the same [matched target screen](specificity.md). Across all glutamatergic profiles the base Ldhb/Ldha quotient is near one (1.004/0.983 ≈ 1.021 against non-targeting controls). Restricting to hippocampal glutamatergic profiles and matching the subclass gives a different result. Overlap weight is 100 per arm across eight litters. The Slc16a7 signal points up here, opposite to the P17 excitatory nuclear signal. Entry and LDH hypotheses can separate.

| Measure | Wwox / non-targeting | Wwox / safe-targeting | Other perturbations at least as low on both |
|---|---:|---:|---:|
| Ldhb/Ldha, depth-normalized per nucleus | 0.848 | 0.730 | 17/840 |
| Ldhb/Ldha, weighted pooled counts | 0.863 | 0.762 | 23/840 |
| Ldhb/Ldha, detection frequency | 1.030 | 0.950 | 265/840 |

The first result stays below one on omission of each litter (0.801–0.886 and 0.693–0.759, keeping original strata). Detection reports prevalence while counts also depend on abundance in detected cells. A prevalence shift cannot be asserted from this contrast. Regional and transcript choices were made after inspecting the data. These are descriptive counts from perturbations with different strengths sharing controls. They carry no calibrated significance and add no independent evidence to the earlier Ckb/Nadk2 comparison.

**Direct WWOX anchor outside neurons.** [PMID 25012504, Fig. 2a–b](https://pmc.ncbi.nlm.nih.gov/articles/PMC4211377/) reports more lactate in Wwox-null embryonic fibroblast medium with lower oxygen consumption. [PMID 35328751, Fig. 5c–d](https://pmc.ncbi.nlm.nih.gov/articles/PMC8955937/) finds higher LDH activity and lactate in WWOX KO fibroblasts under normoxia with high glucose. This supports checking flux in the neural model. Neither experiment fixes the direction or capacity in an active inhibitory bouton.

## 3. Same apparent benefit, different explanation

**Total versus redox.** [PMID 10777777, Tables 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6773145/), mouse cortical neuronal cultures. Four-hour values are group means in nmol/plate from 5–8 cultures per condition, three experiments pooled. The last column is calculated by adding means. No variance for that sum is inferred.

| Condition | NAD⁺ | NADH | NAD(H) sum |
|---|---:|---:|---:|
| Control | 4.63 | 0.58 | 5.21 |
| Zinc | 1.36 | 0.83 | 2.19 |
| Zinc plus pyruvate | 4.86 | 0.042 | 4.902 |
| Zinc plus NAM | 4.38 | 0.89 | 5.27 |

NAD⁺ nearly recovers in both arms. Pyruvate coincides with very low NADH. Even complete reoxidation of the zinc group's 0.83 could only give 2.19 NAD⁺ if that pool stayed fixed. The difference therefore involves preservation or replenishment of total measurable NAD(H), cell retention or another process as well. This is a comparison of separate conditions. It cannot track the same pool through time.

**State changes the comparator.** In the same study, 24-hour neuronal death under zinc was 67.7% without additions, 0.3% with pyruvate, 15.1% with NAM and 67.8% with lactate. Under glucose deprivation the corresponding values were 89.6%, 5.2%, 86.9% and 3.4% (9–12 cultures per condition, separately optimized conditions). Different exposures and times from Table 2. Neither table tests the pair. Oxamate reversed much of the pyruvate effect under zinc (47.9% death) but also exchanges with pyruvate in isolated mitochondria [PMID 1156402, abstract item 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC1165509/). This leaves LDH dependence unresolved.

**PARP and peroxide controls.** After PARP activation, pyruvate improved ATP without restoring glycolytic rate, whereas NAD⁺ improved both [PMID 20181594, Fig. 4C–F](https://pmc.ncbi.nlm.nih.gov/articles/PMC2864043/). The caption is internally unclear about pyruvate content, so only rate and energy are used. In cell-free buffer pyruvate reduced peroxide by half in two minutes under the reported conditions [PMID 9364052, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6573585/). Check extracellular chemistry before attributing injury protection to neuronal metabolism.

**Fuels and reserve.** In Aralar-null cortical neurons the peak pyruvate reporter response to NMDA fell by 44%. Added pyruvate restored respiration under a separate carbachol challenge [PMID 35387872, Figs. 3K–L and 5A–B](https://pmc.ncbi.nlm.nih.gov/articles/PMC9097769/). Thus a pyruvate response can arise upstream of the carrier. In hippocampal neurons, ATP/ADP recovery survived combined inhibition of MAS and mitochondrial calcium uptake but failed with additional glycerol phosphate shuttle inhibition [PMID 35999055, Figs. 6–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC9525167/). Pharmacological comparisons include exogenous pyruvate and somatic measures. Preserved ATP recovery can hide a backup pathway. They do not establish GPD2 deficiency or a riboflavin effect.

**Redox perturbation without an import measurement.** Mitochondrial NADH oxidation with MitoLbNOX improved pattern electroretinography in Opa1-mutant mice at 180 days (13 mice per group, adjusted P = 0.0227) with greater cell survival [PMID 41706861, Fig. 8C–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC12915623/). In a dopaminergic complex I model it failed to restore motor performance and the change in a redox proxy was uncertain [PMID 41081041, Figs. 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12507863/). These are genetic comparators across diseases. Neither study identifies SLC25A51 transport or the effect of a drug in WOREE.

## 4. What would change the next experiment?

| Observation at matched initial and cumulative work | Next comparison | What loses support |
|---|---|---|
| Pyruvate reproduces a cytosolic redox correction and glycolytic recovery, with little additional oxidation of supplied carbon and no extra NAM benefit | Replicate the effect with compartment-specific NADH oxidation and check peroxide chemistry | Necessary NAM addition and a primary matrix transport explanation |
| Pyruvate improves ATP without recovering glycolysis, supplied carbon enters oxidation and the effect requires mitochondrial entry | Test the [MPC and SIRT3 alternatives](fuel.md) and next-train transmission | Cytosolic recycling as the sole mediator |
| Cytosolic supply recovers but matrix NAD remains low | Measure membrane potential and compartmental influx, separately from matrix NAD⁺/NADH | Increasing precursor exposure alone |
| Local axonal NAD(H) drops first and catalytic SARM1 activity is demonstrated | Use [target and stereochemical controls](README.md) with functional monitoring | A substrate-only explanation |
| Starting phosphocreatine is low but fractional recovery is preserved | Compare loading and repeat function with [creatine controls](decisions.md) | Accelerated regeneration as the mechanism |

Require native inhibitory effect and a preserved second response, alongside pathological activity, survival and local energetic readouts. Failure to resolve exposure, cellular composition or delivered work leaves the mechanism open. Only a demonstrable incremental effect warrants another component.

## Reproduction

Use the pinned public inputs and working directory described in [the overview](README.md), [regional screen](specificity.md) and [H9 check](challenge_state.md). The relative values use geometric means across bulk libraries, matched weighted mean UMI per depth within the P17 nuclei, and arithmetic means of within-library ratios in H9. The age comparison uses the unmerged H9 samples with at least 1,000 UMIs per cell. For the mosaic, the pooled LDH quotient cancels the shared depth denominator. The pooled single-gene Slc16a7 column instead compares matched weighted raw counts per profile. No pseudocounts.

```sh
python3 -B "$D/shuttle.py" "$OUT"
python3 -B "$D/shuttle_age.py" "$AGE" "$OUT"
python3 -B "$D/shuttle_region.py" "$MOSAIC" "$OUT"
```

[Expression data](shuttle.tsv) · [Paired contrasts](shuttle_pairs.tsv) · [H9 ages](shuttle_age.tsv) · [WiBR3 omissions](shuttle_line.tsv) · [Matched hippocampal challenge](shuttle_region.tsv). The regional comparison is post hoc. The source studies are reused across documents. Results, inferred explanations and proposed experiments have different evidential weight.
