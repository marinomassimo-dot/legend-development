# A vesicle-local ATP source and a misleading total

[Earlier Q on uptake](../../axonal_reserve_20261225/recovery57.md) · [Prior mitapivat evaluation](../continuous_compounds/mitapivat/README.md) · [Code](local_atp.py) · [Read ambiguity](pkmcheck.py) · [Public inputs](pkm_inputs.tsv)

## The ATP question

[PMID 18751889, Fig. 9b](https://doi.org/10.1007/s11064-008-9833-3) supports uptake of labelled GABA with phosphoenolpyruvate and ADP in a crude rat synaptic vesicle fraction. The article's main activator experiments concerned glutamate. Neither a GABA-terminal PKM isoform nor rescue by a specific compound follows. Pyruvate is a product of the ATP-generating reaction. Providing it can support oxidative ATP indirectly without running that reaction. [Independent GLUT3 deletion study, Fig. 6I–J](https://pmc.ncbi.nlm.nih.gov/articles/PMC10556202/) shows lower bouton ATP and a smaller ATP fall during activity despite similar somatic behavior (boutons from six to seven coverslips per group, three independent experiments). An apparently smaller decline can start lower. The same paper's S5G and S6 results text does not support universal PKM2 induction or a consistent paired-pulse defect after PKM1 deletion. Neither contrast isolates inhibitory WWOX terminals.

## A sign change that does not require more ATP

[Repudi group, hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), P17 neuronal deletion. [Four matched group means](pkm_prior.tsv) reproduce all-transcript TPM values used previously. [Isoform estimates](pkm.tsv) give ratios of arithmetic means below. The prior gene-level screen remains valid for the quantity measured. The public TPM tables also permit **model-based estimates** for the separate coding transcripts, beyond the gene summaries.

| S-KO / S-control | All TPM | Both complete coding forms | M1 | M2 | Within-library M2/M1, ratio of means |
|---|---:|---:|---:|---:|---:|
| Hippocampus, 3/2 libraries | 1.299 | 0.807 | 0.817 | 0.792 | 0.966 |
| Cortex, 3/4 libraries | 1.027 | 0.985 | 1.042 | 0.918 | 0.895 |

A proposed shift toward PKM2 fails here. M2/M1 in cortex stays lower on single omissions (0.847–0.946). In hippocampus it crosses one (0.913–1.025). Both alternate hippocampal genotypes cross one. The relative change could reflect cell composition and total RNA. There is no paired isoform readout at the bouton.

[Release 92 annotation](pkm_annotation.tsv). Match every CDS interval excluding the stop to [UCSC mm10 NCBI RefSeq](https://hgdownload.soe.ucsc.edu/goldenPath/mm10/database/ncbiRefSeq.txt.gz). Pkm-201, ENSMUST00000034834.15, matches NM_011099.4 (M2, later cassette). Pkm-202, ENSMUST00000163694.3, matches NM_001253883.2 (M1, earlier cassette). [UniProt P52480](https://www.uniprot.org/uniprotkb/P52480/entry) cross-references the two RefSeq products and later versions of the same stable Ensembl IDs. [Zheng Fig. 2B](https://pmc.ncbi.nlm.nih.gov/articles/PMC4963198/) distinguishes precursor/astrocyte and neuron expression in human preparations. It cannot assign a mouse tissue fold to those cells.

[Leverage](pkm_length.tsv) and [per-library table](pkm_samples.tsv). Hippocampal Pkm-208 (356 nt, effective length 107, incomplete CDS annotation) rises from 170.4 to 541.2 TPM. This exceeds the total increase of 212.7 TPM. Control values are 0 and 340.8. Removing this form alone gives 0.708 (0.583–0.836 on omissions). Weighting every TPM by its deposited effective length instead gives 0.834 (0.722–0.971). This is an assignment-mass proxy with common effective lengths from a summary table. It cannot reconstruct fragment counts. Geometric complete-form fold 0.780 confirms averaging alone does not account for the difference.

[Sequence compatibility](pkm_overlap.tsv) checks possible exact fragment starts among eleven annotated transcripts, without transcriptome-wide mapping, real fragment distributions, errors or alignments. Of 257 possible single 100-base windows in Pkm-208, 71 match both full forms. Of 107 possible 250-base fragments with paired 75-base ends, none match a complete form. Only 88 of 1,942 distinct 100-mers for M1 are unique within the gene versus 645/2,333 for M2. A stress test could erase the hippocampal complete-form mean deficit by reassigning only 15.1% of residual KO TPM to full forms with control held fixed. This is purely arithmetic. Assignments are not interchangeable TPM and that scenario is unsupported by the paired-window example. A transcript with incomplete annotation can also represent an unmodeled longer RNA. Do not equate Pkm-208 with a new protein, failure of translation, or proven erroneous assignment.

## Compound decision

Retain mitapivat as an off-line PKM2 test probe. Prior [pharmacology and exposure analysis](../continuous_compounds/mitapivat/README.md) already distinguishes PKR, PKM2 and a competing H3 effect. No new support here for an expanded target pool in neurons. The meaningful reversal would be PKM2-specific local engagement plus more presynaptic ATP at the same work, restored releasable GABA and useful output, without drawing down reducing capacity. Normal PEP availability and kinase activity with poor acidification despite sufficient ATP would move priority away from the fuel arm.
