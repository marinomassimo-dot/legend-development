# Cycle 200 · A transport phenotype in Kir4.1 deficiency does not transfer as a single Wwox signature

**Decision.** Separate a shortage of transfer surface from a lower transporter density on each remaining surface. A simple transfer of dual glucose and lactate transporter loss to Wwox weakens. The independent potassium recovery question becomes more important. No direct benefit of combined fuels is established.

[Analytical choices](plan200.md) were saved after reading the study context and worksheet headers and before extracting the target contrast values. Sensitivity to dropping Mog, driver genes and changing the background is exploratory. Selected primary figures, reported methods and public tables only.

## 1 · What is actually measured in the Kir4.1 model?

**Protein contrast.** [PMID 38267524](https://pmc.ncbi.nlm.nih.gov/articles/PMC10917689/), Fig 4 and [Supplementary Data 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10917689.1/41593_2023_1558_MOESM4_ESM.xlsx). Whole mouse optic nerve at 2.5 months, four oligodendroglial conditional knockouts versus four controls. For usable rows our recomputed group differences on the normalized log2 scale agree with the authors' contrasts to <10⁻⁸. Of 3,602 entries, 3,472 unambiguous single rows with complete values enter the background. In the 61-gene panel, 51 had a unique complete row. Kir4.1, GLUT1 and MCT1 protein ratios are 0.673, 0.870 and 0.798. Their individual worksheet false discovery rates are 0.308, 0.475 and 0.215. The pair contrast below is targeted. It does not repair proteome-wide multiplicity. [Protein rows](proteins200.tsv) · [Coverage](common200.tsv).

**Pair specificity.** GLUT1 and MCT1 geometric mean 0.833, single mouse omissions 0.820–0.847, two of 70 group-label assignments as extreme assuming exchangeability. Median-centered raw intensity sensitivity 0.824. Among non-panel proteins closest to each member by mean abundance, no ordered pair in 2,500 at 50 neighbors and 81 of 39,934 at 200 neighbors fell at least as far on average. Selecting 200 neighbors by controls alone gives 77 of 39,905. These overlapping comparisons describe local rank. They are not independent null draws. [Matched pairs](matched200.tsv) · [Sensitivity](scope200.tsv).

**Reference trap.** [PMID 38267524](https://www.nature.com/articles/s41593-023-01558-3), Fig 4 and Extended Data 9. On the prespecified single-entry myelin panel (Plp1, Mag, Mog, Cnp, Mobp), the relative pair ratio is 0.951. The authors attribute reduced MOG to the driver insertion affecting one allele. Dropping Mog gives 0.827. Both transporters decrease against each of the other four proteins separately. Including mean Mbp rows as well gives 0.831 without Mog. Against six astrocyte-associated proteins the individual ratios are 0.987 and 0.906, tempering cell-specific attribution. [Component checks](context200.tsv).

**Location.** [PMID 38267524](https://pmc.ncbi.nlm.nih.gov/articles/PMC10917689/), Fig 4e and Extended Data 9. Separate brain membranes enriched for myelin give decreases of 44 ± 8% for GLUT1 and 50 ± 13% for MCT1 by immunoblot, three per group. Whole optic nerve MCT1 RNA did not separate (reported p=.4635). These are different preparations in one study. Enrichment, total tissue, membrane localization and transport rate are distinct. [PMID 27292539](https://pmc.ncbi.nlm.nih.gov/articles/PMC9084537/) Figs 1–2 supplies an independent example in oligodendroglial NR1 loss. Myelin GLUT1 by immunogold fell by about 80%, with preservation of MCT1. The two transporters need not change together.

## 2 · Does Wwox show the same pattern?

**Regional transfer.** P17 neuronal S-KO [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) 4 controls and 3 loss, [hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) 2 and 3. Geometric ratios of summed coding TPM, without a pseudocount. Compare directions within a tissue and measurement. Cross-model magnitudes are descriptive.

| Measurement | Kir cKO protein | Wwox cortex RNA | Wwox hippocampus RNA |
|---|---:|---:|---:|
| Kcnj10 | 0.673 | 0.606 | 1.138 |
| Slc2a1 | 0.870 | 0.789 | 0.630 |
| Slc16a1 | 0.798 | 1.107 | 0.844 |
| Access pair | 0.833 | 0.935 | 0.729 |
| Pair relative to myelin panel without Mog | 0.827 | 1.890 | 3.273 |
| Pair relative to axonal panel | 0.753 | 1.021 | 0.804 |

Cortical Slc16a1 single omissions 0.839–1.518. In hippocampus restricting Slc2a1 to complete coding ends moves 0.630 to 0.853 (0.722–1.013). No stable simultaneous loss of the three proteins follows. Both Wwox access genes exceed each of the four non-Mog myelin references relatively. A shrinking denominator could create this without any increase on an individual membrane. [Single genes](univariate200.tsv) · [Modules](module200.tsv).

**Transfer challenge.** Of 2,500 ordered RNA background pairs selected by the same abundance rule, 2,042 cortex and 1,280 hippocampus are as low as the observed access pair. Restriction to the genes also available in proteomics gives 2,122 and 1,259. Pearson correlation of the 50 shared targeted contrasts with the Kir proteome is 0.177 in cortex and 0.077 in hippocampus. Drop Mog and these become 0.047 and −0.213. Also remove Kcnj10 and the two selected transporters and the remaining 46 give −0.011 and −0.141. The absence of a common bulk signature cannot exclude the same physiological defect in a restricted cell class. [Sensitivity](cross200.tsv). Other Wwox deletion models are reported in the tables as within-family comparisons.

## 3 · Which timescale could matter?

**Kinetics.** [PMID 29596047](https://pmc.ncbi.nlm.nih.gov/articles/PMC5903864/) Fig 6B–E. Following brief high-frequency input, callosal oligodendrocyte membrane recovery took 11.6 ± 1.6 versus 5.9 ± 0.7 seconds (15 cells each) in Kir4.1 loss versus control. This is a proxy for potassium handling. [PMID 27292539](https://pmc.ncbi.nlm.nih.gov/articles/PMC9084537/) Figs 1D and 4F report GLUT1 surface mobilization over minutes and altered response to a high-frequency challenge after 16 hours of preconditioning. A faster potassium transient, redistribution of transporters and tissue maturation have different clocks. They can converge on late output without being a single pathway.

## 4 · Does this change the substrate choice?

**Priorities.** [PMID 28414271](https://pmc.ncbi.nlm.nih.gov/articles/PMC5415357/), [reanalysis](reversal198.md). Under substitution in optic nerve at 100 Hz, residual ATP sensor signal for glucose, lactate and pyruvate was 68.9%, 56.3% and 47.4%. This is reused evidence, not a combination study. Reduce the rationale for prioritizing creatine plus lactate specifically on a shared transporter-deficiency theory. Keep it as a comparator at fixed glucose if uptake is seen. Compare creatine plus pyruvate only at verified entry and matched work. Record potassium recovery, local substrate entry, axonal ATP and the second response separately. A restored pool with delayed conduction remains insufficient. No paired exposure improvement.

## Public replay

Run [fetch200.py](fetch200.py) with a new cache and verify [digest](200.sha256). Then [panel200.py](panel200.py) and [robust200.py](robust200.py) with the public IG1 cache, workbook cache and output directory. Estimates use the exact symbols listed in the plan. Single-entry models omit ambiguous identifiers, positive counts are required throughout a model and skipped genes are listed. Absolute TPM differences can be compositional. Gene-wise correlations describe selected modules and are not estimates of clinical or global transfer.

## Next questions

1. Can the P17 nuclear data resolve oligodendrocyte, astrocyte and endothelial contributions to Kcnj10 and the access pair?
2. Does the apparent relative transporter retention survive changes in maturation and marker selection?
3. Is another glial transfer route plausible when transporter RNA is present?
4. Which substrate comparison is still informative if surface delivery is adequate but local transfer fails?
