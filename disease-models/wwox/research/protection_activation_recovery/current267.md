# Cycle 267 · Could a small cortical acid tail change a potassium brake?

## Keep the extracellular measurement distinct from the channel model

**Observed input.** [Theparambil et al., PMID 33033238, Fig. 7f](https://pmc.ncbi.nlm.nih.gov/articles/PMC7545092/) is the same public source workbook as [243](phase243.md). Take one mean time series per animal. Recenter to the first eight seconds. During recording seconds 30–50, after the approximately 10–30 s forepaw stimulus, 14 mice with mosaic astrocyte NBCe1 reduction differ by −0.02146 pH units from seven vehicles. Neither absolute local pH nor a neuronal response in Wwox mutants was recorded here.

**Voltage calibration.** [Prole et al., PMID 14638935, Fig. 1B–D, 2B–C, 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2229592/). HEK KCNQ2/3 inhibition was referenced to pH 7.4 at the end of 1.5 s pulses. The half-block point at −60 mV cannot be inserted as a voltage-independent occupancy curve. Slow activation may exaggerate inhibition. Increasing external K blunted the maximum-current effect but spared the midpoint shift. Original external K was 2.5 mM at room temperature.

**Two projections.** Model the relative pH changes within each animal, then average the modeled response within the interval, then across animals. Use Fig. 1C–D slopes for the shift in half-activation voltage and the fractional loss of maximal current, fixing the Boltzmann slope to 11.1 mV. Separately interpolate the three parameters between Fig. 1B pH anchors. At a hypothetical common pH 7.4 and −60 mV, induced minus vehicle outward current changes by −1.34 and −1.52 percentage points of baseline. Omitting any one per group simultaneously gives −1.53 to −1.14 points in the first model. This measures sensitivity to observations. At pH 7.2 the contrasts become −1.80 and −1.90. At −10 mV with pH 7.4 they shrink to −0.49 and −0.45. Later at 70–90 s, −60 mV and pH 7.4, the two differences are −0.71 and −0.91. Both calculations reuse one experiment and omit kinetic filtering.

**Subunit limit.** [PMID 15963599, abstract](https://pubmed.ncbi.nlm.nih.gov/15963599/) reports pKa 6.1 for mouse KCNQ5 in oocytes. Imposing a unit Hill slope on this half-point would give −0.24 points at common pH 7.4 in the first interval. Lack of matched voltage, heteromer composition, expression system and slope prevents a quantitative ordering. [266](independent266.md) already weakened selection by Kcnq5 RNA.

## A sign change under voltage clamp need not survive in free voltage

**Fixed voltage.** Take ideal K activities 3.5 and 140 mM and RT/F 26.7 mV as a second scenario. Assume independence of gating and K for a local sensitivity check only. For outward current G(V,pH)(V−EK), an extra change in K outside the induced cells shifts EK by (RT/F) ln(Knew/Kold). Maintaining −60 mV, approximately −0.068 or −0.077 mM in the induced group cancels the 30–50 s pH difference. An extra −0.1 mM reverses the sign to +0.65 or +0.46 points. Alternatively at constant K a voltage increase of 0.126 or 0.143 mV suffices. Neither offset was measured alongside that response.

**Voltage tracking.** Let λ be dV/dEK, holding pH fixed for this derivative. The outward current response to a small EK change vanishes at λ = 1 / [1 + (V−EK) d ln G / dV]. At the anchor λ is 0.244. With half tracking and the same −0.1 mM, the combined differences instead become −3.42 and −3.60 points. Even less outward Kv7 current can accompany a more negative voltage and poorer recruitment. Neither the K perturbation nor λ can be assigned to Cx30 or Cx43 from a pH electrode.

## Three different kinds of recovery

**Lipid clock.** [PMID 12165472, abstract](https://pubmed.ncbi.nlm.nih.gov/12165472/) reports an ATP requirement for M-current recovery after muscarinic inhibition. [PMID 26818524, Fig. 1B–H](https://pmc.ncbi.nlm.nih.gov/articles/PMC4728732/) finds recovery time constants near 42 versus 123 s after agonist removal in sympathetic neurons versus transfected cells, yet 24 versus 10 s after selective phosphatase activation. [PMID 20100891, Fig. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC2812502/) also separates lipid-depletion routes. The order can reverse with the substrate left available. This supports measuring PIP2 recovery independently. It does not show that ATP had already recovered.

**KATP alternative.** [PMID 10611378, Fig. 5C–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC24813/) reports a change of apparent ATP inhibition midpoint from 297.3 to 7.9 µM after muscarinic activation with pinacidil in transfected Kir6.2/SUR2A cells. [PMID 12205184, Fig. 2B](https://pmc.ncbi.nlm.nih.gov/articles/PMC2290504/) shows a shift from 7 to 30 µM when the intracellular face of Kir6.2/SUR1 patches went from pH 7.4 to 6.8. The relevant side of the membrane and SUR subunit differ. Recovery after muscarinic suppression alone does not identify a Kv7 mechanism.

**Redox cost.** [PMID 17024175, Fig. 6–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC1618113/) shows peroxide increased threshold current from 29 to 40 pA and reduced firing in sympathetic neurons. In separate hippocampal injury comparisons normalized dye uptake rose from 0.48 to 0.64 with XE991 and fell from 0.33 to 0.22 with retigabine. Different injury baselines prevent a head-to-head comparison. Preserving cells and lowering recruitment threshold may diverge.

**Native alternative.** An independent public reader prompted direct checks of [PMID 21248136, Fig. 5d–g](https://pmc.ncbi.nlm.nih.gov/articles/PMC3073477/) and [PMID 21503158, Fig. 4A–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC3074506/). Scavenging attenuated burst recruitment in amygdala with no detected low-rate effect. Catalase lowered firing of nigral inhibitory neurons from 16.6 to 10.1 Hz and made timing less regular. Neither establishes that glutathione synthesis, NAC or sulforaphane would act the same way.

**Functional counterexample.** [PMID 35256530, Fig. 8A–E](https://pmc.ncbi.nlm.nih.gov/articles/PMC9034779/). In rat calyx, XE991 increased initial transmission but reduced mean EPSC over events 301–400 from 266 to 202 pA (five recordings) and increased late failures at 333 Hz. Specialized terminal and extreme frequency. Require initial near-threshold recruitment, late fidelity and subsequent recovery. Do not select an antioxidant, energy pair or Kv7 opener by initial firing alone.

Targeted results, captions, recording methods and indicated abstracts only. Replay with NumPy and the [242 workbook](replay242.md) using `python3 current267.py 41467_2020_18756_MOESM4_ESM.xlsx OUT`. Compare both TSVs bytewise. All inferences are biological comparisons for research. None establishes a treatment sequence.

## Next four

1. Does a pH sensor in a mammalian synaptic cleft report the same sign as the cortical interstitium?
2. Can intracellular acidification itself increase extracellular adenosine without a change in substrate supply?
3. Can the two processes gate the first weak input and the persistence of a response in opposite directions?
4. Which recovery comparisons need explicit compartment and timing controls to remain interpretable?
