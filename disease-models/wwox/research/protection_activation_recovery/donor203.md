# Which route can actually add succinyl-CoA for another ketone?

Cycle 203 · Public, exploratory science. [Starting questions and panel](plan203.md). The possible partner for D-BHB is triheptanoin (prescription drug for LC-FAOD). Its direct test here is whether odd-chain delivery can support additional ketone activation. A separate benefit from adding carbon to the citric acid cycle remains possible.

## 1 · What crosses into brain?

**Route ambiguity.** [PMID 23072752, Figs. 1, 3–4, Table 1 and accompanying results](https://pmc.ncbi.nlm.nih.gov/articles/PMC3564188/). After [5,6,7-¹³C₃]heptanoate the brain propionyl-CoA M+3 enrichment is about 70% in both control and G1D, whereas succinyl-CoA enrichment is 2.14% and 2.28%. Different pool sizes and turnover prohibit estimating a conversion fraction by division. The labelled terminal three carbons can arrive via either intact heptanoate or hepatic C5 products. Plasma glucose also gains label. A greater fractional M+3 enrichment of glutamine than glutamate in G1D is consistent with glial metabolism but cannot localize the source in a neuron.

[PMID 19666922, Fig. 2B and assay description](https://pmc.ncbi.nlm.nih.gov/articles/PMC2788830/) estimates about 40% of heptanoate propionyl moieties going to C5 ketones in perfused rat liver under the studied conditions. The assay groups the two C5 species together. This share is **not** an estimate of the fraction reaching a brain compartment.

## 2 · Two routes with opposite early implications

**First-pass balance.** [PMID 19666922, introduction and references 11–13](https://pmc.ncbi.nlm.nih.gov/articles/PMC2788830/) describes extrahepatic C5 activation by 3-oxoacid CoA transferase. Use this as a pathway assumption. It was not measured in Wwox. In the proposed route a C5 ketoacid initially consumes one succinyl-CoA equivalent via SCOT, releasing succinate. Thiolysis provides one acetyl-CoA and one propionyl-CoA. Propionyl-CoA carboxylation and the methylmalonyl route can return at most one succinyl-CoA directly from this propionyl group. Direct heptanoate oxidation does not incur that particular first transfer, although activation, free CoA and ATP still matter. See [PCCA annotation](https://www.uniprot.org/uniprot/P05165) and [PCC structure](https://doi.org/10.1038/nature09302).

Per incoming odd-chain propionyl equivalent let c be the fraction entering through C5 and using SCOT and r the fraction of all incoming equivalents already returned as succinyl-CoA in the same compartment. The **direct first-pass difference is r − c**. On a purely C5 route, even r = 1 gives zero additional directly available succinyl-CoA after paying for its own activation. With 60% return and 80% via C5 the illustrative difference is −0.20. With 60% return and 20% via C5 it is +0.40. [441 bookkeeping cases](balance203.tsv) describe the boundary only.

**Alternative mechanism.** The transfer leaves a four-carbon succinate molecule. Zero net direct succinyl-CoA increment can therefore coexist with additional TCA intermediates, later regeneration, use of acetyl-CoA, or useful glial support. The equation deliberately omits later TCA passes, competing reactions, alternative enzymes and net ATP yield. The original collaboration between C7 and C4 is least secure specifically when the C5 relay dominates and the test requires immediate net donation of succinyl-CoA. A delayed or indirect benefit remains open.

## 3 · Does Wwox show a shared propionyl conversion signal?

**Expression comparison.** [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425). Within-library geometric mean of PCCA, PCCB, MCEE and MMUT divided by the matrix panel or OXCT1 and ACAT1. Compare on the log scale. [Mouse](https://www.ncbi.nlm.nih.gov/gene/17850) and [human](https://www.ncbi.nlm.nih.gov/gene/4594) MUT is accepted only when one alias is positive throughout. The early tissue contrast is coding TPM, organoids are gene values, P47T uses equal weights for male and female contrasts.

| Model | Odd / matrix fold | Odd / OXCT1 and ACAT1 fold | Components lower vs matrix |
|---|---:|---:|---:|
| P17 S hippocampus | 0.919 | 0.850 | 2/4 |
| P17 N hippocampus | 0.911 | 1.172 | 3/4 |
| P17 whole KO hippocampus | 0.941 | 0.764 | 3/4 |
| P17 S cortex | 1.025 | 1.168 | 2/4 |
| Human organoids, one background | 1.024 | 1.067 | 2/4 |
| P47T cortex | 0.855 | 0.912 | 4/4 |
| P47T prefrontal | 0.872 | 0.952 | 4/4 |
| P47T hippocampus | 0.904 | 0.947 | 4/4 |
| P47T cerebellum | 1.180 | 1.033 | 0/4 |

**Scope test.** A general deficit fails. For P47T cortex omitting one library gives 0.843–0.872 relative to the matrix, omitting one component on either side 0.837–0.880. Only one of 100 sex-constrained assignments is as extreme in absolute log contrast. Against the shared enzymes that becomes 18/100. Cerebellum reverses the relative direction. P47T regions are repeated contexts from one family of samples. Small allocation tails for selected comparisons are descriptive and unadjusted. No activity, limiting subunit, intracellular pool or net flux follows.

**New discrepancy.** In S hippocampus coding Pcca changes by 0.487 and Pccb by 0.992, in cortex 0.704 and 1.408. Their within-sample ratio therefore changes by about 0.49 and 0.50. Both PCCA and PCCB rise in unnormalized organoid gene estimates, with a ratio above one. This post hoc subunit imbalance merits a check against transcript structure and composition before suggesting a cofactor. More biotin could not be assumed to replace a limiting protein.

## 4 · Exposure and the decision

**Delivery.** [PMID 36859467, Table 6 and results](https://www.nature.com/articles/s41598-023-30578-z) finds weak agreement of circulating C5 forms after C7 (r = 0.36). One form cannot stand in for the other or for CNS exposure. [PMID 37268656, Figs. 2–3](https://www.nature.com/articles/s41598-023-36001-x) reports blood BHB changing from 3.82 to 2.67 mM in the diet study. Replacing dietary fat and comparing fasting to post-C7 prevents attribution to cerebral transport competition. This was not an exogenous D-BHB monoester comparison.

**Contrary endpoints.** [PMID 35441706, abstract](https://pubmed.ncbi.nlm.nih.gov/35441706/) gives a 13.5% seizure-frequency difference versus placebo, p = 0.58. [PMID 38725190, abstract](https://pubmed.ncbi.nlm.nih.gov/38725190/) gives a median treatment difference of 1.46 for disabling movement events per four weeks, interval −1.12 to 4.36, p = 0.2684. Separate controlled GLUT1 deficiency studies provide no convincing transfer to the proposed pair. Neither evaluates WOREE, mechanism-selected cells or the proposed combination.

**Priority.** [PMID 36197967, Fig. 8B](https://pmc.ncbi.nlm.nih.gov/articles/PMC10276203/) used a C5 metabolite directly. Weaken the immediate donor rationale for triheptanoin plus D-BHB. Retain the already exploratory position for a conditional comparison. At matched C4 availability separate direct C7, C5 ketoacid and C5 hydroxyacid and the timing of succinyl-CoA regeneration. Require an increase in C4-derived oxidation and useful late inhibition versus each single at comparable work. Better function without increased C4 oxidation reopens the indirect route and does not validate the proposed donor mechanism.

## Replay and next four

[carbon203.py](carbon203.py) uses the pinned readers of cycles 176 and 178. [Genes](genes203.tsv), [panel results](module203.tsv), [gene omissions](cuts203.tsv) and [balance script](balance203.py). Omit sets with nonpositive components. DLST is unavailable in one positive coding set. Library omission in P47T requires all sex-by-genotype cells to remain represented. Targeted results, abstracts and pathway annotations only.

1. Does Pcca versus Pccb survive a check of isoforms and coding completeness?
2. Can development, class representation or genomic region explain the ratio?
3. Is biotin supply separable from protein assembly and actual activity?
4. Which early or late functional observation would justify retaining the more complex C7 comparison?
