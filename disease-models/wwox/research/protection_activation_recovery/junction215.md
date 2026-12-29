# Different glial junction partners in Wwox models

**Cross-model contrast.** In [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) the relative change in bulk Gja1/Gjc2, comparing astrocytic Cx43 with oligodendroglial Cx47, is about threefold in four comparisons. Divide each side by a separate lineage-associated reference before comparing. AS is the geometric mean of Aldh1l1, Aqp4, Sox9 and Hepacam. OL uses Mag, Mog, Opalin and Myrf. Neither panel is a cell count. Values are mutant/control ratios of geometric means. Use coding RNA where possible.

| Source | Bulk Gja1/Gjc2 | Gja1/AS | Gjc2/OL | Relative change of the two adjusted quantities | Single omissions |
|---|---:|---:|---:|---:|---:|
| P17 neuronal KO hippocampus | 3.337 | 0.527 | 0.504 | 1.045 | 0.983–1.081 |
| Nestin KO hippocampus | 3.018 | 0.570 | 0.248 | 2.293 | 2.141–2.455 |
| Global KO hippocampus | 2.947 | 0.723 | 0.713 | 1.014 | 0.880–1.168 |
| P17 neuronal KO cortex | 2.923 | 0.838 | 0.546 | 1.534 | 1.418–1.684 |
| P47T CTX | 0.909 | 0.814 | 1.007 | 0.808 | 0.779–0.848 |
| P47T PFC | 1.206 | 0.829 | 1.025 | 0.809 | 0.758–0.883 |
| P47T HPC | 0.923 | 0.698 | 0.952 | 0.733 | 0.665–0.918 |
| P47T CB | 0.830 | 1.051 | 0.961 | 1.093 | 1.011–1.188 |

**Reference challenge.** All 16 single AS × OL reference choices place the adjusted comparison above one in neuronal KO cortex and below one in each P47T forebrain region. In neuronal KO hippocampus nine place it below one, seven above. In the latter the coding estimate of 1.045 becomes 0.936 with all transcripts and 1.339 using the second coding panels. [Human organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) have at least one zero for MAG and OPALIN. No primary adjusted comparison is estimable without changing the question. A ratio near one can mask decreases on both sides.

**Within astrocyte-associated RNA.** [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) P47T Gja1/Gjb6 is 0.812, 0.805, 0.685 and 0.828 in table order. Equal-weight contrasts within sex give 0.797, 0.794, 0.675 and 0.797. As-extreme absolute log contrasts among assignments preserving sex margins occur in 1/100, 1/100, 1/100 and 2/18. These are exploratory marginal references. The same animal tags recur across regions. Gjb6/AS is 1.003, 1.031, 1.020 and 1.270. A rising denominator is crucial in cerebellum. Neuronal KO ratios are lower (0.751 and 0.666) but global KO hippocampus goes the other way (1.728). No uniform compensatory increase follows.

**Physical distinction.** [PMID 23637189, Figs. 6–8](https://pmc.ncbi.nlm.nih.gov/articles/PMC6618970/) shows loss of Cx47 protein with Cx43 deletion and preserved Cx47 distribution and phosphorylation with junctionally inactive Cx43 in a different background. The RNA and protein comparisons have different genetic controls. Neither RNA on both sides nor partner stabilization proves open channels. [PMID 33914858, Fig. 6](https://academic.oup.com/brain/article/144/10/3061/6259140) supports Wwox-dependent neuronal effects on glial maturation, an alternative to a specific junction defect.

**Route and context.** [PMID 29490274, Fig. 4A](https://edoc.mdc-berlin.de/id/eprint/17133/1/17133oa.pdf#page=8) in Cx47-null callosum gives normalized axonal responses 0.114 in control versus 0.141 after glial glucose loading. No benefit detected in eight experiments per group. [PMID 33472059, Fig. 3B](https://edoc.mdc-berlin.de/id/eprint/19884/1/19884oa.pdf#page=5) in Cx32/Cx47-deficient thalamus gives 46.6% versus 53.8%, with a different endpoint and similarly no detected benefit. Both are glucose deprivation. Neither identifies a single transport pore. [PMID 11746409, abstract](https://pubmed.ncbi.nlm.nih.gov/11746409/) finds preserved rat optic responses with either 20 mM lactate or pyruvate separately. White-matter regions cannot be pooled.

**Priority.** Keep creatine plus lactate and lactate plus pyruvate conditional. Require carbon transfer and axonal energy, extracellular potassium recovery, matched initial recruitment and delayed conduction at maintained glucose. A benefit on one tract in glucose withdrawal cannot supply evidence of delivery or added benefit in the other.

[Plan](plan215.md), [code](junction215.py), [folds](junction215.tsv), [nonzero support](support215.tsv), [single reference contrasts](tilt215.tsv). Single-gene levels use median log centering on positive rows with fixed scaling for omissions. Within-library ratios cancel this scale. Targeted results only. Next group repeated tags, separate numerator and denominator shifts, compare against similarly expressed astrocyte genes and test the relevance of Cx30 under ordinary activity.
