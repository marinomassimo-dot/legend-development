# IR4 · What travels to a different sample?

[Prospective checks](transfer_design.md) · [primary release](https://registry.opendata.aws/allen-synphys/) · [cohort](transfer_sample.tsv) · [coverage](transfer_coverage.tsv) · [contrasts](transfer_contrasts.tsv)

## 1. Distinct mouse prefixes in the same programme

The patch-seq sample from the same Allen release shares no identified specimen prefix with the original eligible PV-to-excitatory search. This remains a within-programme transfer. Mouse visual cortex, 1.3 mM extracellular calcium and 1 mM magnesium, different internal solution class. Of 59 paired connections meeting cell-type criteria, 42 passed the dynamics filter. Nine connections from eight prefixes contributed 59 stable 50 Hz sweeps at a nominal 250 ms gap with at least three eligible sweeps per pair. Current-clamp selection strongly restricts the answer.

Mean return minus start is −0.0972 mV for position one, −0.0443 mV for subsequent positions and −0.0529 mV for their difference. The last difference stays negative after single-prefix omissions (−0.0743 to −0.0117 mV), with the ordinary fit (−0.0538 mV) and after subtracting baseline fits (−0.0636 mV). This passes the predeclared descriptive mean check at exactly its minimum support. Only four of eight prefixes have a negative interaction using the primary fit. The wider complete set gives −0.0335 mV in 13 prefixes and 14 pairs. Direction of a group mean is more defensible than a universal recovery sequence.

## 2. Faster stimulation and the reference pulse

In coarse-matrix connections selected within rate pairs the first deficit changes by −0.0391 mV from 20 to 50 Hz (20 prefixes, omission crosses zero). From 50 to 100 Hz it changes by +0.1091 mV (12 prefixes, 18 pairs, 112 and 104 stable sweeps). Initial and return trains both change rate. Pulse count is fixed and duration changes. Only 120 of 249 partially observed 100 Hz sweeps were complete before stable filtering, versus 267 of 321 at 50 Hz. The later-position rate contrast reverses sign between primary and alternative fits.

[Post hoc decomposition](rate_control.tsv) · [code](rate_control.py). Initial response 0.4069 to 0.3242 mV, first return 0.2261 to 0.2525. A 0.0827 mV smaller starting response accounts arithmetically for 76% of the apparent +0.1091 mV improvement. This difference predates the following train. In the same 18 pairs, broadening to all available single-spike return observations gives +0.0128 mV with omission range −0.0081 to +0.0242. The smaller starting amplitude persists (−0.0747 mV with all eligible initial pulses). A preceding interval of at least ten seconds does not remove the apparent rate advantage on the difference scale. No nearest-time subset met three paired sweeps per connection within 90 seconds for 50 vs 100 Hz. Sweep history, fitting at short intervals and observation selection remain confounders. A simple monotonic energetic interpretation is unsupported. Absence of terminal energy limitation does not follow.

**Timing integrity.** In all 2,234 complete PV-to-excitatory rate-extension records, directly reconstructed presynaptic pulse onset intervals agree with nominal gaps within five ms and the first interstimulus interval agrees with nominal frequency within 1 Hz. In the original 7,902 complete records across circuits two excitatory-to-PV records were misaligned (recorded nominal 500 and 1,000 ms, actual about 252 ms). The [onset audit](onset_audit.tsv) also finds 20 Hz instead of 50 Hz in those two records and one further 250 ms record. All three are outside the stable set. The released indices use original database fields for reproducibility. Exclude these three from biological inference at a nominal 50 Hz in that circuit. None involves a PV-to-excitatory pair.

## 3. Divergent targets of one presynaptic train

[Common-spike analysis](divergence.tsv) · [coverage](divergence_coverage.tsv) · [challenge specified after seeing the first result](same_spike_design.md) · [balanced splits](same_spike.tsv)

Pair two excitatory targets of the same PV neuron by all 12 identical presynaptic pulse IDs and identical onset times. At a nominal 250 ms, six target pairs in six prefixes have at least four stable trials each (33 shared sweeps). The difference between targets in first-return deficit repeats in direction in 6/6 odd vs even splits by pulse ID. Initial amplitude ordering repeats in 5/6. A common fractional reduction could explain both.

Enumerating 491 balanced partitions across these six pairs, giving equal weight to each specimen prefix, the median agreement is 78.3% on absolute deficits and 100% on starting amplitudes. For the cross-product testing different fractional returns, agreement falls to 50% and to 45% when estimating the two factors on distinct sweeps. The cross-validated signed mean in the latter contrast is −0.0454 mV². The alternative fit and baseline subtraction also miss the robustness criterion. No other tested gap passes it for the primary fit. Reused splits add no biological units. A noisy product can hide real differences. The initial result therefore cannot localize a defect to particular boutons or targets. One could still measure paired targets to distinguish common failure from branch-specific output if initial strength and precision are independently constrained.

## 4. Same artificial profile, different timing

[Within-profile estimates](timing_shift.tsv) · [matched-mean controls](timing_mixture.tsv) · [design](transfer_design.md). Run 32,768 fresh noise trajectories per profile with the original no-GABA calibration and no extra background current. The same 1,152 profiles are compared at −3, 0 and +3 ms relative to onset of excitation. Count any crossing through the observation window. Veto is positive when the challenge evokes fewer spikes with the GABA conductance. Relative timing is imposed. No claim concerns the direction of native GABA signalling in an individual cell.

At an imposed reversal of −53 mV with full model conductance, 528 profiles switch from facilitation of at least five percentage points at −3 ms to veto of at least ten points at 0 ms. That count is 992 at +3 ms. But only 301 and 255 retain at least 80% response probability to the stronger drive in the second condition. Requiring at most five points lost relative to the response to the stronger drive without GABA leaves 122 and 50. At −68 or −85 mV the early facilitation gate is never met. The apparent optimum changes with the requirement to preserve the second signal.

**A recovered mean need not recover the response distribution.** Impose a mean conductance equal to 61% of the starting waveform. Contrast graded reduction on every trial with common failure on 39% and a four-contact independent model. The fractions come from a sensitivity plan. Voltage ratios do not estimate either release probability or conductance. At −68 mV and coincident onset, graded reduction gives at least ten points more veto than common failures in 851 of 1,152 profiles. No such gain retains both the 80% stronger response and a loss of at most five points relative to the competing model. At −53 mV and early onset the direction can change. Common failure has at least ten points more veto in 444 profiles, which can reflect less facilitation. It gives no guarded benefit. Common failures could reflect either correlated vesicle release or branch invasion. Mean postsynaptic voltage and somatic stimulation alone identify neither.

[Independent seed check](timing_validation.tsv). Doubling evaluation trials on the first 192 sampled profiles gave two switch disagreements among 768 profile–reversal combinations for each of the full-strength comparisons. This validates reproducibility conditional on the synthetic waveform, with shared original calibration. The biological question remains open.

## Conclusion and next questions

The earlier control survives the second sample on the mean. Retire the inference that all targets differ in recovery given the same somatic spike. A new task for the target branch is to distinguish timing-dependent polarity from global suppression while preserving informative signals. Keep both orders. There is no direct WWOX intervention in these contrasts.

1. Can measured short-event chloride and pH shifts plausibly bridge the reversal range where timing changed the decision?
2. Can bicarbonate make apparent recovery precede chloride recovery?
3. Does the direction of potassium–chloride cotransport remain predictable when extracellular potassium changes?
4. Which modulator has a discriminating measurement under load, and what would distinguish it from suppression?

The [ion design](ions_design.md) separates empirical comparisons from illustrative thermodynamics.
