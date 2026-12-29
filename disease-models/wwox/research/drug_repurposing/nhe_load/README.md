# Does protecting astrocyte pH draw on the reserve for glutamate uptake?

**Decision.** Test a state-dependent sodium burden in juvenile Wwox loss. Evidence for a general increase in the Na/H exchanger NHE1 is weak. The stronger observation is less pump RNA relative to Slc9a1 and to glutamate transporters. The data cannot establish preserved pH, reduced ATP, slower clearance or causality. Do not select an NHE1 inhibitor or change compound rankings on this basis.

**Scope.** The Atlas service at 01127953 lacked finding:nbc-ph-alternate. Local revision 482f60312 links the [bicarbonate hypothesis](../nbc_buffer/README.md) to [pump reserve](../atp1a2_ph/README.md). See the [initial rule](design.md) and [replay](methods.md). Ratios are loss/control. Marker stratification and comparisons to peer genes are exploratory.

## Where the original estimate fails

**Sensitivity.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) has one pooled hippocampal nuclear library per condition following neuronal Wwox deletion at the P17 sampling stage. The astrocytes may be responding to their environment. The earlier overlap-weighted 3.76× Slc9a1 estimate puts 72.3% of the control weighted numerator on one nucleus. Restricting adjustment to depth, cell identity, maturation, contamination and reactivity without Ttr gives 1.60×. With finer depth strata the ratio falls below one. Retire the 3.76× magnitude. See [selection diagnostics](support.tsv).

**Co-detection.** Of 227 control and 191 loss astrocyte-enriched profiles, 20 and 25 contain Slc9a1 (22 vs 29 UMIs). Among these, 17 and 19 also contain Atp1a2, Slc1a2 and Slc1a3, and 16 and 18 also contain Slc4a4. [Detection](contacts.tsv) does not show simultaneous membrane expression, spatial coupling or activity. Slc9a1 also occurs in 80/302 vs 64/191 excitatory-enriched profiles. Their depth-normalized ratio is 1.08 before weighting and 0.86 under overlap weights.

| Main astrocyte selection | Control / loss nuclei retained | Slc9a1 | Atp1a2 | Slc9a1 / Atp1a2 | Slc9a1 / Slc1a2 |
|---|---:|---:|---:|---:|---:|
| Unweighted, per depth | 227 / 191 | 1.35 | 0.68 | 2.00 | 0.98 |
| Shared depth, identity, stage and marker state | 191 / 168 | 1.28 | 0.71 | 1.80 | 0.91 |
| Finer depth bins | 167 / 162 | 0.83 | 0.73 | 1.14 | 0.58 |
| Shared strata plus Ttr detection | 129 / 106 | 1.31 | 0.82 | 1.60 | 0.97 |

**Relative burden.** Across [32 choices of depth boundaries](phase.tsv), Slc9a1 rises in 18, Atp1a2 falls in all 32, Slc9a1/Atp1a2 rises in all 32 (median 1.46) and Slc9a1/Slc1a3 falls in all 32 (median 0.58). Requiring shared Ttr detection retains the higher pump-relative ratio in 28/32 but concentrates weights. These are sensitivity tests of one pair of pools. An increasing ratio can arise from the denominator alone.

**State split.** In shared strata with any Gfap, Vim, Serpina3n, C3 or Lcn2 detected, Slc9a1 is 2.45× (4/64 vs 15/91 profiles positive for Slc9a1). Without those markers it is 0.745× (16/127 vs 6/77). The ratio of these changes is 3.29. The two directions persist across the 32 standard depth partitions in this selection. The wider selection weakens the negative arm. In the strict gate no Slc9a1-positive controls remain in the matched marker-positive arm, making its ratio undefined. The split relies heavily on Gfap. See [state detail](states.tsv) and [summary](state_summary.tsv). RNA dropout, conditioning on a disease response and changes in subpopulation can create this contrast. Marker-negative does not mean inactive.

**Specificity.** The split exceeds 143/150 [comparison genes](specificity.tsv) in the main gate. Using detection instead of abundance gives 145/150. In the wider gate with finer bins only 124/150 are below it for detection. Neither percentile is a probability, interaction test or replication. The contrast is worth testing within animals independently of the markers that suggested it.

## Other explanations and transfer

**Tissue contrast.** In [juvenile hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), neuronal deletion gives Slc9a1 ratios of 0.923 and 0.924 while Atp1a2 is 0.547 and 0.614. Slc9a1/Atp1a2 rises to 1.534 and 1.452 (single-library omissions 1.202–2.121 and 1.248–1.582, control/loss libraries 2/3 and 4/3). Slc9a1/Atp1a1 is 1.05 and 1.36. Attribution to all sodium pumps would be premature. [Regional data](bulk.tsv) use within-library ratios before taking group means. Nuclear and tissue results share a study family.

