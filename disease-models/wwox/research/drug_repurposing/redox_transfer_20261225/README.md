# Does the FSP1 RNA observation transfer across regions and models?

25 December 2026 · RP-079 · [Mouse](p47t.tsv) · [Sensitivity](sensitivity.tsv) · [Human](h9.tsv) · [Earlier analysis](../redox_lipid_recovery_20261225/README.md)

**Question.** If the lower coding Aifm2 signal in P17 deletion models transfers broadly, adult P47T hippocampus and parietal cortex should both show lower Aifm2, robust to single-library omission. The parietal contrast passes that descriptive check. The hippocampal contrast falls short. These are exploratory comparisons of gene counts across models with distinct ages, alleles and assays.

## Mouse regional check

In [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) ([PMID 36828035](https://pubmed.ncbi.nlm.nih.gov/36828035/)), Aifm2 P47T/WT was 0.830 in parietal cortex (omissions 0.756–0.911), 0.861 in prefrontal cortex (0.800–0.926) and 0.884 in hippocampus (0.719–1.088). Each region has five WT and five P47T libraries. Against five neuronal markers the respective ratios were 0.747, 0.764 and 0.864. Cell type, coding transcript and membrane protein remain unresolved.

In cerebellum (four WT and three P47T libraries), Aifm2 was 1.102, with opposite M/F contrasts of 1.321 and 0.920. Only six of seven omissions retain both genotype groups in each stratum. Gpx4 was 1.457, with ratios above one in both strata. Gpd2 was 0.855 in parietal cortex and 0.887 in hippocampus. This reuses the P47T series underlying finding:flavin-use-region. None of these observations establishes a shared FAD limitation, active GPX4 or compensatory peroxide removal.

Restricting to the seven title suffixes shared across regions gave Aifm2 ratios of 0.752 parietal, 0.812 prefrontal, 0.732 hippocampal and 1.102 cerebellar. For the full regional panels, 4/100, 9/100, 53/100 and 11/18 within-stratum assignments respectively gave at least as large an absolute Aifm2 log contrast. These exploratory counts assume exchangeability within M/F labels, have no multiplicity correction and do not test a region-by-genotype interaction. Repeated tags do not establish independent animals or justify counting regions as replications.

## Human reference check

In [GSE126075](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126075) ([PMID 31543760](https://pubmed.ncbi.nlm.nih.gov/31543760/)), the merged H9-derived CAGE table has one column per state. After WWOX silencing the neuronal FLAD1 RNA ratio was 0.803 raw, 2.246 against the median gene ratio and 3.017 against four neuronal markers. GPX4 changed from 0.262 to 0.734 and 0.986, respectively. AIFM2 and GPD2 lack exact symbol rows. Low expression, filtering and annotation remain possible. No replicate variance, protein activity or evidence for a neuronal human FSP1 deficit follows.

## Decision and replay

Keep the regional qualifier on finding:lipid-aifm2. Compare membrane FSP1 abundance and local CoQ redox recovery in matched cortical cell populations before extending the inference to other regions. Normal enzyme activity and recovery despite the RNA contrast would weaken this explanation. Faster recovery with less evoked work would leave functional rescue unresolved.

Use Python 3 and NumPy. From the LEGEND root run `python3 disease-models/wwox/research/drug_repurposing/redox_transfer_20261225/transfer.py`. Put the GEO files listed in [inputs.tsv](inputs.tsv) under `files/deepening_downloads/gse215425/` and `files/geo/GSE126075/` respectively. Compare checksums before rerunning, as the reader rewrites its adjacent tables.

The mouse reader matches all 37 titles to the count columns. Divide by the median of ratios to each gene’s geometric mean among regionally positive genes. Average log2 contrasts equally across M and F title codes, then exponentiate. Refit scaling after each omission or subset. The pooled column weights libraries equally within genotype. The neuronal sensitivity divides counts by the geometric mean of Tubb3, Map2, Rbfox3, Syn1 and Slc17a7. Enumerate all genotype assignments preserving M/F margins per region for the full-set sensitivity. Human ratios use jointly positive rows and the geometric mean of SYN1, SNAP25, SYT1 and MAP2 for the marker check. Progenitor marker columns are arithmetic sensitivity checks only. Neither panel deconvolves tissue.
