# Cycle 264 · When can astrocytes improve bicarbonate influx and glutamate uptake together?

**Decision.** Ask whether there is *any* voltage at which both inward driving forces could improve, then check whether the cell reaches it. The distinction matters for recovery of small inputs after a stronger event. A signal reporting less intracellular acidification, less oxidation or more ATP would leave this question open. These are exploratory predictions in external systems. There is no demonstration of this sequence in WWOX deficiency.

## A necessary joint condition

**Window.** Use the [GLT-1 stoichiometry, PMID 9822723, Eq 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6793325/) and the 1 Na⁺ to 2 bicarbonate model in [PMID 38067105, Appendix A, Tables A2–A3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10705779/). Define a, k, g and q as fold changes from the initial intracellular/extracellular sodium, extracellular/intracellular potassium, intracellular/extracellular glutamate and intracellular/extracellular CO₂ ratios respectively. Define d as the change of pHi minus pHo, x as the change of inside-relative voltage divided by RT/F. Use activities approximated by concentrations, fixed stoichiometry and near-equilibrium CO₂/bicarbonate chemistry in both compartments. The changes in inward free energy divided by RT are

- NBCe1, ln(a q²) + 2 d ln(10) − x.
- EAAT, ln(a³ k g) − d ln(10) + 2x.

Both improve when both expressions are negative. The interval ln(a q²) + 2 d ln(10) < x < [d ln(10) − ln(a³ k g)] / 2 exists exactly when **a⁵ k g q⁴ 10^(3d) < 1**. Voltage alone helps one at the expense of the other. The fifth power combines two constraints. It is not a fifth-order sodium dependence of either transporter. A lost margin can coexist with both transporters operating inward. The independent masked arithmetic check recovered the same condition.

**Boundary crossing.** At a = 1.10, k = 1.40, g = q = 1 and d = −0.10 the product is 1.130. Decreasing q by 5% gives 0.920 and a window just 1.05 mV wide, between −11.86 and −10.81 mV relative to baseline. Unchanged voltage still fails. Raising extracellular glutamate tenfold at fixed intracellular content changes the first product to 0.113. Extra glutamate facilitating its own inward transport is a larger substrate load, so this cannot rank interventions. CO₂, pH and bicarbonate are interdependent. These are algebraic sensitivities.

**Stoichiometry.** For m bicarbonates per sodium the condition becomes a^(3m−1) k^(m−1) g^(m−1) q^(2m) 10^((m+1)d) < 1 for m > 1. At d = −0.15 with the other inputs unchanged, m = 2 gives 0.800 while m = 3 gives 1.055. Nothing here determines native stoichiometry or accounts for uncoupled currents, membrane abundance or reaction rates.

## A time-dependent counterexample

**Two control profiles.** Digitize control examples from the genetic comparison (WT, C–D) and the drug comparison (vehicle/control, A–B) in Fig 2 of PMID 38067105. Pair each with the separate common extracellular and voltage examples in Fig 3, aligned to the onset of a 120 s metabolic interruption. No mutant or inhibitor traces enter these two projections. Fig 2 and Fig 3 represent different recordings. Even intracellular measurements use different indicators. The two projections share inputs and are not paired recordings, group means, replicates or WWOX data. The paper gives the underlying data on request. Use the graphics directly and avoid fitting the reported high-order functions.

**Time structure.** With g = q = 1 and stable intracellular K, at 120 s the illustrative WT trajectory gives a +10.4 mV gain on the NBC side and a −48.8 mV change on the EAAT side. Their units are distance to a voltage boundary, with different charges. Across 36 sensitivity settings the ranges are +8.4 to +16.0 and −57.3 to −37.3 mV. At 180 s both are below baseline in this projection, −6.9 and −46.5 mV. The other control gives +3.2 and −64.3 mV at 180 s. A claim that the two drives always fall together during washout fails on the examples. Neither profile measures clearance.