**Rival and boundary.** In [P47T hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) the Slc9a1/Atp1a2 ratio is 1.013 (5/5 libraries). In [week 15 human organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) SLC9A1 is 1.082× but ATP1A2 is 2.278× and their within-library ratio falls to 0.512 (2/4 libraries). In the [prior external controls](../nbc_buffer/challenge.tsv), P14 vs P21 [cortical astrocytes](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE272573) give 1.284. Kainate vs PBS [hippocampal astrocyte RiboTag RNA](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE237321) gives 1.339 vs 0.445 in tissue input. Immaturity and secondary reactivity can reproduce this sign. Neither age nor seizure burden is resolved in the same WWOX cells.

## Which functions were actually tested elsewhere?

**Acid recovery.** In [NHE1-null mouse cortical astrocytes](https://pubmed.ncbi.nlm.nih.gov/15013953/), acid recovery was impaired in bicarbonate-free conditions. Alternative transport in intact tissue remains possible. NHE1 exchanges ions without directly hydrolyzing ATP. Severe ATP depletion can itself inhibit NHE1, as in [AP-1 cells, Fig. 1A–B](https://pmc.ncbi.nlm.nih.gov/articles/PMC2185553/). That is a potential late failure mode and was not demonstrated in WWOX astrocytes.

**Timing counterexample.** In [mouse hippocampal astrocytes, Figs. 2–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879304/), blocking NHE1 after oxygen/glucose deprivation reduced intracellular sodium at one hour of reoxygenation from 22.1 to 13.3 mM. Glutamate release did not change significantly then. A later reduction of about 50% was reported at five hours (Fig. 4A, four cultures per reoxygenation group). Extracellular accumulation mixes release and uptake. Severe ischemia is a different challenge from repeated physiological firing.

**Pump control.** In [rat embryonic astrocyte cultures, Fig. 1B–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC4046997/), selective alpha2 inhibition raised bulk cellular sodium by 2 ± 0.1 mM and reduced D-aspartate uptake by 23 ± 4%. GLAST was detectable, GLT-1 was not. This makes the Slc1a3 comparison particularly relevant. In [cultured cortical astrocytes, Fig. 2](https://doi.org/10.1002/jnr.24020), glutamate transport lowered an ATP reporter signal. Thus an ATP fall can accompany successful uptake, and sparing ATP by taking up less glutamate would be a poor rescue.

## Matched biochemical comparisons

**Pump budget.** For one glutamate imported and its accompanying proton neutralized, compare inward bicarbonate transport with Na/H exchange under a simplified coupled-cycle model. With identical acid correction, complete substitution of NHE1 for inward NBCe1 increases sodium pump demand from 1.167 to 1.333 ATP equivalents per glutamate (+14.3%). These are conditional pump costs only. Replacing a different acid route changes this number. It does not apply when NBCe1 runs outward. [Assumptions and equations](methods.md).

**Capacity limit.** With enough ATP and pump turnover both routes support the same uptake. In an [illustrative binding constraint](budget.tsv), pump capacity of 4 sodium equivalents and 1.2 ATP available per intended glutamate allow full uptake with NBCe1 but at most 90% with NHE1. With only 3.5 sodium equivalents of pump capacity, extra ATP alone cannot restore the ceiling. At fixed full uptake the alternative is unpaid sodium clearance, altered pH or another route. No such rates or ATP reserves were measured in WWOX.

**Opposite effects.** An improved intracellular minus extracellular pH difference can aid inward glutamate transport. At fixed voltage, potassium and glutamate gradient a 0.10 unit improvement offsets up to an approximately 8% rise in the inside/outside sodium ratio. For a 5% rise the relative thermodynamic factor is 1.088, for a 10% rise it is 0.946. This [equilibrium comparison](drive.tsv) cannot predict uptake rate. It allows beneficial compensation despite an energetic cost.

**Decision test.** Compare juvenile Wwox and control astrocytes by independently identified state during repeated activity. At equal actual neural work and glutamate input, measure pH on both sides, local sodium, ATP/ADP with pH correction, local pump capacity and direct uptake separately from extracellular glutamate decay. Compare early and late responses. A second comparison should hold pH recovery equal while varying reliance on NHE1. Monitor voltage, potassium, glutamate release and evoked inhibition as controls.

- Higher NHE1 flux with preserved cellular pH, slower sodium and ATP recovery, and impaired uptake relieved at matched pH supports costly compensation.
- Preserved clearance and late neural output despite greater pump turnover support effective compensation. A lower ATP pool alone is insufficient.
- A defect that persists despite less NHE1 load and normal ATP favors pump capacity, localization or another transport constraint. Lower pH and worse clearance when NHE1 contribution falls argue against suppressing it. Consider an energy buffer only if ATP supply proves limiting and functional pump reserve remains.
