# GPD2 screening and sensitivity checks

[Interpretation and decision tests](gpd2_pharmacology.md) · 20 December 2026

## External perturbations

**Gene Compass.** The [locked cortical preset](../gene_compass_screen_20261215/README.md) was replayed first. This separate research extension uses the native Gene Compass cortical loader and evaluator, with its own [direction specification](gpd2_plan.json). There is no change to the preset. The question is whether any exposure increases GPD2 in [GSE110256](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110256), a mouse cortical culture screen at DIV21, while preserving the other constraints. There are 218 single-exposure libraries and nine shared vehicles. The eight-hour, one-library-per-compound design does not establish compound reproducibility. No WWOX intervention or combination arm was present. Riboflavin, ascorbate, creatine and ubiquinol do not have direct exposures here.

Each shift is log₂(1 + CPM) minus the vehicle median on that scale. Samples are joined by metadata and cross-checked against the published screen. The criterion specified before reading the shifts was at least +0.25 for GPD2 and +0.15 over the mean shift of GOT1, GOT2, MDH1, MDH2, SLC25A11 and SLC25A12. Require both GPD1 and SDHA at least −0.15. Retain the earlier cortical compensation, physiology, early response and stress checks. Guard thresholds are heuristics. The RNA panel cannot measure firing, toxicity or isoform-specific activity.

**Screen result.** [Aggregate counts](gpd2_counts.tsv) and [mechanism groups](gpd2_mechanisms.tsv) show 62 positive shifts, 27 of these with GPD1 at least −0.15 and 12 of the 62 passing the activity check. None of the 218 reached +0.25. None passed all criteria even at +0.15 and +0.10. The [view checks](gpd2_views.tsv) retain zero joint passes with median-ratio scaling, 1,962 dependent omission comparisons and 174 same-prefix comparisons. One prefix comparison reached +0.25. A prefix is an unverified technical grouping with few vehicles. Counts across views reuse the same data.

