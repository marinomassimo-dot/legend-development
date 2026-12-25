# WOREE | Does preserving an axon preserve useful inhibition?

**Decision.** Keep SARM1 inhibition as a way to test a demonstrated local consumption problem. Require preservation of inhibitory output during ordinary repeated activity, even if axons survive. Keep matrix NAD import as a separate comparator. The NMNAT2 neuropathy result in [resilience](resilience.md) and a glial lactate defect below make different predictions. They were never compared head to head. Neither establishes efficacy in WOREE.

## 1. The endpoint that changes the decision

**Strong counterexample.** [PMID 42925132, Fig. 7M–P](https://pmc.ncbi.nlm.nih.gov/articles/PMC13693490/) and the [supplement, S10F–G](https://pmc-oa-opendata.s3.amazonaws.com/PMC13693490.1/GLIA-74-0-s012.jpeg). At six months in mice lacking Schwann cell LDHA/B, additional Sarm1 deletion reduced degenerating sciatic axon density from approximately 670 to 240 per square millimetre. Normal axon density rose. Nonetheless the sciatic notch compound muscle action potential fell from about 2.9 to 2.2 mV (reported p = 0.0204, legend n = 10–15). Latency and inverted screen performance did not improve detectably. These are visual approximations from separate panels. The histology shows only three points per group. No per-animal correlation can be derived. A composite peripheral response under chronic genetic loss cannot quantify effects of an inhibitor in cortex.

**Developmental concern.** [PMID 35869039, Figs. 4B, 5D–E, 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC9307765/) and [supplement S5A–B,J](https://pmc-oa-opendata.s3.amazonaws.com/PMC9307765.1/41419_2022_5083_MOESM1_ESM.docx). In male mice with conditional Sarm1 deletion in the parvalbumin (PV) lineage, no PV count difference was reported at P14 or P21. Hippocampal cleaved caspase-3 signal in PV cells was higher at P25 (32 cells from three animals per arm). At two months, cortex had roughly 180 versus 80 PV-positive profiles/mm² (control versus conditional deletion, six animals per group, visual estimate). Activity-related c-Fos staining is indirect. The prefrontal NAD/NADH comparison did not detect a difference. Whole-tissue redox, PV antigen and PV plus lectin double labelling cannot establish survival of a permanently marked lineage or synaptic output.

**Deletion versus inhibition.** In injured invertebrate GABA neurons, the catalytic TIR-1 substitution E788A retained suppression of axon regeneration despite loss of NADase function ([PMID 37083456, Fig. 5A–C](https://elifesciences.org/articles/80856)). Different organism and endpoint. This is a reason to compare whole-protein loss, expression-preserving catalytic inactivation and a reversible probe with verified engagement. A phenotype confined to deletion weakens the compound inference. Conversely, [homeostatic AMPA regulation](README.md) already raises a separate concern in inhibitor-exposed cultures. Test both. No claim of drug-induced PV loss.

## 2. Wwox measurements at different stages

**Direct Wwox histology.** [PMID 30290271, Figs. 1C–D and 2C–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC7104842/). At two weeks in global knockout mice of both sexes, whole-hippocampal PV-positive counts were 44% lower (seven per group). NPY-positive counts were 30% lower in the dentate gyrus with no obvious difference reported for CA1 or CA3. Neither stain measures secreted peptide or definitively separates marker loss from loss of cells. Age, region, genetic background and deletion pattern differ from the other comparisons below.

**Direct neuronal physiology.** [PMID 34634460, Fig. 4G–H and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/). Mean spontaneous inhibitory current amplitude in cortical pyramidal neurons fell from 57.3 to 27.5 pA (control and neuronal knockout, respectively). Pooled control and knockout sampling came from seven and five animals. A chloride-rich pipette imposed the intracellular condition. This measurement cannot identify a PV source, native chloride recovery, axonal propagation failure or charge per command.

**New P17 reanalysis.** [Hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) from [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/). Ratios of geometric means for protein-coding transcripts after positive-gene median-ratio scaling. Brackets refit after omitting one library. [All genes and raw contrasts](pv_bulk.tsv). These arms belong to a single study family.

| Context, control / loss libraries | Pvalb | Npy [omit one] | Npy1r | Npy2r |
|---|---:|---:|---:|---:|
| Syn hippocampus 2 / 3 | 0.386 | 7.798 [7.314, 8.204] | 1.078 | 0.764 |
| Nestin hippocampus 2 / 2 | 0.689 | 2.053 [1.696, 2.509] | 1.573 | 1.191 |
| Global hippocampus 3 / 2 | 0.516 | 1.960 [1.749, 2.193] | 0.972 | 0.945 |
| Syn cortex 4 / 3 | 0.796 | 2.350 [2.229, 2.588] | 0.997 | 1.933 |

**Discordance.** Unscaled Syn hippocampal Npy is also higher (5.66-fold). Npy2r points in opposite directions between regions. An increase in RNA per cell, different source cells, a seizure-related response, loss of a subtype and altered peptide storage could coexist. Npy RNA cannot stand in for the number of inhibitory neurons, receptor activity or peptide release.

**Cell assignment fails a strong test.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), [nuclear results](pv_nuclei.tsv). One hippocampal pool per genotype. Broad excitatory-enriched nuclear Npy ratio is 1.67 (26 control vs 42 loss UMIs on matched support). Excluding any detected inhibitory marker gives 1.21. With both Prox1 and C1ql2 detected just one versus zero UMIs remain on broad matched support. The inhibitory comparison moves from 0.56 (12 vs 5 UMIs) to 1.48 with strict calls (two vs two). Most raw Npy counts above the depth cut remain outside the two broad groups (63/104 and 77/134). Low counts, possible ambient RNA and incomplete recovery make source assignment unreliable. No independent replication from these pools.

## 3. Test whether a PV label and PV expression move together

**Young adult mosaic.** [Postnatal public screen, preprint PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [data](https://cells.ucsc.edu/?ds=whole-brain-perturb), [reanalysis](pv.tsv). In isocortical GABA nuclei match mouse, batch, region and depth decile. The PV group label accounts for 49.25% under a Wwox guide versus 54.92% under non-targeting and 54.30% under safe-targeting guides, common weight 199 from 56 mice, eight litters. The fraction ratios are 0.897 and 0.907. Without depth matching the ratios become 0.935 and 0.922. Assignment at P16 and recovery at P37 or P42 select surviving nuclei. Neither the denominator nor the annotation constitutes a cell census.

**Within the label.** Refit inside isocortical group 052 (weight 95, 42 mice, eight litters). Wwox RNA is 0.756 and 0.749 of controls. Pvalb is 1.011 and 1.014, Gad1 1.012 and 1.022, Kcnc1 0.985 and 0.980. Sarm1 is 1.094 and 1.155 and Slc25a51 0.943 and 0.932. Both latter non-targeting comparisons cross unity across single-litter omissions. A uniform reduction of marker expression in recovered PV-labelled nuclei fits poorly. Marker-dependent selection could hide exactly that effect. HIP group 052 has weight two. It cannot test the earlier hippocampal histology.

**Npy exception.** In isocortical group 052, Npy is 0.587 and 0.766. Omitting any litter gives 0.514–0.652 and 0.642–0.871. Using subclasses 051 and 052 with subclass matching gives 0.603 and 0.788. Across all isocortical GABA nuclei Npy is 1.034 and 1.018. A comparison selected after many genes needs a background check.

**Specificity check.** With common depth cut points across all assigned perturbations, 61/1,136 other targets have an equally or more reduced PV label fraction against both controls. Within PV, Npy ratios become 0.593 and 0.745, with 133/1,098 targets at least as low on both. Of 95 Wwox-labelled nuclei on support, only 25 have Npy counts and one nucleus contributes 22 of the 100 raw UMIs. Requiring at least two UMIs leaves nine detections. No-depth matching yields 182/1,140 and 201/1,108, respectively, for the PV fraction and Npy mean. [Sensitivity table](pv_specificity.tsv). The frequencies describe other perturbations with comparable coverage. They are neither p-values nor independent controls for disease. This weakens a specific PV-NPY mechanism.

## 4. Decision under repeat demand

**A recruitment alternative.** [PMID 29375319, Figs. 3C, 5B and 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC5767181/). In juvenile mouse dentate PV cells NPY reduced spontaneous excitatory input frequency from 8.6 to 6.6 Hz (n = 8). In a different kindled cohort paired PV-to-granule responses with NPY were 98.5% and 97.5% of baseline (n = 8). No clear paired gain. The long-train comparison in Fig. 7 tested kindling status. Therefore adding NPY might reduce recruitment without increasing inhibitory delivery. This cannot determine the sign in WOREE.

**Where to measure.** [PMID 35354025, Fig. 3C4, 7C–E and S10](https://pmc.ncbi.nlm.nih.gov/articles/PMC9003081/). In a different genetic epilepsy model, the final stimulus of a ten-pulse train at 40 Hz had a failure rate of 0.27 vs 0.11 in P35–56 mutant vs control mice (23 vs 13 connections from 13 vs ten mice). Driving terminals and somata separately helped localize a propagation problem. This is a transferable measurement distinction only.

**Practical choice.** Record the number of connected cells, spikes initiated, spikes arriving, charge per successful arrival, inhibitory charge per command including failures, and target firing with native chloride. Compare dispersed and clustered demand at equal total commands, then compare energy recovery at equal delivered work. A smaller first response or pathological suppression can mimic a better ratio. Test the next train after a common interval. If SARM1 engagement protects axons while propagation fails, investigate glial substrate provision and axonal energetics before a combination. If spikes arrive but inhibition fails, separate GABA supply and release from postsynaptic chloride. Only when reserve or refill is abnormal does the [energy comparison](decisions.md) become informative.

## Reproduction

Use the [previously pinned public inputs](README.md) from the same directory layout. Run from the cache containing files/geo with D set to this directory. Use a separate output directory. No raw material is redistributed.

```sh
python3 -B "$D/pv.py" "$M" > "$OUT/pv.sha256"
cmp "$OUT/pv.sha256" "$D/pv.sha256"
python3 -B "$D/pv.py" "$M" "$OUT"
python3 -B "$D/pv_transfer.py" "$OUT"
python3 -B "$D/pv_specificity.py" "$M" "$OUT"
```

The mosaic uses the smaller of three stratum sizes and within-arm weighted means of per-nucleus counts per 10,000 UMIs. Keep each zero. The peer comparison fixes cut points across assigned arms, requires eight litters and weight within 75–125% of Wwox. The P17 reader includes nuclei with at least 500 UMIs and two detected markers from exactly one of four marker panels. The exclusive pass removes opposite neuronal calls even with one specific marker. The strict pass additionally requires three markers. Exact matches use depth quintile and marker pattern with Dcx or Sox11, Calb1, Prox1 and C1ql2 indicators for excitatory strata. Numerical zero from a sparse numerator is an observation about captured counts only. Unresolved includes non-neuronal nuclei. See [pv_transfer.py](pv_transfer.py), [pv.py](pv.py) and [pv_specificity.py](pv_specificity.py) for all thresholds.
