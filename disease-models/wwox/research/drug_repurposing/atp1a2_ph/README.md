# Does a smaller astrocytic ATP1A2 reserve help glutamine export at a cost?

**Verdict.** Test delayed ion recovery first in the juvenile neuronal Wwox deletion model. The RNA imbalance survives technical challenges. Slower maturation and increased transporter transcription could explain part of it. A protective glutamine response is physically possible for a limited range of gradients. There is no demonstration of lower pump activity, impaired clearance or protective export in WOREE. No compound promotion follows.

**Atlas route.** The server snapshot 01a6d08a lacked the prior sodium finding. Revision 926659c06 links [creatine and glial glutamine transfer](../creatine_glul/README.md) to the sodium question. See [initial prediction](design.md) and [methods](methods.md). Ratios compare loss with control unless specified. The two external challenges and relative gene ranks are exploratory.

## Where the WWOX evidence stops

**Pump and uptake.** [Repudi et al., Fig. 3A,F](https://academic.oup.com/brain/article/144/10/3061/6259140) and [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) concern neuronal Wwox deletion in juvenile mice. The P17 hippocampal libraries contain 3,182 control and 2,920 loss nuclei, one pool each. Astrocytes can respond secondarily. After balancing depth, proxy maturation, reactivity and contamination, Atp1a2 is 0.772× (962 vs 633 raw UMIs), Slc1a2 is 1.249× and Slc1a3 is 1.929×. Compare the [weighted profiles](pools.tsv) below. RNA cannot quantify transporter load.

| Selection | Control / loss nuclei | Atp1a2 | Atp1a2 / Slc1a2 | Atp1a2 / Slc1a3 | Slc4a4 |
|---|---:|---:|---:|---:|---:|
| Main | 227 / 191 | 0.772 | 0.618 | 0.400 | 0.752 |
| Strict | 106 / 92 | 0.799 | 0.684 | 0.424 | 0.806 |
| Wider | 421 / 363 | 0.718 | 0.606 | 0.390 | 0.792 |

**Specificity.** With [equal depth and reassignment](redraw.tsv), both pump-to-transporter ratios fall in all 512 technical draws at each depth. Atp1a2 alone falls in 512 and 500. Against 150 [RNA comparators](peers.tsv) matched on pooled abundance and selected share, Atp1a2 is around the 26th and 25th percentile, Slc1a3 around the 99th and 95th. Relative transporter enrichment stands out more than pump loss. Matching is approximate, particularly for very abundant transcripts. These draws reuse one pair of pools.

**Alternative pump.** Atp1a1 rises 1.80× in the main analysis with just 21 and 33 UMIs. It rises in 326 and 302 of 512 adjusted draws. Atp1b2 rises 1.85×. Neither observation establishes assembled pumps at the right membrane. As an illustration, if alpha2 supplies 75% of local turnover and loses 25% of that contribution, alpha1 must supply 1.75× its own baseline to maintain total turnover. This [identity](reserve.tsv) assumes two interchangeable contributions. No such functional fractions are measured here.

**Bicarbonate and glutamine.** Slc4a4 (NBCe1) falls in 497 and 510 adjusted draws, alongside Atp1a2. Their ratio shifts from 0.94 to 1.17 across depths. Slc38a3 (SNAT3) moves from 0.84× in the main analysis to redraw medians 2.14× and 1.75×. Only 30 of 227 vs 20 of 191 [profiles](presence.tsv) detect all four of Atp1a2, Slc1a2, Slc4a4 and Slc38a3. Sparse nuclear detection cannot establish absence, colocalization or flux. Neither the sign of a pH change nor that of net glutamine transfer is determined.

**Regional check.** In [hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) from the same study family, neuronal deletion yields Atp1a2 ratios of 0.547 and 0.614 across 2/3 and 4/3 control/loss libraries. Relative to eight astrocyte markers the ratios are 0.787 and 0.717. Relative to Slc1a3 they are 0.729 and 0.722 with every single omission below one. Relative to Slc1a2 they are 0.950 and 0.963, with omission ranges crossing one. Thus only part of the nuclear pattern survives in tissue. See [regional ratios](bulk.tsv).

**Transfer limit.** [P47T hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) gives 0.993× (5/5 libraries). In [week 15 human organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) ATP1A2 is 2.278× (2/4 libraries), 1.023× relative to astrocyte markers (single omissions 0.923–1.147) and 2.21× relative to SLC1A3. SLC4A4 is 2.074×. Tissue composition, stage, allele and deletion scope differ. No human astrocyte deficit follows from these data.

**Developmental rival.** In [male cortical astrocytes](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE272573), P14 relative to P21 (4 vs 3 libraries) gives 0.907 for Atp1a2/Slc1a2 and 0.780 for Atp1a2/Slc1a3. Both signs recur without Wwox loss. P7 vs P14 gives 1.356 and 0.852. In [epileptic hippocampal astrocyte RiboTag RNA](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE237321), kainate vs PBS (3/3 libraries) gives 2.573 and 1.661, both opposite to the nuclear pattern. Both stay above one on every single omission. See [control contrasts](challenge.tsv). Neither series estimates a WWOX effect. This leaves maturational delay credible and weakens a universal response to seizures. Reactive changes and reverse causation remain open.

## Why the same sodium rise can have two consequences

**Gradient comparison.** [System N coupling](https://pubmed.ncbi.nlm.nih.gov/11850497/) and [rat perisynaptic astrocytes](https://pubmed.ncbi.nlm.nih.gov/28272791/) motivate a reversible sodium and glutamine step with proton exchange. [GLT-1 stoichiometry](https://pubmed.ncbi.nlm.nih.gov/9822723/) implies a steeper sodium dependence for inward glutamate transport. At fixed amino acid gradients, voltage and potassium, assume a 20% higher intracellular to extracellular sodium ratio. The dimensionless factors below compare exp(−ΔG/RT) with baseline. They are neither flux ratios nor probabilities. Above one means more favorable than baseline, with absolute direction still unknown.

| Change in pHi minus pHo | SNAT3 outward factor | GLT-1 inward factor |
|---|---:|---:|
| −0.10 | 0.953 | 0.460 |
| 0 | 1.200 | 0.579 |
| +0.10 | 1.511 | 0.729 |
| +0.25 | 2.134 | 1.029 |

**pH switch.** The outward advantage vanishes at −0.079 pH units in this example. Inward glutamate transport regains its reference factor at +0.238. Depolarization or higher external potassium pushes the latter threshold further up. An altered glutamine gradient also moves the first threshold. [Astrocyte subpopulations](https://pmc.ncbi.nlm.nih.gov/articles/PMC7545092/) show divergent pH responses to neural activity, and [seizure-like events](https://pubmed.ncbi.nlm.nih.gov/27358457/) can alkalinize astrocytes. Less bicarbonate export could spare cellular base at the expense of extracellular buffering. Less inward bicarbonate transport could have the opposite effect. Measure both sides. See [scenario grid](gradients.tsv).

**Functional transfer.** In primary astrocytes, [selective alpha2 inhibition](https://pmc.ncbi.nlm.nih.gov/articles/PMC4046997/) reduced glutamate transport by 23% despite an approximately 2 mM increase in global intracellular sodium. In a separate migraine model, [Romanos et al., Fig. 4B–C](https://pmc.ncbi.nlm.nih.gov/articles/PMC7274778/) restored astrocytic wild-type Atp1a2. Potassium-linked current decay shortened from 2.66 to 2.14 s (9 vs 10 cells, 4 mice per arm, reported P = 0.02), and glutamate transporter current decay at 50 Hz from 3.24 to 2.46 ms (10 vs 12 cells). These are current kinetics. GLAST also changed. Neither test isolates WWOX biology or demonstrates a seizure outcome.

## One comparison that can change the decision

**Next comparison.** Compare juvenile neuronal loss with and without normalization of local astrocytic alpha2 activity against matched controls, after impairment is documented. Confirm surface function and match the actual first response and total spikes. Separate early and late responses. Track astrocytic sodium and ATP recovery, intracellular and extracellular pH, and extracellular potassium and glutamate decay. Pair net labeled glutamine delivery with evoked inhibition and excitation, chloride driving force and spontaneous activity. A response caused by less work fails the comparison.

- Faster clearance and restored late inhibition without increased excitation support a harmful reserve deficit. A transient export gain can still coexist.
- Preserved clearance at baseline and worse late inhibition after normalization, with less glutamine transfer and unchanged excitatory recruitment, support a protective trade-off. Verify mediation by restoring precursor availability independently.
- Normal local pump capacity despite lower RNA, or no change after verified normalization, lowers priority for alpha2. Investigate stage, transporter localization or bicarbonate handling. Test creatine only where energy recovery lags and usable pump capacity remains.
