# IR3 · What returns between bursts?

[Analysis plan](IR3-design.md) · [pulse amplitudes](absolute.tsv) · [gap contrasts](gap_contrast.tsv) · [estimator](gaps.py)

## 1. Stable somatic waveform

Start from [the same Allen mouse recordings as IR2](https://registry.opendata.aws/allen-synphys/). Retain complete 12-pulse sweeps with one presynaptic spike per pulse and usable fits. For the direct subset, require current clamp on both sides, a finite positive maximum slope and peak between −60 and +80 mV throughout. Stable additionally requires peak within 2 mV and slope within 5% on pulse 9 relative to pulse 1. This restricts the answer to successful somatic spikes. For each comparison require at least three eligible sweeps per gap on the same pair. Weight sweeps equally within pair and gap, pairs equally within specimen prefix, prefixes equally. Nominal 250 and 4,000 ms correspond to recorded 251–253 and 4,002–4,003 ms. The nominal conditions also differ in recording order and noise. Group estimates preserve signed inhibitory amplitudes in the expected direction, without excluding weak or reversed responses.

In the 22 shared prefixes, 41 pairs and 225 short-gap sweeps, the presynaptic somatic peak changes from +14.447 to +14.452 mV, maximum slope from 357.0 to 354.4 V/s. The fitted postsynaptic response magnitude drops from 0.478 to 0.291 mV on the first returning pulse. The primary fit is the reconvolved deconvolution fit. The ordinary fit gives 0.967 to 0.747 mV, a less pronounced drop. Matched baseline fits give 0.0216 to 0.0030 mV. Stable somatic firing is compatible with incomplete synaptic recovery in this preparation. It leaves local invasion, vesicle availability, target conductance and receptor efficacy unresolved. Stable selection retained all the short-gap direct sweeps in this paired sample, 200 of 203 at four seconds. The broader complete cohort gives 0.448 to 0.279 mV in 24 prefixes and 44 pairs at the short gap.

## 2. Denominator challenge

| Gap | First return / initial | Later return / original positions 2–4 | Later return / initial |
|---|---:|---:|---:|
| 250 ms | 0.291 / 0.478 = 61% | 0.226 / 0.257 = 88% | 47% |
| 4 s | 0.376 / 0.502 = 75% | 0.253 / 0.242 = 104% | 50% |

Each ratio divides group means in mV. The later three pulses are averaged. A strong return to their own reference can coexist with only half the starting response. From the shorter to the longer gap the deficit against matched positions improves by 0.0609 and 0.0420 mV for first and later pulses. Their difference of 0.0189 mV is positive in only 11/22 prefixes. Leave-one-prefix range −0.0024 to +0.0506 mV. The background analogue is +0.0104 mV. Even the alternative fit crosses zero under omission. These data do not establish preferentially faster recovery of the first pulse. Repetition and species transfer remain open, and these are different estimands from the released plasticity indices.

## 3. Excitability versus inhibition

In a [CA3 slice model, Fig. 3B–C](https://pmc.ncbi.nlm.nih.gov/articles/PMC4228130/), the shift of 28.8 ± 3.1 mV in eight recordings belongs to the putative afterdischarge phase. It cannot be imposed on a Wwox inter-burst interval. The [Bretón Wwox recordings](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/) use high internal chloride to measure spontaneous inhibition. Galeno independently highlighted this limitation. Add native reversal, receptor conductance, membrane conductance and spike veto against a defined challenge. [Optical GABA, Fig. 6b and Fig. 4 supplement 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12999171/) could contribute complementary evidence. Individual bouton detection can require averaging 5–10 trials. Residual pH dependence, uptake and spatial spread can obscure actual release failures. A fluorescent amplitude alone cannot identify quantal release. See [the prospective sensitivity plan](veto_design.md).

## 4. Glutamine or energy

[Ortinski et al., Figs. 3e and 5c](https://pmc.ncbi.nlm.nih.gov/articles/PMC3225960/) separate two time windows in mouse hippocampal reactive gliosis. After stimulation the evoked inhibitory current reached 57.5 ± 9.4% of baseline in the affected region versus 102 ± 8% in controls (10 cells per comparison group). With glutamine the post-train result was 88.6 ± 8.6% (5 cells, reported p=0.04 versus affected without glutamine). The deficit during stimulation persisted. These are reported group summaries with shared study provenance. They give a candidate timing discriminator and no estimate of interaction with creatine or effect in Wwox.

[Creatine transporter deficiency, Fig. 6b–c](https://pmc.ncbi.nlm.nih.gov/articles/PMC9990224/) shows impaired PV firing (33 control and 43 deficient cells in panel b). This loss experiment cannot establish the effect of added substrate in an uptake-intact model. The [creatine neurotransmission study, abstract](https://pubmed.ncbi.nlm.nih.gov/38126335/) reports inhibition of pyramidal cells. Improved apparent restraint might arise from altered target excitation. Keep a creatine comparison contingent on ATP or phosphocreatine refilling under equal initial work and usable input. Test glutamine separately for late recovery conditional on a transmitter deficit, with simultaneous accounting for excitatory output. A preserved ATP trace in an inactive cell or an increase of both excitatory and inhibitory responses leaves the intended benefit open.

## The model challenge

[All paired scenarios](veto_grid.tsv) · [reversal and timing](veto_polarity.tsv) · [sensitivity to thresholds](veto_sensitivity.tsv) · [code](veto.cpp) · [summary](veto_summary.py)

The model takes resting voltage, threshold, resistance and time constant from three group summaries in Bretón Table 1, adding a ±3 mV threshold perturbation. Only the group anchors are empirical. A passive single compartment evolves under time-dependent conductance, correlated current noise and an injected excitatory waveform. Before first threshold crossing, voltage is affine in excitation amplitude. We solve for the smallest amplitude giving a crossing at any sampled instant. Define veto as the probability of a crossing without GABA minus that with GABA. Negative values represent facilitation. A crossing before the cue is an error. Calibrate no-GABA response near 50% and 95% using separate trials. The 95% input is stronger but still relatively close to threshold. A weak cue can itself carry useful information. Both definitions are stress tests.

**A voltage drop can mislead in either direction.** In the 1,152 profiles with a pure shunt at resting reversal, multiplying background conductance by 2.2 reduces the isolated voltage deflection in every profile at a fixed mixed GABA reversal of −68 mV. With the original weak input, the median probability of response drops by almost 50 percentage points even without GABA. Restoring the no-GABA response takes a median 1.316 times the injected current. Of 1,021 initially useful profiles (veto ≥10 points), 760 retain veto within five points or improve, 29 strengthen by ≥5 points. Only 52 pass both the retention criterion and the strong-cue guard (at least 80% response and no more than five points lost), and only four show a guarded gain. The 52 becomes 86 or three at 70% or 90% response floors. These are counts from an artificial grid with one draw per parameter set. They do not measure predicted prevalence.

**A potassium-like background is distinct.** With added conductance reversing at −95 mV at the same multiplier, median calibrated input ratio is 1.708. At −68 mV none of 1,152 profiles has a smaller isolated GABA deflection, despite the larger leak. Background hyperpolarization increases the driving force. The median change in veto is −0.0092. A ratio with an empty denominator is undefined.

**Timing matters even below threshold.** With no added leak and reversal −53 mV in the first half of the grid, veto exceeds or equals ten points in 641/1,152 profiles and facilitation reaches five points in 262. The latter split 251/361 when GABA starts before the drive, 11/345 between zero and four ms, and 0/446 later. These strata have different draws. They motivate changing only timing within each draw. At −85 mV the same screening condition yields no such facilitation. Setting −40 mV is an intentionally extreme sensitivity test.

[Somatic timing in mature rat cortical cells, abstract](https://pubmed.ncbi.nlm.nih.gov/12546824/) supplies a biological precedent for a change in sign with timing below spike threshold. A different compartment provides a counterexample. In [mouse prefrontal pyramidal cells P24–50, Figs. 1E–F and 2A,D](https://pmc.ncbi.nlm.nih.gov/articles/PMC10500977/), initial-segment GABA still suppresses firing at imposed reversal −50 mV with the GABA response timed to peak around the spike. Median within-sweep delay was 0.26 ms in 23 cells in the latency analysis. Ion channel availability, dendrites, axonal geometry and activity-dependent changes of reversal are absent from our passive model. Timing, location and excitation must be carried together in the next comparison.

[Step and seed check](veto_validation.tsv). For the first 384 profiles (64 per cell-anchor and background stratum), halving the time step and refreshing both noise banks changed veto by at most 2.28 percentage points across leak and reversal settings. At −53 mV four of 1,152 paired gain contrasts changed side around the five-point threshold, counting zero-change reference rows in this denominator. This checks numerical stability only. The unknown physiological input range dominates any inference.

## Conclusion and next questions

Favor temporal localization before any metabolic or GABAergic escalation. Keep both comparison orders, including the holds for OV350 with creatine and ganaxolone with tiagabine. One objection changes the next comparison. A second window may look recovered simply because its denominator was weak. Read absolute first and later outputs alongside successful spike prevention and preservation of useful responses. A second reader supported the native-reversal gate. The fresh perspective also recognized the prior context. Neither counts as independent biological replication.

1. Does a separate patch-seq sample reproduce the first vs later deficits?
2. Do higher rates exacerbate them at matched pulse count?
3. Does recovery differ across targets of the same somatic spike?
4. When timing varies within the same artificial cell, can identical average input permit both failure and useful control?

The [locked extension](transfer_design.md) distinguishes a biological transfer test from a model of timing and failure dependence.
