# Cycle 270 · More fuel and less access can coexist

## Lactate challenge and receptor challenge are distinct

**Transport signal.** [PMID 35247821, Figs. 3–4 and S1 as described in Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC8894274/). In cortical neurons, lower MCT2 expression diminished both cytosolic and mitochondrial calcium responses to lactate. Membrane-proximal extracellular acidification was examined with targeted reporters in transfected CHO cells. Do not equate that pH trace with a direct measurement of proton export at the inhibitory bouton. A transporter-dependent calcium signal need not imply successful sustained output.

**Receptor dependence.** [PMID 30926749, Figs. 2e, 3a–c and Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6554634/). L-lactate reduced spontaneous calcium spiking by about 40% in mouse cortical WT cultures with no corresponding detected reduction in Hcar1-null cultures. A separate challenge with a receptor agonist, 3Cl-HBA, reduced evoked firing at 150 pA by 45% in five WT cells. These observations can coexist with lactate utilization and say little about the net effect in circuits.

**Resolution check.** The same paper describes a first-spike command grid from 0 in steps of 50 pA. A mean over five such observations would be a multiple of 10 pA. Table 3 reports 78.6 and 93.6 pA. A finer search, an offset, repeated measurements or interpolation might account for this. The tabulated time constant also increases (16.4 to 18.8 ms) where prose says decrease. Retain the directional firing observation and avoid assigning an exact threshold shift or time constant without clarification.

**Passive alternative.** Table 3 gives resting potential −59.3 to −62.9 mV and input resistance 97.3 to 77.5 MΩ. The initial mean current times resistance would be 7.65 mV. A fixed excursion predicts 98.7 pA in the new condition. Fixing absolute threshold predicts 145.1 pA. These linear group-mean illustrations are sensitive to the constraint, use no within-cell covariance and cannot identify the conductance.

## Presence of a network response versus its strength

**Glucose context.** [PMID 41048117, Figs. 2–4 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC12498266/) reports preserved hippocampal gamma activity under MCT1/2 blockade with 5 or 2.5 mM glucose. In 1 mM glucose plus 8 mM lactate, 7/13 slices showed oscillations and none of 11 did under blockade. This contrast tests the need for transport in that setting. It does not show that adding lactate improves a network already supplied with glucose.

**Missing comparison.** The direct low-glucose comparison, 1/7 without versus 7/13 with supplemental lactate, gives +39.56 percentage points and two-sided Fisher p = 0.158 treating slices as independent. The comparisons to 11/11 at 5 mM glucose give 0.00038 and 0.0162. That difference between two p-values cannot establish the added benefit. The direction is interesting and the small counts leave substantial uncertainty.

**Animal sensitivity.** Fig. 4 has 13 slices from five animals versus 11 from two with blocker. The slice-based p = 0.0059 reproduces the caption. At the extreme, positive slices might represent one through five animals. If donors were disjoint, an illustrative binary endpoint of any positive slice per donor could give p = 1 to 0.0476 depending on distribution. One animal with many slices could dominate. Donor overlap and within-animal observations are unknown here. This changes the estimand and is not an adjusted test.

**Terminal demand.** [PMID 34432991, Figs. 4, 9 and 10](https://pmc.ncbi.nlm.nih.gov/articles/PMC8560424/) separates transmission failures from depression at calyx. Glycolytic dependence during immature sustained stimulation gives way to stronger oxidative dependence after hearing onset. Loss of axonal propagation was inferred from complete failures between robust responses. ATP depletion at failure was modeled. These data do not establish greater oral efficacy of either fuel or a selective PV deficit.

**Decision.** A synthetic first response falling 100 to 75 and second falling 70 to 60 increases second/first from 70% to 80%. Rank late absolute charge per command, probability of impulse arrival and charge per arrival separately. Preserve physiological glucose. Require both a maintained weak first response and useful second output at matched initial work. No reason to promote lactate or discard it across all contexts.

Targeted results, captions and command methods only. Replay standard-library arithmetic with `python3 access270.py OUT` and compare [output](access270.tsv). All inferred bounds are conditional and unrelated to clinical treatment.

## Next four

1. Does measured cortical firing increase with lactate in an activity-controlled experiment?
2. Does KATP dependence survive a genotype comparison and removal of individual observations?
3. Can the starting activity, neuronal subtype or normalization distinguish opposing results?
4. Which functional outcome would move creatine with lactate ahead of creatine with pyruvate?
