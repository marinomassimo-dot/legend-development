# WOREE | Can NPY identify which axons need energetic support?

**Decision.** Use NPY to challenge the cell assignment and developmental stage of an energy hypothesis. Withhold an NPY intervention. Before interpreting less NMNAT2 RNA as evidence for SARM1 inhibition, check axonal NMNAT2 protein, local NMN and NAD, catalytic activity and delivery of inhibitory spikes in the same neural population. [Functional benchmark](inhibition.md) · [Compound choices](decisions.md) · [Overview](README.md)

## 1. A human observation that points in the opposite direction

**Human WWOX.** In [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), the WT libraries have 97 and 286 estimated NPY counts. The four KO libraries have 2–4 each. The KO/WT ratio of arithmetic means is 0.0131 after size adjustment, 0.0135 using gene CPM and 0.0194 relative to the geometric mean of SYN1, SNAP25, SYT1 and MAP2. Refit after dropping each library gives 0.0092–0.0220. The largest scaled KO value is 3.5% of the smaller WT value. Of 3,097 other genes with scaled WT means within a factor of two, only POU3F4 reaches an equally low ratio (0.0075). This comparison describes an unusual observation selected after inspecting the data. It supplies no discovery error rate.

**Sampling limit.** [Original study, Fig. 4 and library preparation](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/). These are week-15 mixed cerebral organoids on one WiBR3 background. One WT library failed QC, another was excluded after clustering. Only 15 allocations of two controls among six libraries are possible even if exchangeability holds. There is no independent genetic replication here. Clone and differentiation effects remain possible. RNA abundance does not measure peptide release.

**The surrounding signal.** GAD1, GAD2, SLC32A1 and SST ratios are 11.12, 3.87, 9.76 and 10.40. Small and heterogeneous control counts magnify these estimates. GAD1 alone spans 6–129 in WT. A global loss of all inhibitory markers predicts the wrong sign. PVALB is too sparse (2–11 WT, 13–21 KO) to assign the NPY change to mature fast-spiking cells.

**Energy sensitivity.** The denominator can change the research priority. Dividing by a neuronal marker set is a sensitivity analysis. Markers themselves can change with genotype.

| KO/WT | Size adjusted | Relative to four neuronal markers |
|---|---:|---:|
| NMNAT2 | 0.588 | 0.865 |
| SARM1 | 1.099 | 1.624 |
| SLC25A51 | 0.949 | 1.419 |
| NADK2 | 0.677 | 1.002 |
| CKB | 0.760 | 1.123 |
| SLC6A8 | 1.256 | 1.896 |
| MPC1 | 0.857 | 1.296 |

The expression contrast alone cannot decide between mitochondrial NAD transport, deficient pyruvate oxidation and limited phosphocreatine buffering. The NMNAT2 signal warrants a local check. Its magnitude shrinks with the alternative denominator and the libraries overlap.

## 2. Try to explain the signal without a peptide lesion

