# Cycle 345 · Shared background explains much of the apparent difference

**Decision.** Remove confidence in a specific loss of activity inferred from acetylcysteine RNA alone. Keep a distinct question about the site where an extracellular organizer is retained. The redox combination still has to beat the stronger single agent while preserving evoked output.

**Series.** [GSE110256](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110256), same material as [344](cortical344.md). Across 83 genes with median vehicle expression at least 1 CPM, eight acetylcysteine values lie outside the nine-vehicle range. Of 218 perturbations, 122 have more excursions and 11 have the same number including acetylcysteine. For Kv alone 127 have more than three. This series comparison puts the count in perspective. Other compounds are active exposures and cannot provide a null distribution or a safety benchmark.

**Independent features.** Exclude the full prior 93-gene panel, four more recipient markers and all Kcn symbols. On 12,869 remaining expressed genes, vehicle 4 is closest by all three metrics. Root mean squared log distance 0.100 vs 0.223 for the next nearest. The reference from the shared prefix thus has support outside the panels. The Nptx2 CPM ratio is 0.897 for that reference, 0.722 for the nearest three and 0.220 for the median of nine. The nearest vehicle also puts Gpx1 at 1.050 and Gad2 at 0.986. Three metrics on the same features count as one sensitivity analysis.

**Localization.** [PMID 31772567](https://pubmed.ncbi.nlm.nih.gov/31772567/), abstract. NPTX2 binds hyaluronan and chondroitin sulphate E. Exogenous NPTX2 promoted net formation in developing cortical cultures. Direction matters. This finding also allows a change in NPTX2 to precede a net change. It does not show that providing precursor increases net retention or restores inhibitory recruitment. [PMID 25754824](https://pubmed.ncbi.nlm.nih.gov/25754824/) and [cycle 134](neighbor.md) motivate distinguishing the availability of NPTX2, NPTXR and membrane GluA4 from the output of a recruited interneuron. Wwox-guide cortical excitatory Nptx2 was close to reference in the earlier mosaic analysis. There is no common RNA shortage established.

**Sensitivity.** Remove the top 0, 1, 2, 4 or 8 background components from each target on a log2(CPM+1) scale. The Nptx2 treated-minus-median contrast moves from −2.126 to −1.655, −0.051, −0.070 and +0.067. With four components Arc is −0.186, Egr1 +0.101, Gpx1 +0.140 and Kcnq3 +0.098. These are exploratory projections across all 227 samples. They can remove real drug responses and do not identify a batch or reproduce the depositor's method. A substantial change in a sensitivity check does not tell us which analysis is correct.

## Public replay

[Code](background345.py) uses the [same public inputs](cortical344.sha256) as 344, CACHE OUT. [Reference selection](neighbors345.tsv) uses log2(CPM+1) RMS, mean absolute distance and one minus Pearson correlation. [Rank and residual diagnostics](adjust345.tsv) · [Count comparison](extremes345.tsv). Alternative log readouts use a unit offset. Raw ratios have no offset. No new full-text evidence. All assessments retain the single-exposure limit.

## Next four

1. Does a human or mouse WWOX comparison support a conserved direction for particular Kv subfamilies or altered cell representation?
2. Can an oxidation-sensitive Kv subunit stand in for the fast-spiking Kv3.1/3.2 mechanism?
3. Does relative source-to-recipient RNA favor a missing matrix, a missing organizer or neither?
4. Which signs survive single-library omissions and changes of biological denominator?
