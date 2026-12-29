# 8 · One precursor, three competing fates

**Decision.** Nicotinic acid riboside (NaR) deserves a mechanistic comparison because free parent, mononucleotide and dinucleotide could have different effects. It fails the present requirement for simultaneous local NAD⁺ replenishment and suppressed consumption. Nicotinamide riboside (NR) is a different compound.

## 8.1 What counts as a dual mechanism?

[PMID 35198877, Fig. 6A–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC8844822/). NaR directly inhibits recombinant human SARM1 NADase in HPLC assays. The preliminary IC50 estimates are 87 µM for full length and 36 µM for SAM-TIR. The mixed inhibition Ki of 15 µM applies to SAM-TIR. This gives a route separate from allosteric NaMN. These are enzyme assay quantities. No measurement of free parent inside a WWOX bouton was located.

[PMID 34403688, Figs. 1D–E, 2C,E and 3A–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC8571713/). Following axotomy the medium concentration for half-protection was about 18 µM NaR under NAMPT inhibition. Comparing that result to the enzyme IC50 cannot establish target coverage. NaR alone failed to protect. NMNAT2 fell over fourfold within three hours. Combined treatment increased NaMN and NaAD and protected morphology despite persistent NAD⁺ depletion. Loss of both riboside kinases removed protection and their metabolite response, with NRK1 complementation supporting dependence. The direct parent route alone was insufficient under these conditions. Withdrawal from the endogenous NMN source could reduce competition with NaMN. Enhancing NAMPT simultaneously could therefore weaken this protection. This last interaction is a hypothesis.

[PMID 29893687, Fig. 7A–D](https://elifesciences.org/articles/33246#fig7). Dual-labeled NaR contributed to NAD in whole cells and mitochondrial preparations after four hours in non-neural cells, three biological replicates per comparison. Extraction plus analytical handling changed apparent NMN from NAD hydrolysis (A–B, n=2). Confirm spike recovery before calling an NMN surge. Label in a mitochondrial preparation could be imported as assembled NAD. It cannot localize synthesis to an axon or to its mitochondria.

## 8.2 A tradeoff involving uptake

[PMID 33573263, Fig. 4A–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC7866510/). In HEK293 cells, extra ENT1, ENT2 or ENT4 alone produced no clear disappearance of extracellular NaR at 24 h. Co-expression with NRK2 enabled consumption, with inhibitor sensitivity for the NRK2 plus ENT1 condition. Extracellular NAM increase was unresolved. [PMID 26385918, Fig. 7A–C](https://pmc.ncbi.nlm.nih.gov/articles/PMC4646395/) also documents donor-dependent rescue by conditioned media containing NaR and potentially NR. Source attribution in mixed tissue requires direct tracing.

**Provisional upstream fork.** Kinase trapping could improve total uptake while reducing intracellular free NaR available for direct inhibition. The outcome could be a rise in NaMN, with or without conversion through NaAD to NAD⁺. Measure parent and products separately. A falling extracellular concentration and protected axons could coexist with low presynaptic NAD⁺. A contrasting result would be labeled NAD rising in viable boutons under preserved firing, no early rise in SARM1-dependent cleavage and preserved late release, without blocking NAMPT.

[GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) allows a test of visibility. In the depth and state matched excitatory selection, at least one of Slc29a1/2/4 plus Nmrk1/2 plus Nmnat2 is detectable in 8 of 1,270 control and 8 of 1,076 S-KO nuclei. Adding Nadsyn1 leaves 1 and 0. Weighted masses on 935 per side are 1 and 0, versus 0.657 and 0.018 under conditional independence of detection given strata. Both stricter groups have zero. Nmrk2 has one UMI per group in the broad selection. Nampt plus Nmnat2 has 144 and 93 nuclei, with joint weights 109.60 and 81.29 versus 109.80 and 80.40 expected from marginal detection. Different panel lengths prevent comparing capacity. The zero is uninformative. One pooled matrix per arm, no live flux or assured protein-null state in any individual nucleus.

## 8.3 A decreasing NMN/NAD⁺ ratio can accompany faster exchange

[PMID 43106601, supplement p. 13](https://doi.org/10.1038/s44386-026-00094-x). Original comparisons using the same recombinant grid as [cycle 1](cycle1.md). Each transition decreases NMN/NAD⁺. A step refers to a successive concentration in the measured grid. The last column requires a rise exceeding 10% both before and after subtracting the matched zero-NAD row background.

| Range of both inputs in µM | Steps NAD⁺, NMN | Exchange increases | Both rises >10% |
|---|---|---:|---:|
| 15–360 | +1, −1 | 8/36 | 4/36 |
| 15–360 | +1, 0 | 23/42 | 15/42 |
| 15–360 | +2, +1 | 29/30 | 22/30 |
| 43.3–360 | +2, +1 | 11/12 | 6/12 |
| 8.84–612 | +2, +1 | 49/56 | 37/56 |

Example with NMN and NAD⁺ both initially 15, then 25.5 and 43.3 µM. Ratio falls from 1 to 0.589 while PC6 exchange rises from 8.4 to 20.5 RFU/s. At the second point the reporter would have to fall by 59% merely to match the first value under proportional scaling. This arithmetic does not specify a drug concentration, acceptable biological margin or change in allosteric activation. More substrate can increase exchange through unchanged active enzyme. Overlapping comparisons in one representative experiment cannot estimate a population frequency. Direct hydrolysis with recovery controls, early absolute SARM1-attributable products and restoration of NAD⁺ and output at equal work remain required.

## 8.4 Evidence at partial inhibition

[PMID 42380289, Fig. S1A–B](https://pmc.ncbi.nlm.nih.gov/articles/PMC13267061/). EV-99 shows no comparable low-exposure collapse of ATP-based viability under the weak vacor challenge in SH-SY5Y. Representative of two experiments. The result also applies to the NAMPT inhibitor FK866 in this assay. Neither result excludes transient activation. [PMID 35994671, Fig. 2C–F and Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9436332/) separates the C311-dependent EV-99 effect and suppression of vacor-induced cADPR from the optimized methylamide MY-9B. Pairing evidence across two compounds would overstate the case. Use EV-99 as a partial-challenge comparator and MY-9B with its stereochemical control as the selectivity comparison. The same candidate must pass both.

Recompute with `python3 -B ratio_test.py /folder/with/kinetics.pdf` and `python3 -B capture.py /folder/GSE158684`. [Grid](ratio_test.tsv) · [all core pairs](ratio_pairs.tsv) · [coverage](capture.tsv) · [joint detection](capture_joint.tsv). These diagnostic calculations do not add independent biological samples.

Next distinguish direct cleavage from apparent consumption, test which other consumer has a neuronal rationale, examine whether inhibition could impede DNA repair, and establish what would justify a pair over a single mechanism.
