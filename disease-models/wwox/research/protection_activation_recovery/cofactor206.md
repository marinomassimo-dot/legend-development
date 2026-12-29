# Is the tissue signal preserved in a neuron?

Cycle 206 · [Cell comparison plan](plan206.md). [Cycle 205](mixture205.md) found that a specific set of cell multipliers was insufficient to account for the carboxylase result. Direct cell observations have priority over that inference. The new lead is a **denominator change** in cortical Pvalb-labelled cells. Its distinctness from other neurons remains to be tested.

## 1 · Early hippocampal nuclei

**Pooled nuclei.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684). Within a single control and a single S-KO hippocampal pool at P17, match on depth quintiles inside rule A2 from [cycle 201](sources201.md). Pcca/Pccb changes by 1.214 over all nuclei, 1.045 in excitatory, 0.993 in inhibitory, 0.822 in astrocyte and 2.798 in oligodendroglial profiles. Excitatory ratios of pooled counts normalized to matched depth give 0.986. Disjoint B2 markers give 1.197 for mean excitatory CPM. These results contradict a simple transfer of the approximate halving in bulk to every affected neuron. Intronic signal, cell size, selected nuclei and bulk transcript annotation differ.

**Transport and utilization.** In A2 excitatory cells, Slc5a6/Hlcs is 0.606. Slc5a6 is sparse (38/52 S-KO/control UMIs), with only 1/2 UMIs in the endothelial class before matching. Pank1, Pank2 and Pank3 are 0.690, 0.658 and 1.086. Pank2 remains lower in B2 at 0.682 and in AB2 at 0.604. The direction agrees with [earlier selections](traffic.md) on the same material. Agreement does not confer independence. No vascular deficit can be diagnosed from this sampling.

## 2 · Complementary postnatal perturbation

**Mosaic design.** [PMID 42039528, preprint, Fig. 1 and methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [public expression browser](https://cells.ucsc.edu/?ds=whole-brain-perturb). Target assignment from P16 with collection P37–44 in the methods, after reported seizure onset in the S model. The reported average editing estimate in other targets does not specify Wwox protein loss here. Compare labelled nuclei to each of two control groups on same source, batch, annotated subclass and depth quintile. Weight strata by the smaller count. Retain the two control comparisons separately. Whole-study sample totals do not indicate support for a specific contrast.

**Transfer check.** Matched changes in mean per-nucleus CPM, non-target / safe-target comparisons shown in that order. Overlap is the sum of the smaller stratum counts.

| Class | Overlap | Wwox | Pank2 | Pcca/Pccb |
|---|---:|---:|---:|---:|
| Hippocampal excitatory | 112 / 102 | 0.793 / 0.699 | 1.023 / 1.0097 | 0.843 / 0.919 |
| Cortical excitatory | 423 / 408 | 0.93 / 0.97 | 1.022 / 1.01 | 1.08 / 1.16 |
| Cortical inhibitory | 201 / 197 | 0.83 / 0.79 | 0.95 / 0.83 | 0.94 / 0.91 |
| Cortical Pvalb | 99 / 98 | 0.77 / 0.76 | 0.972 / 0.922 | 0.800 / 0.793 |

The P17 Pank2 decrease does not transfer to later labelled hippocampal excitatory cells. A negative comparison is conditional on the strength of the perturbation, surviving cells, age, neighbourhood, regional coverage and the property measured. One Wwox-labelled endothelial nucleus, one oligodendrocyte and zero OPCs across the broad classes rule out a useful cell comparison for those populations.

**Pvalb lead.** In cortical Pvalb, Pcca changes by 1.085 and 1.094, Pccb by 1.356 and 1.380. Across single litter omissions the respective Pcca/Pccb intervals are 0.732–0.891 and 0.749–0.883. Pooled ratios move toward one (0.866 and 0.867). This is an exploratory subgroup, nested in the cortical inhibitory comparison. It is not evidence that the relative change differs from the rest of the inhibitory population. More Pccb estimate is not equivalent to less Pcca capacity.

## 3 · Why improved firing after metabolic support is not necessarily faster recovery

**Functional contrast.** [PMID 27516453, Figs. 1F and 5A–B](https://pmc.ncbi.nlm.nih.gov/articles/PMC5048368/). In a PANK2 disease model, untreated neurons exhibit maximal firing of 3 ± 2 versus 13 ± 1 Hz in controls (13/14 cells). With prolonged extracellular CoA the authors report more surviving mutant neurons and more cells capable of repetitive firing, 8/21 to 11/14. The untreated fraction computed directly is 38.1%, not the printed 33%. The reported increase is a change in the proportion of functional cells. A paired recovery rate is unavailable.

**Selection counterexample.** If the reported threefold change in surviving neurons applied to the sampling frame of Fig. 5B and cell sampling were representative, relative numbers with mature firing would change by 6.19 and others by 1.04. A hypothetical initial fraction of 60% capable of mature firing and an overall untreated survival of 25% allows these fractions without conversion of any individual. The necessary survival probabilities are approximately 16% and 39% before versus 98% and 40% after, by group. These are constructed bounds, not reconstructed cell histories. The two assays are not paired. Selection alone is mathematically possible. Track the same baseline-competent cells and measure late response after matched initial activity alongside the number still viable.

## 4 · What was delivered?

**Molecular identity.** [PMID 26322826, abstract](https://pubmed.ncbi.nlm.nih.gov/26322826/) shows extracellular hydrolysis of CoA and intracellular rebuilding from phosphopantetheine. Exogenous CoA activity in one neuronal culture therefore does not identify the species crossing the cell membrane or the blood–brain barrier. This is a comparator for precursor handling. It does not establish that the C5 carbon route is impaired.

**Priority.** [PMID 27516453](https://pubmed.ncbi.nlm.nih.gov/27516453/) increases the value of recording both survival and actual evoked performance. It cannot rank B5 with PZ-2891 over BBP-671 with BHB for WWOX. Neither has a verified paired incremental response in this model. Keep the C7 with BHB test conditional, without assigning deficient propionyl utilization to Pvalb cells.

## Audit

[pools206.py](pools206.py) applies the cycle 201 reader. [Origin](origin206.tsv), [support](support206.tsv), [state](stage206.tsv). [matched206.py](matched206.py) compares [nuclear ratios](nuclear206.tsv) and the [pinned public feature subset](cofactor206.sha256) from UCSC. Reuse statecell metadata and the repository range reader for the named expression features. [Coverage](coverage206.tsv), [supported averages](selected206.tsv), [sensitivity](mosaic206.tsv). Reported support counts are raw sums before applying weights to supported strata. [Selection example](selection206.py) and [results](selection206.tsv). Targeted results only.

1. Does the Pvalb contrast differ directly from other GABAergic neurons in the same sources?
2. Could library depth, target assignment or an unusual denominator explain it?
3. Is any analogous change observed in markers of energy use and temporally precise release?
4. Which functional comparison could distinguish compensatory enzyme expression from a real metabolic limitation?
