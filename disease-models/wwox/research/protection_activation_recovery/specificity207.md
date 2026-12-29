# Which mice make a Pvalb contrast look selective?

**Common support.** The new contrast challenges the lead in [cycle 206](cofactor206.md). [PMID 42039528, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/) and [UCSC](https://cells.ucsc.edu/?ds=whole-brain-perturb) provide one postnatal mosaic family. Compare cortical nuclei labelled for Wwox versus non-target or safe-target controls, within predicted subclass, source mouse, batch and pooled depth quintile. A target label does not establish loss of protein. Within each stratum weight by the smaller arm. Between cell populations rescale to the smaller total overlap for each mouse and batch. Compare Pcca/Pccb using weighted mean counts per million, with no offset. Overlap is a weight, not animal n.

| Comparator | Reference | Mice / weight | PV fold | Other fold | PV / other | Omit one of eight litters | Pooled |
|---|---|---:|---:|---:|---:|---:|---:|
| Other cortical GABA | Non-target | 36 / 53 | 1.022 | 1.054 | 0.970 | 0.863–1.141 | 1.076 |
| Other cortical GABA | Safe | 35 / 51 | 1.006 | 1.073 | 0.937 | 0.849–1.035 | 1.032 |
| Cortical excitatory | Non-target | 46 / 95 | 0.834 | 1.135 | 0.735 | 0.649–0.855 | 0.823 |
| Cortical excitatory | Safe | 45 / 94 | 0.811 | 1.165 | 0.696 | 0.618–0.824 | 0.793 |

**Comparator dependence.** Compared with excitatory neurons, the direction survives every single litter omission. But changing the comparator also changes which Pvalb-labelled cells carry weight. Require all three populations simultaneously and the PV / excitatory contrast becomes 1.026 or 1.032. PV alone on full eligible support was 0.800 or 0.793. On common support Pcca and Pccb are both above unity (1.103 and 1.079 against non-target, 299 and 70 targeted UMIs). Withdraw the specific Pvalb shortfall as an argument for prioritization. This does not exclude subgroup heterogeneity in the discarded support.

**Assignment check.** Among 10,000 matched relabellings, absolute log contrasts at least as large as PV / excitatory on two-way support occurred 1,131 or 777 times. In control-only splits on eligible strata 1,351 or 1,110 were as extreme as their respective restricted observations. Three-way shared support gave 9,143 or 8,905 relabellings as extreme as the PV / excitatory contrast. Assignment exchangeability is unverified. These are exploratory references after a selected finding, with correlated controls, no multiplicity correction and no independent replication.

**Timing markers.** On three-way support, PV Kcnc1, Kcnc2, Pvalb and Cplx1 folds were 0.982, 1.030, 0.998 and 1.024 versus non-target. A striking Syt2 interaction of 1.589 on PV versus other inhibitory support decomposes into 1.075 versus 0.677. The latter has 48 target UMIs and pooled interaction is 1.062. Cplx2 has only three targeted PV UMIs. Neither observation establishes a defect in quantal timing.

**Functional rival.** [PMID 28099850, Fig. 6H](https://pmc.ncbi.nlm.nih.gov/articles/PMC5276807/) reports mean recovery constants 2.17 versus 4.89 seconds in cerebellar basket to Purkinje synapses rescued with Syt2 versus Syt1, 13 and 12 pairs. A change of release machinery can therefore change recovery without establishing an ATP deficit. The study is a precedent already indexed in [supply](supply.md). No cortical Wwox inference follows from the numerical difference.

**Direction check.** [PMID 37620341, Fig. 3d and Supplementary Data 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10449845/) reports lower GABA after two PCCB knockdowns in human forebrain organoids. The mosaic comparison has no concordant evidence of lower Pccb in PV. An organoid result in the opposite perturbation direction cannot validate the original interpretation.

**Translation.** [PMID 38266642, Fig. 6D–G and J–L](https://pmc.ncbi.nlm.nih.gov/articles/PMC10897515/) reports improved PV firing fidelity in a Kcnc1 model at 40 and 80 Hz, with 8 observations per frequency and a 100 μM bath. Excitatory granule firing also changed. This does not identify a Baylor compound or demonstrate selective inhibition, attainable unbound delivery or a fuel interaction.

**Priority.** Keep AUT00206 (investigational drug) plus pyruvate, creatine or both on hold. Separate early axonal spike arrival, late charge and latency per verified spike, metabolic recovery and the next train. A preserved spike with delayed charge argues for release timing. A failed spike precedes that interpretation. C7 plus βHB receives no support from PV specificity.

### Reanalysis and next questions

[Prior plan](plan207.md), [pinned features](pv207.sha256), [matching](core207.py), [two-way table](interaction207.tsv), [three-way and randomization code](random207.py), [common population](triple207.tsv), [reference distributions](null207.tsv). Targeted results only. Next distinguish relative GABA from absolute content, check differential response to carbon replenishment, verify whether synchrony was rescued, then ask what chemical form reaches neurons.
