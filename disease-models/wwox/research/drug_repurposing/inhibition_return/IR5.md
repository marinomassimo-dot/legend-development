# IR5 · How far can reversal move?

**Decision.** Ask whether short events start with elevated chloride or incomplete recovery. Keep KCC2 potentiation as a conditional transport test under load. The large shift that made timing important in IR4 cannot be assumed after an isolated short event.

[Plan](ions_design.md) · [equations and code](anions.py) · [central scenarios](anion_central.tsv) · [sensitivity](anion_grid.tsv) · [boundary](kcc_boundary.tsv)

## 1. Quantitative transfer bound

[Raimondo et al., Figs. 4A–B and 5B](https://pmc.ncbi.nlm.nih.gov/articles/PMC3826072/) observed rat organotypic hippocampal neurons after tissue collection at P7. The duration analysis comprised 75 network events in 16 neurons. Events of 1–3 s were associated with a peak intracellular chloride increase of 2.2 ± 0.7 mM and a pH drop of 0.017 ± 0.003. Those are summaries for a subset. Neither 75 independent neurons nor the number of short events follows. Reported returns to baseline for chloride and pH were 219.6% and 319.8% of event duration. Those are relative times, not exponential time constants. [A distinct study, Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC10074576/) did not resolve a comparable short-event chloride rise in all cell classes.

Use E = RT/F ln[(Clᵢ + r HCO₃ᵢ)/(Clₒ + r HCO₃ₒ)] at 310.15 K. The central example uses 8, 130, 15 and 25 mM respectively, r=0.2 as in the [Viitanen analysis, mixed-anion methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC2876807/). At fixed CO₂ approximate the intracellular bicarbonate multiplier as 10 raised to the intracellular pH change. This assumes local equilibration and fixed extracellular composition. Combine reported peaks as if coincident. These are assumptions.

The central shift is +4.64 mV, from −67.01 to −62.38. The chloride load needed to reach −53 mV is +7.70 mM. Vary initial chloride 4–15, extracellular chloride 120–140, intracellular bicarbonate 10–20 and extracellular bicarbonate 20–30 mM. At r=0.2 and fixed CO₂ the short-event shift ranges from +2.73 to +8.10 mV. Eighteen of 153 grid points initially below −53 reach or cross it. None of the 60 starting at or below −68 do so. Even combining +2.9 mM with −0.014 pH as a sensitivity check, no scenario starting at or below −68 reaches −53 across the six CO₂ and buffering cases and four permeability ratios. The grid supplies no probability. −53 is a model comparison point, not a biological transition.

## 2. Hidden chloride and bicarbonate

The central pH term contributes −0.234 mV relative to keeping bicarbonate fixed during the same +2.2 mM load. If reversal is exactly back to baseline, a residual 0.017 pH drop can mask +0.115 mM chloride at constant CO₂. A residual 0.1 drop masks +0.617 mM. With 10% more intracellular CO₂ at the measured −0.017 pH shift the sign of the hidden chloride term reverses. A pure CO₂ change at fixed bicarbonate leaves it zero. No actual CO₂ change was measured here. [Using a different compartment](anion_mismatch.tsv) with −0.10 rather than the local −0.017 pH shift would overestimate chloride by 0.502 mM. Neither this mismatch nor the central bias accounts for a large reversal shift.

## 3. Potassium can change the interpretation

For an electroneutral KCC2 cycle use ln(Kᵢ Clᵢ / Kₒ Clₒ) as the ideal outward driving force in units of RT. It is not a flux. With Kᵢ 140, Clᵢ 8 and Clₒ 130 mM the direction flips at Kₒ 8.62 mM. At Clᵢ 10.2 the boundary rises to 10.98 mM. Isolated potassium and chloride rises move this drive oppositely. [Two constructed examples](anion_equivalent.tsv) have the same measured reversal and opposite small driving forces near equilibrium.

Under local excitatory drive, [reverse-mode evidence, Fig. 1B](https://pmc.ncbi.nlm.nih.gov/articles/PMC10480490/) includes astrocyte current rising from 405 to 512 pA (17 recordings) and extracellular potassium increment from 0.72 to 0.80 mM (13 electrode comparisons) with KCC2 blockade. These are separate indicators during synaptic activation with GABA receptors blocked. Under intense GABAergic activity [Viitanen et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2876807/) instead found that a cotransport inhibitor suppressed extracellular potassium transients and afterdischarges without an observed reduction in the measured intrapyramidal chloride loading. Pharmacological specificity and different circuits limit the comparison.

[Fig. 3G–I in an organotypic epilepsy model](https://pmc.ncbi.nlm.nih.gov/articles/PMC7986536/) gives a sharper control. With KCC2 blockade median chloride was 17.7 mM versus 12.1 in control, an unresolved pairwise difference. Subsequent spike blockade during sustained transporter inhibition brought it to 6.9 mM. Mean recovery time constant remained 185.5 s versus 188.1 under transporter blockade alone and 21.4 in control (24 paired cells across four slices, DIV14–21, p=0.993 for the two slow conditions). The final phase lacks further recurring discharges. The improved baseline therefore cannot certify restored extrusion during activity.

## 4. Which modulator?

[OV350, Fig. 3A–H](https://pmc.ncbi.nlm.nih.gov/articles/PMC10040380/) is an experimental KCC2 probe. In mouse hippocampal cultures DIV18–20 under action-potential and NKCC1 blockade, reported reversal means change from −75 to −85.1 mV after 15 min at 300 nM (five cultures). The arithmetic change is −10.1 mV. The paper also states −9.1 mV. Avoid treating this discrepancy as precision. The inferred chloride values do not independently confirm the shift.

In a separate intracellular chloride-load comparison, reported means are −59.3 vs −47.4 mV with compound and vehicle. Adding reported antagonist-induced shifts of +18.5 vs +7.9 mV gives approximately −40.8 vs −39.5 mV. The contrast narrows from 11.9 to 1.3 mV. This is consistent with target dependence, without an interaction test from raw paired data. The label 11K denotes inhibitor VU0463271. It is not a high-potassium challenge. Prefer the measured reversal to the inconsistent ordering of calculated chloride in the text.

In mouse slices pre-exposed before an induced challenge, latency to first event was unresolved (11.3 vs 10.5 min, p=0.256). The first-to-second interval increased from 2.6 to 4.2 min (p=0.005), and late recurrent activity appeared at 28.4 vs 12.4 min (p=0.010, seven mice). There is no paired demonstration of true functional recovery during this longer interval or of a creatine interaction. Use a matched returning challenge, physiological response and local K and chloride alongside event timing. If a longer interval only accompanies weaker input, retire the recovery interpretation.

## Conclusion and next questions

Keep the paired orders and individual scores. Prioritize a contrast at equal starting inhibition, competing effects on signal transfer and monitored potassium. A fresh reader suggested retaining all explanations of the same diminished potential. Prior discussion was visible. This is a proposal, without a second independent biological observation.

1. Can an identical diminished first voltage response arise from altered reversal alone, reduced conductance or a mixture at measured reference scales?
2. Which restoration improves inhibition with preservation of an informative input in those alternatives?
3. Does electrode timing or the chosen input strength determine which route looks better?
4. Which minimal second measurement distinguishes those routes and when would either be inadequate?
