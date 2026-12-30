# Cycle 296 · Does an inhibitory connection recover beyond its first returning spike?

**Starting point.** [The pre-analysis note](spec296.md) extends [281](later281.md) after the position-nine contrast was known. The unprimed independent perspective in 295 suggested varying the interval before crediting a drug or a fuel. This tests that idea in the Allen Institute for Brain Science [Synaptic Physiology Public Data Set](https://registry.opendata.aws/allen-synphys/), r2.1, mouse connections only. These control measurements test the interpretation of a readout. They do not measure WWOX deficiency.

## Biological checks

**Use matters.** In [PMID 32163896](https://pmc.ncbi.nlm.nih.gov/articles/PMC7066227/), Results and Fig. 2A–C caption, a single test response in mouse visual cortex recovered faster after 50 conditioning pulses at 50 Hz than after 50 pulses at 20 Hz. The comparison was unpaired, 11 versus 13 cells, with 10–20 repeats per cell. The direct rate estimates were smaller than the model estimates. A higher prior demand can speed one readout. This helps motivate matching earlier history. Here the conditioning count is eight, and repetitive output is a separate question.

**A misleading ratio.** In [PMID 22484482](https://pmc.ncbi.nlm.nih.gov/articles/PMC3416869/), Results around Fig. 4B–E and 5A, chronically injured rat cortex has a higher fast-spiking to regular-spiking ratio of second to first response at 50 ms (0.84 to 0.92). Mean inhibitory strength including failures falls from 245.6 to 35.4 pA (21 vs 26 pairs). Excluding failures, it falls from 246.9 to 45.1 pA. The control sample size for the ratio in the text has a malformed decimal and is left unresolved. This preparation is distinct from genetic epilepsy. A more favorable ratio could accompany much less inhibition per input even after excluding failures.

**Disease boundary.** The [Baylor AES 2026 abstract 1.019](https://aesnet.org/abstractslisting/cellular-and-circuit-dysfunction-driving-targeted-therapy-in-wwox-epilepsy) describes impaired recruitment and firing with improvement under an intervention. No ordered connection-level two-train response was identified there. [PMID 34634460, Fig. 4 and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/) and [our prior comparison](charge272.md) separate spontaneous currents and mixed interneuron current steps. They lack the matched inputs, axonal arrival, native receiver effect and full presynaptic history needed here. A [DANDI metadata search](https://api.dandiarchive.org/api/dandisets/?search=wwox&page_size=5) for WWOX returned zero on 2026-12-30. Search sensitivity and data access are limited. This is an open disease-specific question.

## Measurement and the risk of a false recovery

**Measured support.** In mouse visual cortex at 32 degrees C and nominal 1.3 mM extracellular calcium, Pvalb outputs have 618 vs 533 candidate sweeps at 250 ms vs four seconds. All have the intended gap in the command. Recorded timed single presynaptic spikes at every position leave 479 vs 425. Requiring all fits and observed timing leaves 388 vs 347. These are counts of recorded pair-sweeps. One driver may contribute to several pairs. Missing values are unresolved observations, not inhibitory failures.

**Which phase.** With at least three eligible sweeps per gap, take the mean within connection and gap, then the median long-minus-short change over connections. First and late precede the pause. The ninth is the first return. The following column averages pulses 10–12. Values in mV have the sign oriented to the expected polarity. The sum of fits across four positions is a descriptive output proxy, not charge. Different columns have separate medians.

| Direction | Connections | First | Late 6–8 | Ninth | Following | Sum 9–12 |
|---|---:|---:|---:|---:|---:|---:|
| Pvalb to excitatory | 58 | +0.0330 | −0.0062 | +0.0679 | +0.0291 | +0.1288 |
| Excitatory to Pvalb | 52 | −0.00004 | −0.0274 | +0.0211 | +0.0523 | +0.1955 |
| Sst to excitatory | 36 | −0.0112 | +0.0197 | −0.0058 | −0.0061 | −0.0579 |
| Excitatory to Sst | 30 | +0.0114 | −0.0531 | +0.0009 | −0.0993 | −0.3977 |

**Pre-gap control.** The Pvalb output change is positive in 41/58 connections at pulse nine and 40/58 over the following average. The within-connection difference of those changes is +0.0289 mV, with the opposite descriptive sign for the reverse projection (−0.0257). After viewing those contrasts, compare the analogous first-minus-late difference in the conditioning phase, before a causal effect of the future gap is possible. Its change is +0.0327 in Pvalb outputs. The median of the individual differences of differences is +0.0199 (30/58 positive). Omission of one slice at a time gives −0.0053 to +0.0363. This undermines a claim specific to the first returning event. The early and return windows have different lengths and are not exchangeable.

**Clock definitions.** In the [public schema](https://github.com/AllenInstitute/aisynphys/blob/current-release/aisynphys/database/schema/dataset.py) and [acquisition pipeline](https://github.com/AllenInstitute/aisynphys/blob/current-release/aisynphys/pipeline/multipatch/dataset.py), previous pulse time is calculated on the same device from stimulus onset and recording start. This is a relative history proxy. It can include stimuli absent from the fitted connection series. Matching this field separately from calendar time is intended to address a different bias.

**Order check.** Source start times are finite for all 13,893 selected driver recordings, including other protocol lengths. Among 13,796 distinct 12-command recordings with 365 drivers, the 13,431 adjacent comparisons have no timestamp ties. Recomputing elapsed time between the prior last and next first onset agrees with the previous-stimulus field within 2 ms in 13,410. In 21, the field places a stimulus closer than our preceding observed sweep. We cannot exclude intervening stimuli. No numeric ID inversions were detected within driver in this sample.

**Paired history.** Match within each connection. Use a two-minute maximum separation of recording starts, no more than a factor of two for previous stimulus interval and 3 mV in baseline, with the [predefined caliper](spec296.md) for early amplitudes. Take at least two nonreused matches, then examine those with both long-after-short and short-after-long matches, weighting the two orders equally within each connection. This balances order counts. Gaps and drift are still observational. Selecting both orders and matching preceding output can change the subset substantially.

| Pvalb outputs | Connections | Slices | Pulse 9 | Mean 10–12 | Sum 9–12 | Early excess after pre-gap control |
|---|---:|---:|---:|---:|---:|---:|
| Matched, either order | 43 | 32 | +0.0615 | +0.0243 | +0.1208 | +0.0126 |
| Matched, both orders | 25 | 22 | +0.1194 | +0.0261 | +0.2284 | +0.0560 |
| Double calipers, both | 39 | 32 | +0.0767 | +0.0173 | +0.1694 | +0.0429 |
| Time proximity alone, both | 22 | 19 | +0.0596 | +0.0178 | +0.1018 | +0.0191 |

**Beyond pulse nine.** Among the 25 connections supported in both orders under strict matching, 21 have a positive pulse-nine difference and 19 a positive mean difference at 10–12. Subtraction of the position-matched baseline fit yields median changes of +0.1138 and +0.0531 mV. With only a time caliper these shrink to +0.0177 and +0.0035. Within-connection early excess after the pre-gap control is positive in 15/25. Its slice-omission range is +0.0455 to +0.0576 for strict matching and −0.0202 to +0.0294 with the time caliper alone. A pause can matter across the returning train. Its special effect on the first returning spike is sensitive to the comparison. Neither duration nor replenishment kinetics can be estimated from these two points.

**Reverse direction.** Excitatory inputs to Pvalb show median +0.0576 mV on positions 10–12 in 36 matched connections pooled across order. Requiring both orders changes this to −0.0368 in 16, widening calipers gives +0.0192 in 42. Requiring both orders leaves only eight Sst outputs and five inputs under strict matching. The excitatory direction is unresolved. The experiment is not a continuous three-cell chain. Same-cell and same-slice overlap need direct verification.

**Decision.** A longer pause could replenish release capacity, allow axonal channels to recover or change postsynaptic driving force. In the proposed Wwox comparison, distinguish commands that fail to produce an incoming terminal action potential from cases where the spike arrives but late inhibition is weak. Only the former puts an excitability probe first. In the latter, compare terminal ATP recovery and GABA supply separately under equivalent demand, and confirm inhibition in the receiving cell with physiological chloride. Preserve creatine with pyruvate as a conditional energy comparison, and glutamine with pyruvate for residual transmitter limitation. No new joint exposure, dose, therapeutic or ranking inference.

## Reproduction

Use the public cache generated as in [280](pulse280.md), including the matching r2.1 medium release to extract the start clock. Run [clock296.py](clock296.py) with the cache path, then [interval296.py](interval296.py), [history296.py](history296.py) and [fade296.py](fade296.py) with the cache and this output directory, NumPy and SciPy. [History check](history296.tsv), [attrition](coverage296.tsv), [conditional changes](interval296.tsv) and [secondary shape comparison](fade296.tsv). In nonmatched rows the number of long-later matches is zero by convention because no order comparison is made. For matched rows minimum train count reports the total number of selected matches. No individual records are redistributed.

## Next four

1. How many of the same Pvalb output connections improve on the ninth and later impulses? Does this survive subtraction of the corresponding baseline fit?
2. Can we pair incoming and outgoing measurements at the same interneuron, in the same slice and even across the same two cells?
3. Which part of the interval dependence is visible at intermediate gaps and does that establish persistent output in the same connection?
4. Which functional rescue could make excitability support worth testing before transmitter or energy support, with ordinary synaptic depression as an alternative?