**Two hormone profiles.** Liothyronine and levothyroxine gave the two largest primary GPD2 shifts (+0.206 and +0.172), with GPD1 −0.700 and −0.686 respectively. Both ARC and EGR1 fell below −0.25 on the common reference. Those two warnings disappeared against the single same-prefix vehicle, while the GPD1 changes remained below −0.59. [PMID 9539110](https://pubmed.ncbi.nlm.nih.gov/9539110/) found induction in rat liver and heart without a corresponding brain RNA induction. [PPARα probe Wy14643, PMID 15232616, Fig. 2B](https://www.jci.org/articles/view/20468) concerns liver. In the cortical screen only one of five fibrate profiles increased GPD2, with a maximum of +0.097. Neither class warrants transfer from peripheral tissue on this evidence.

For a descriptive specificity check, exclude the evaluated genes, prior cortical directions and genes with median vehicle CPM below one. Use the nearest 100 genes by vehicle median and median absolute deviation (scales 0.5 and 0.1). Separately take 176 genes within 0.50 of GPD2 control abundance and 0.15 of its signed deficit on the log₂(1 + TPM) scale in neuronal deletion cortex. The latter matching uses external tissue. It is not a mutant treatment comparison.

| Exposure | Panel | Matched median | GPD2 excess | At least as high in same exposure | At least as high somewhere in 218 |
|---|---|---:|---:|---:|---:|
| T3 | Vehicle | −0.011 | +0.217 | 6/100 | 67/100 |
| T4 | Vehicle | +0.025 | +0.148 | 10/100 | 82/100 |
| T3 | Cortex | +0.039 | +0.167 | 48/176 | 153/176 |
| T4 | Cortex | +0.048 | +0.125 | 57/176 | 163/176 |

These counts compare shifts in single genes. They are descriptive and correlated. They do not assign a probability of benefit or a multiplicity-adjusted significance level.

**Independent T4 challenge.** [GSE247339](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE247339) contains 41 public libraries from male mice after brain injury or sham. [Reaggregation](gpd2_thyroxine.tsv) uses equal library weights and summed UMIs within a library. The hippocampal T4 minus injured vehicle difference for Gpd2 is +0.742 at day 7 (3 vs 3). Among cells with at least two of Tubb3, Map2, Rbfox3, Syn1 and Snap25 detected, it is +0.299, ranging from −0.046 to +0.659 on single-library omission. The one-marker and three-marker values are +0.531 and +0.433. These subsets differ in detection depth and cell composition. They do not identify a homogeneous neuronal population. Corresponding cortical day 7 values are +0.172 for all cells and −0.209 for the two-marker subset.

At day 21, [GSM7887414](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM7887414) has conflicting treatment fields. Four sham filenames disagree with the region labels (GSM7887403, GSM7887407, GSM7887410, GSM7887412). The primary view excludes discordant libraries. The hippocampal T4 contrast is −0.463 (2 vs 3) and stays negative under each labeling convention (−0.365 to −0.439). This comparison across cohorts cannot establish a within-animal reversal. Sham contrasts lacking two libraries per group are omitted. Raw library identity remains unresolved.

## WWOX models and comparator data

[Bulk](gpd2_bulk.tsv) and [nuclear](gpd2_nuclei.tsv) values use the same public inputs, weights and limitations as [the prior analysis](shuttle.md). Single-library and joint library plus neuronal-marker omissions assess sensitivity. The organoid lacks a resolved mouse-style CKMT1 symbol. Neither human paralog is inferred from this missing row. In GSE158684 one P17 hippocampal aggregate per arm precludes animal-level inference. The excitatory Slc16a7 contrast remains negative (−0.798 to −0.778) under four marker and depth definitions. Inhibitory Gpd2 reverses sign with a stricter marker rule. Neither subsampling nor different gene panels add animals.

[Span check](gpd2_span.tsv) compares protein-coding models with those spanning at least 90% of the maximum annotated genomic span per symbol. Controls match coding genes by maximum span and control abundance, each within 0.5 log₂ units or the nearest 100 in that space. Long genes can share technical and biological effects. [Exact reference check](gpd2_products.tsv) uses the Gene Compass sequence reader to find coding transcript models containing the complete reference sequence followed by a stop. The rat and human studies are not pooled with mouse sequence evidence. These TPM estimates are subject to ambiguous short reads, shared exons and annotation version. They do not identify translated products or prove that unmatched forms are inactive.

[Creatine](gpd2_creatine.tsv) reuses the [same hemisphere arrays](creatine_shuttle.md). Each estimate compares the mean log₂(1 + median intensity across assigned probes), with separate probe and array omission sensitivities. [Q transfer](gpd2_quinone.tsv) uses two within-row calculations from printed Table 3 of [Cottingham and Ragan](https://pmc.ncbi.nlm.nih.gov/articles/PMC1162303/?page=6). Neither analysis counts as additional biological replication.

## Reproduction

Run from this directory in a complete checkout with Python 3 and NumPy. FILES uses the [existing LEGEND public-data layout](processing.md), including the mouse Ensembl 92 annotated GRCm38 cDNA file. SCREEN has the two GSE110256 files used by the cortical preset. ARRAYS contains the GSE5140 matrix and GPL1261 annotation. T4 contains the extracted GSE247339 GEO matrices and genes files. SOFT is the GEO family SOFT text or gzip file with sample records. PROTEINS contains mouse UniProt FASTA exports named by uppercase gene symbol with .fa suffix for Q64521, Q8BPT6, O70451, Q9EPR4 and P13707 respectively. Check the sequence digests in gpd2_products.tsv. WORK is an empty local output folder for diagnostic results. Only aggregate outputs are included.

~~~sh
python3 -B gpd2_context.py bulk "$FILES" | cmp - gpd2_bulk.tsv
python3 -B gpd2_context.py nuclei "$FILES" | cmp - gpd2_nuclei.tsv
python3 -B gpd2_span.py "$FILES" | cmp - gpd2_span.tsv
python3 -B gpd2_products.py "$FILES" "$PROTEINS" | cmp - gpd2_products.tsv
python3 -B gpd2_comparators.py "$ARRAYS" | cmp - gpd2_creatine.tsv
python3 -B gpd2_comparators.py | cmp - gpd2_quinone.tsv
python3 -B gpd2_thyroxine.py "$T4" "$SOFT" | cmp - gpd2_thyroxine.tsv
python3 -B gpd2_screen.py "$SCREEN" "$FILES" "$WORK"
for table in counts mechanisms views
do
  cmp "$WORK/gpd2_$table.tsv" "gpd2_$table.tsv"
done
~~~
