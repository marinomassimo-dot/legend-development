# IR8 · A longer inhibitory response and the next signal

## 1. What the WWOX data resolve

[Bretón et al., mouse neocortical recordings and Results referring to Fig. S3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/) describe a later deflection peaking 97 ± 31 ms after stimulation in neuronal Wwox mutants (six animals). This is a network readout. The delay does not supply a synaptic reversal or a conductance. Their Fig. 4 spontaneous inhibitory currents were recorded with intracellular KCl. A new review of the published comparisons and the [AES 2026 abstract 1.019](https://aesnet.org/abstractslisting/cellular-and-circuit-dysfunction-driving-targeted-therapy-in-wwox-epilepsy) did not identify a native chloride comparison of returning responses conditional on terminal arrival. Partial abstract coverage leaves unpublished observations open.

A counterweight comes from [human WWOX-deficient organoids, Fig. 1D–F](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/). At week 10, GAD67 staining increased with similar VGLUT1. The endpoint was area of staining normalized by nuclei (eight WT and eight KO organoids from three batches per group). This could reflect cell composition or feedback. It does not measure output per interneuron or refilling. The same study family contributed the organoid transcript table in IR7.

## 2. A real dissociation and an important boundary

[Karlsson et al., Fig. 7A–B](https://pmc.ncbi.nlm.nih.gov/articles/PMC3226965/) report a separation between conductance and anion recovery in isolated rat medial preoptic neurons (3–5 weeks). GABA conductance recovered with a time constant of 13 ± 2 seconds in eight cells. Fig. 7A shows recovered conductance and persistently reduced current after 38 seconds in one example. The chloride fit is 31 ± 5 minutes with GABA and glycine pooled (text n = 8, caption ten neurons in the plot). The gramicidin recording avoids pipette chloride dialysis, but the prior chloride level was deliberately adjusted and bicarbonate was excluded. The agonist load was large. The result establishes the possibility of the dissociation. Its time constants cannot be applied to a juvenile cortical inhibitory synapse.

[Pathak et al., Figs. 2Ai–ii and 3A–C](https://pmc.ncbi.nlm.nih.gov/articles/PMC2211568/) reported a complementary distinction in rat dentate cells a week after status epilepticus. Cells with apparently normal baseline reversal showed the largest change from baseline with repeated inhibitory input, while the initially abnormal subgroup reached the most depolarized final value. This targeted check used the indexed Results and figure descriptions. No independent animal denominators were recovered for that subgroup. Classifying on baseline also couples measurement error to the change score. Keep absolute final values alongside within-cell changes.

## 3. A compound-specific constraint

[Modgil et al., Figs. 1–3, Table 2 and Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5148695/) measured mouse dentate granule cells at 3–5 weeks. Acute ganaxolone exposure at 100 nM for 10 minutes prolonged spontaneous inhibitory current decay from 14.4 ± 0.5 to 23.6 ± 2.9 ms (paired p = 0.04, six cells). Peak amplitude was 54.2 to 55.1 pA (p = 0.07). Tonic current rose from 42.1 to 78.8 pA (six cells, paired p = 0.004). A different exposure followed by washout did not show a statistically resolved sustained tonic gain (seven cells, p = 0.14). The permeant ions, brain region and channel populations can all differ from WWOX loss. [An Fmr1 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6371020/) used SGE-516. That is a different compound.

For isolated exponential tails at unchanged peak, the fraction remaining after 20 ms rises from 0.249 to 0.428. Our peak-normalized two-exponential proxy adds a 0.45 ms rise. Its integral rises by 58.3%. These kinetic changes can affect subsequent responses even when the peak barely moves. We modeled a change in kinetics under imposed conditions. There is no conversion from applied bath concentration to brain exposure, no measured loading in the ganaxolone study and no assumed WWOX dose response.

**A useful adverse comparison.** [Gramicidin recordings in rat hippocampal cultures DIV18–21, Results on Figs. 1, 3, 4, 6 and 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC3735799/) separated modulation from firing control. After glutamate, diazepam prolonged postsynaptic potentials from 163 to 340 ms despite depolarizing responses, compared with 90 to 196 ms before (eight cells). Its suppression of firing fell from 84% to 57% in a comparison of ten cells. With carbachol, firing rose from 33 to 134 spikes/min and the reported mean of within-cell suppression percentages stayed at 80% (ten cells). Ratios of the group means need not give the same percentages. Increased firing alone was insufficient to explain the earlier loss.

In the same paper propofol retained 94% suppression after glutamate compared with 97% at baseline (15 cells), with a reversal shift from −82 to −48 mV in nine cells. Input resistance after glutamate fell from 335 to 266 MΩ with propofol (nine cells) and changed from 246 to 244 MΩ with diazepam (eight). Different groups and additional targets preclude attributing the difference entirely to shunting. This counters a universal claim that a positive reversal shift must defeat all inhibitory modulation. It also shows why the tonic component merits a separate comparison. Neither compound result identifies the effect of ganaxolone, and global suppression of spontaneous firing does not demonstrate useful transfer.

## 4. Gain, recovery and added value

[Plan](duration_design.md) · [code](duration.cpp) · [outcomes](duration_panel.tsv) · [paired positions](duration_pair.tsv) · [arm summaries](duration_arms.tsv) · [checks](duration_validation.tsv)

These are calculations on 288 profiles, not observed responders. Take the first eight and last four amplitudes in the PV-ex short-gap single-spike summary in [IR2](pulse_curve.tsv) as a *shape reference*. Only positions 1–4 and 9–12 enter the probes. Divide by the initial amplitude. This substitutes a voltage ratio for the unknown relative conductance. The pulse before the gap is not used as the new reference. Compare the first returning event and the fourth, each against its own pre-gap position. In the latter calculation three prior inhibitory events are imposed at 20 ms intervals, without excitatory drive until the last probe. The intervening train and its chloride burden are represented by a starting state. The cell does not generate a train or seizures.

Use the IR6 weak input calibrated at a 50% firing probability without inhibition and the stronger input at 1.2 times the 95% threshold drive. Use the same input amplitudes. Reference eligibility requires at least ten percentage points of weak-input veto and ≥80% timely transmission of the stronger signal. A usable gain requires five more points of weak-input veto and timely strong transmission ≥80% and within five points below both reference and short-decay comparator. A premature spike fails the strong test. A recovery additionally requires a deficit of ten points before correction and a return within five points below reference. A gain in an already functional condition is insufficient.

**Matched comparison.** With inhibition arriving 3 ms first, 138 profiles meet both pre-event guards. Relative to the shorter response at −62.38 mV, longer decay gives 62 usable gains on the first input and 128 on the fourth. In 60 the advantage spans both positions. The table keeps the same 138 profiles throughout.

| Change to the short response | Usable on first | Usable on fourth | Worse veto by ≥5 points, first / fourth |
|---|---:|---:|---:|
| Longer, fixed peak and reversal | 62 | 128 | 0 / 0 |
| Longer, extra 1.282 mM chloride | 0 | 7 | 8 / 64 |
| Longer, same integrated conductance | 0 | 1 | 62 / 0 |
| Return reversal to baseline | 101 | 137 | 0 / 0 |
| Restore reversal and prolong response | 106 | 137 | 0 / 0 |

At equal integral a lower peak is required. With unchanged peak, prolongation in this model mainly helps through *added* area. The added-chloride example scales the 2.2 mM excess by 1.583, changing reversal to −59.88 mV. No such loading under ganaxolone was measured. Sensitivity to the extra load is evaluated separately. If the threshold is raised from five to ten points, prolonged decay alone provides 0 first and 99 fourth gains at the original shift. At simultaneous onset in 115 jointly eligible profiles there are 0 first and 82 fourth gains at the original five-point threshold.

**Against each single.** After resetting reversal no profile in the matched fourth-probe subset retains a ten-point deficit, even though prolongation can further increase veto in 113. Among the 29 with a remaining first-probe deficit, adding prolongation meets recovery in four of the 29. With the larger, position-specific denominator of 239 at the fourth probe, prolongation plus restored reversal fails the useful-signal guard despite improved veto in 32 profiles. This is a reason to compare both singles at matched output before crediting a combination.

**Against general suppression.** Adding illustrative tonic conductances of 0.60 and 1.12 nS to the respective short and longer responses with additional load gives 20 fourth-probe gains against a common no-inhibition reference, compared with 40 when subtracting a different tonic baseline in each arm. These values are sensitivity settings. The literature holding currents do not identify native conductances. The absolute response retains priority. A stable firing reduction alone need not protect processing of useful input.

**What would move the decision.** Test the single kinetic comparator against vehicle at verified free exposure, pulse by pulse. A retained late gain alongside stable reversal and a preserved useful response weakens the need for a partner. A reduction in device-recorded firing with impaired useful transfer retires a selective recovery claim. A fading benefit that tracks a depolarizing reversal would justify comparing a transport probe, separately and against both singles. Neither the identities of the effective targets nor their joint exposure have been established in WOREE.

## Conclusion and next questions

The external drug data justify testing a longer phasic response separately from steady conductance. Simulated gain was much easier to obtain than recovery. With unchanged reversal in the 138 jointly eligible profiles, one of 84 first-probe deficits and 61 of 129 fourth-probe deficits met the recovery definition. Under the added-load assumption this fell to zero and one. A new review emphasized the single kinetic comparator and the independent assessment of a polarity change. The reviewer had prior context. Keep current compound scores and both combination orders. The numerical and alternative-fit checks underway at this checkpoint are reported together in [IR9](IR9.md).

1. How much additional chloride removes a useful kinetic gain at each position in the same profiles?
2. Do numerical resolution, the fitted voltage response or the gain criterion change this ordering?
3. How dependent is the load illustration on finite driving force, frequency and unmeasured pH?
4. Which independent observations and matched controls could justify switching the first comparison?