**Reference check.** The [two-month human organoid browser](https://cells.ucsc.edu/?ds=brain-dev-organoids+organoid-2month-human) associated with [Kanton et al.](https://pubmed.ncbi.nlm.nih.gov/31619793/) contains 49,153 cells, 20 organoid labels and seven line labels. Compare classes within organoid and pooled UMI decile using smaller group size as weight. Percentages below are detection frequencies. These are cross-sectional classes in another study with no WWOX contrast. The order of columns is a biological comparison, not observed lineage tracing.

| Detection | Ganglionic eminence progenitors | MGE/CGE inhibitory neurons |
|---|---:|---:|
| NPY | 29.91% | 10.62% |
| GAD1 or GAD2 | 36.10% | 73.36% |
| SST | 3.98% | 18.67% |
| MKI67 | 36.08% | 2.80% |
| POU3F4 | 9.21% | 11.81% |
| NMNAT2 | 0.83% | 19.72% |
| SARM1 | 5.39% | 5.04% |
| SLC25A51 | 2.66% | 2.64% |

The shared weight is 1,722 per class. Progenitors have more NPY detections in all nine organoids with at least ten units of overlap. The difference remains among cells with GAD1 or GAD2 detected (32.74% vs 11.90%, weight 822, seven of seven) and with MKI67 undetected (27.62% vs 10.31%). Organoids can share a line. Non-detection does not establish a non-cycling state.

**Counterprediction.** A greater contribution from the MGE/CGE class could lower NPY while increasing GAD and SST. It predicts higher POU3F4 and NMNAT2 detection. Both bulk abundances instead fall in WWOX KO. For lateral ganglionic eminence inhibitory neurons versus their progenitor comparator and cortical excitatory neurons versus cortical progenitors, NPY detection also falls while NMNAT2 rises. In the cortical comparison POU3F4 falls as well. A single shift misses part of the pattern. Multiple shifts, regionalization, clone effects or within-state regulation remain possible. Frequencies in this reference cannot be fitted directly to the magnitude of the bulk fold change.

## 3. Two ways to falsify a WWOX-specific interpretation

**Another Wwox model.** [P47T homozygotes](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), [150–280 days](https://pmc.ncbi.nlm.nih.gov/articles/PMC10835625/), have higher Npy RNA across the four sampled regions. Hippocampal Npy is 3.47 (omit one 2.87–4.32), Pvalb 0.99 and Npy2r 0.61. Thus the association with low Pvalb in [P17 neuronal deletion](inhibition.md) is dispensable for higher bulk Npy. The allele, age and cell composition differ. Tissues share animal tags. Across the four regions these are not four independent replications. Sex-balanced hippocampal Npy is 3.47 with 2/100 within-sex assignments at least as extreme. This is exploratory and assumes exchangeability within sex. We used deposited labels including their sex imbalance.

**Acquired epilepsy controls.** High Npy with low Pvalb also occurs after provoked status in mice without an engineered Wwox lesion. Compare only time-matched groups. Fold changes are ratios of geometric means after within-contrast size adjustment.

| Tissue and contrast | Npy | Pvalb | Npy2r | Sarm1 | Slc25a51 | Ckb/Nadk2 |
|---|---:|---:|---:|---:|---:|---:|
| P47T hippocampus | 3.47 | 0.99 | 0.61 | 0.91 | 0.91 | 1.24 |
| P47T parietal cortex | 2.97 | 1.05 | 0.54 | 1.23 | 0.96 | 1.15 |
| CA1 12 h | 3.21 | 0.48 | 0.24 | 0.77 | 1.08 | 1.94 |
| CA1 36 h | 7.62 | 0.50 | 0.72 | 0.64 | 0.92 | 1.67 |
| CA1 72 h | 3.25 | 0.69 | 2.72 | 0.86 | 0.90 | 1.01 |
| Hippocampus day 3 | 3.48 | 0.33 | 0.86 | 0.61 | 0.86 | 1.31 |
| Hippocampus day 7 | 2.37 | 0.53 | 0.29 | 0.65 | 0.84 | 0.95 |
| Hippocampus day 14 | 1.79 | 0.41 | 0.67 | 0.77 | 0.94 | 0.90 |

[CA1 sections, pilocarpine](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE241219) have three libraries per group. Six and 24 hours lack contemporaneous comparators and are excluded. [Hippocampus, intra-amygdala kainate versus saline](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE319769) has six per group at each time. These models do not form one trajectory. Both tissue injury and altered cellular representation could generate the associations.

**A second caution.** Even Ckb/Nadk2, unusual in the [mosaic screen](specificity.md), rises early in both acquired models and returns towards one or below. In CA1 at 12 h Ckb is 0.99 and Nadk2 is 0.51. A high ratio need not mean stronger creatine buffering. The comparison spans different tissues, ages and assays. It challenges specificity without explaining the mosaic result.

## 4. Decision for a compound comparison

**Sign depends on the circuit.** In epileptic rat dentate tissue, blocking Y2 with BIIE0246 increased recurrent mossy-fibre excitation [Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC6725947/). In thalamic reticular cells, a Y1-sensitive slow hyperpolarization instead acts on inhibitory neurons [Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6740476/). Less excitation reaching an interneuron can also reduce its recruitment [prior check](inhibition.md). These studies cannot select the direction of NPY modulation for a child with WOREE.

**Conditional test.** Compare lineage composition and within-class NPY and NMNAT2 at matched stage and region. If only the proportions change, drop the cell-intrinsic link. If both remain low, test whether axonal NAD loss and failed spike arrival precede poor inhibition. A SARM1 inhibitor becomes informative only with evidence of local NAD cleavage attributable to SARM1. A preserved axonal response with less inhibitory charge per arrival redirects the question to terminal supply or postsynaptic chloride. Require matched input, actual arrivals, inhibitory charge per command, recovery on the next train and concurrent excitatory output. A quieter circuit alone cannot establish recovery.

## Replay

Set ROOT to the absolute path of this directory and run from the input cache described in the [overview](README.md), including the GSE156243 input from the sibling redox replay. Scripts retain gene-level aggregates. No personal data are required.

```sh
mkdir -p out
python3 -B "$ROOT/early.py" out
python3 -B "$ROOT/cortical.py" cache/cortex out
python3 -B "$ROOT/transition.py" cache/rhythm out
```

[Human table](early.tsv) · [expression-matched background](early_reference.tsv) · [reference classes](cortical.tsv) · [matched comparisons](cortical_match.tsv) · [mouse contrasts](transition.tsv). The human analysis uses the same Salmon release as the other organoid checks. The mouse calculation fixes size factors for library omissions. Ratios within libraries cancel them. No pseudocounts. The mouse table excludes genes with zeros in a contrast and lists unadjusted allocation counts. P47T regions have five WT and five mutant libraries except cerebellum with four and three. The two injury series use all label allocations within time point. The reference browser checks the cached files against a manifest. None of the leave-one ranges are confidence intervals.

### Source index

The human bulk comparison uses [PMID 34268881](https://pubmed.ncbi.nlm.nih.gov/34268881/) and the developmental reference uses [PMID 31619793](https://pubmed.ncbi.nlm.nih.gov/31619793/). Mouse datasets correspond to P47T [PMID 36828035](https://pubmed.ncbi.nlm.nih.gov/36828035/), CA1 [PMID 38092829](https://pubmed.ncbi.nlm.nih.gov/38092829/) and kainate [PMID 42230582](https://pubmed.ncbi.nlm.nih.gov/42230582/). The circuit comparison uses [PMID 15716408](https://pubmed.ncbi.nlm.nih.gov/15716408/) and [PMID 14573544](https://pubmed.ncbi.nlm.nih.gov/14573544/). These are the same studies cited above.