**Absolute scale.** At the stated model and recording baselines of −83 mV, Na 12.1/156.3 mM, K 146/2.5 mM, pHi/o 7.32/7.35 and a chosen 1 mM intracellular glutamate, the zero-drive external concentration is about 0.012 nM at RT/F = 25.35 mV. A 47-fold rise at 120 s in the first example would put it near 0.57 nM. The independent CA1 receptor-based estimate near 25 nM [PMID 17804634, abstract](https://pubmed.ncbi.nlm.nih.gov/17804634/) illustrates why loss of margin does not establish outward transport. No local glutamate value was measured for this projection.

**Sharing.** Hippocampal sodium spread depends on Cx30/Cx43 [PMID 22025386, abstract](https://pubmed.ncbi.nlm.nih.gov/22025386/). In two equal-volume compartments let one have 4 mM excess sodium, with opposite potassium changes to conserve charge. Isolate that exchange at fixed voltage, pH and extracellular concentrations. Equalization takes the donor zero-drive factor from 2.422 to 1.604 while raising the receiver from 1.000 to 1.604. The mean decreases from 1.711 to 1.604. For a weighted mean, the original donor must carry more than 42.5% of the weight for a net gain. No claim follows about which input actually benefits. Volume, local voltage, counterions, pump work and release can each reverse the ranking.

## What an antioxidant could change

**Transporter state.** In [PMID 26152695, Fig 3A–I and results referring to S4B–C](https://pmc.ncbi.nlm.nih.gov/articles/PMC4746709/), a double-cysteine change in rat GLT1 expressed in HEK cells spared uptake after S-nitrosocysteine, despite reduced surface abundance of both forms. The synaptosome outcome is the DHK-sensitive fraction, three mice per group. It cannot establish faster clearance near an astrocyte. [PMID 11730698, abstract](https://pubmed.ncbi.nlm.nih.gov/11730698/) separates peroxide stress from isolated GSH loss. Partial recovery with thiol reduction or GSH ester, and no rescue by ascorbate in that comparison, challenge a generic antioxidant interpretation.

**Load dependence.** The same HEK study reports 81% lower apparent Km and 84% lower Vmax for WT GLT1. Under a one-substrate Michaelis–Menten illustration the rate ratio is 0.16(1+t)/(0.19+t), t being substrate divided by the original Km. Its limiting value at low substrate is 0.842, at the original Km 0.269 and at saturation 0.16. Thus a large rescue at high load need not translate to a similar effect on weak responses. This assumes unchanged driving forces and excludes exchange, localization and mixed transporter populations. Half percentage point rounding bounds are not uncertainty intervals.

**Energy cost.** Fig 5B–C of PMID 38067105 shows ATeam ratio drops of 10.4% vs 8.6% with NBC inhibition during the metabolic interruption (39 vs 33 cells, three animals each). This intervention changes pH and sodium concurrently. In a separate [C6 cell study, PMID 24556569, abstract](https://pubmed.ncbi.nlm.nih.gov/24556569/), NAC pretreatment limited injury and GSH loss. Neither experiment demonstrates improved clearance or recruitment after recovery, or joint target engagement by the compounds under consideration.

**Selection.** Keep NAC with pyruvate conditional on a thiol-sensitive kinetic defect persisting after metabolic recovery. Keep creatine with pyruvate conditional on limited energy reserve and refill. Compare against each component and vehicle. Require preserved first and subsequent weak recruitment at matched workload and no excess spontaneous discharge. Distinguish voltage, surface transport capacity, release and glutamate decay in both the previously active and neighboring locations. If ATP and thiol measures recover while nearby weak inputs deteriorate, neither combination earns priority on those biomarkers.

## Reproduction and limits

From this directory run python3 profile264.py CACHE OUT then python3 spread264.py OUT. Create OUT first. Requires NumPy and Poppler pdfimages. Public [CC BY source PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10705779.1/PMC10705779.1.pdf), identified by SHA256 in the script. Adaptation is approximate numerical extraction. panel264.tsv records changes from hand-calibrated baselines in mV, pH units and mM. joint264.tsv contains synthetic time matches and bounds264.tsv varies raster threshold/window, timing from bar or duration band, intracellular lag by ±30 s and RT/F 25.35 vs 26.7 mV. Undefined support remains missing. sign264.tsv, stoich264.tsv, share264.tsv and rate264.tsv are synthetic. Targeted results, captions, appendix and abstracts only. No causal inference from cross-study arithmetic. A blinded method reading checks algebra only.

## Next four

1. Can active recruitment and passive voltage sag be separated in the same recorded motor cortical neurons?
2. Does Kcnq5 or an alternative conductance track threshold within Pvalb cells after subtype and preparation controls?
3. Does an antioxidant transcript panel help predict recruitment after accounting for identity and recording quality?
4. Which aspect of the load-dependent hypothesis survives when transferred to Wwox perturbation data and which pair would that justify retaining?
