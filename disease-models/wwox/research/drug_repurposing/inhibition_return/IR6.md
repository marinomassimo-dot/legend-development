# IR6 · When identical voltage losses call for different tests

**Decision.** First establish the local reversal and the synaptic conductance at the actual response scale. Add the absolute transfer of a useful signal at fixed input before interpreting any apparent correction obtained by matching excitability.

[Design](inverse_design.md) · [simulation](inverse.cpp) · [summaries](inverse_summary.py) · [settings](inverse_sensitivity.tsv) · [response and latency](inverse_outputs.tsv) · [empirical scale](small_signal.py)

## 1. Three ways to fit 61%

A passive membrane gives an isolated peak voltage change equal to a positive dimensionless gain times the difference between reversal and initial voltage. Fix the response at −53.2 mV to 61% of its starting size, a rounded constraint from [IR3](IR3.md). Use [IR5](IR5.md) for two illustrative mixed-anion reversals. In all 576 parameter draws, the same observation to within 0.000002 mV admits these alternatives.

| Mechanism | Reversal (mV) | Median conductance as fraction of baseline |
|---|---:|---:|
| A · smaller conductance | −67.014 | 0.528 |
| B · changed driving force | −61.626 | 1 |
| C · both | −62.375 | 0.888 |

The conductance fractions are solutions for these waveforms. The observed percentage alone cannot estimate them. At small signals the isolated gain is closer to proportional to conductance. These alternatives deliberately exclude altered waveform kinetics.

## 2. A useful response as a guard

Use 576 balanced draws from IR3, with separate excitatory conductance and an imposed resting point. For each draw calibrate a weak input at 50% firing probability in the absence of inhibition. Define a useful input at the 95% point or 1.2 times that conductance. Measure veto as the reduction in weak-input firing probability with inhibition. Require a pre-event veto of at least ten percentage points and at least 80% firing by 15 ms on useful input. A loss is at least ten points of lost veto. A recovery regains at least five points and returns within five below the starting veto while keeping the useful response at least 80% and within five points below its starting value. These are imposed tolerances for a thought experiment.

With inhibition starting 3 ms before excitation and the larger useful input, 412/576 profiles qualify before the perturbation. Of those, 188 lose veto under A, 159 under B and 172 under C. Restoring conductance alone works under A. Restoring reversal alone works under B and all 172 impaired C examples. The last result follows partly from assigning most of C to the reversal shift. The pure corrections simply restore their baseline parameters. This is a demonstration of non-identifiability, with no evidence about the relative prevalence of A, B and C in WWOX loss.

## 3. Dependence on timing and workload

For C, moving inhibition to simultaneous or 3 ms later leaves only 16/309 and 0/329 impaired. Already weak inhibition can have little room to deteriorate. At the lower useful input just 60/576 profiles meet the original guard at −3 ms. Under the higher input and a 5 ms deadline 255 pass at baseline and 122 lose veto. A shorter deadline changes the population being evaluated.

With a residual 5 mV depolarization, fixed input and the original 15 ms guard, 269/412 lose veto under C. Of these, 90 recover only with reversal correction, 11 with either correction alone, 27 require both and 141 fail even with both. Matching initial excitability anew leaves only 60/412 with loss and reversal correction clears the guard in all 60. Median weak-input firing without inhibition shifts from 0.500 to 0.983 under fixed drive and to 0.500 under recalibration. A matched comparison can obscure the effect of the background state. Retain both comparisons with the same denominator. No compound is modeled and no seizure endpoint is inferred.

## 4. A second voltage can still fail

At two starting voltages with the same gain, signed responses give slope and intercept. The isolated response at −76 mV is the return magnitude at −53.2 times (E + 76)/(−53.2 − E). With a typical simulated starting response of 5.33 mV and ±0.25 mV error at the second point only, [574/576 profiles](inverse_resolution.tsv) separate A and B, and 407/576 separate B and C. That simulated scale is more than ten times the mean IR3 first response.

At the [observed return scale](small_signal.tsv) of 0.291 mV these predictions are +0.189, +0.497 and +0.432 mV. With an illustrative ±0.05 mV bound at both points, only 14/22 specimen prefixes separate A from B and 0/22 separate B from C. The ordinary voltage fit instead of the reconvolved fit gives 21/22 and 3/22. One nonpositive reconvolved group response stays in the denominator as unclassifiable. For two positive multipliers b and c the worst-case separation criterion is magnitude × |b − c| > error × (2 + b + c). At the mean scale the B versus C comparison requires errors below about 0.0125 mV. This is a sensitivity bound. Baseline fitted responses are imperfect noise controls, and their median absolute prefix mean of 0.035 mV is not a measured error bar.

The second voltage and all reversals are synthetic. The [Allen recordings](https://registry.opendata.aws/allen-synphys/) supply amplitudes only. A shared leak change tested at 0.5 and 1.5 times baseline can change separation. Voltage-dependent conductances or changes in gain between measurements can invalidate the inversion altogether. Require an independent estimate of input resistance, native ion conditions, response timing and a measure of local synaptic transfer. Combining cells cannot establish simultaneous states in the same neuron.

## Conclusion and next questions

Retain condition-specific comparators and both orders. The one-voltage result underdetermines the remedy even within a passive model. The two-voltage result can still leave mixed mechanisms unresolved. Keep conclusions about the 576 particular computations separate from the [independent numerical check](inverse_validation.tsv) of the first 96 with a new seed and half step. That check measures sensitivity of classification to both changes at once.

1. Can the fast postsynaptic apparatus change independently of bulk agonist response?
2. Do two Wwox mouse datasets support a selective loss at the RNA level?
3. Can loss of small events explain an apparent fall in event frequency?
4. Which functional comparison would distinguish targeting from release and affect a compound decision?
