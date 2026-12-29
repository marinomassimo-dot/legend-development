# Cycle 198 · Recovery order can reverse across models and endpoints

**Decision.** Add a direct question for Wwox models. Does the response start to return, reach a useful level and then hold it? Those are separate endpoints. A faster ATP sensor recovery can coexist with essentially unchanged time to half-baseline conduction. Keep the energy combinations conditional. An ATP lead does not establish a protective switch.

Public secondary analysis of two authors' supplements with targeted article checks. There are two optic nerve study families with overlapping investigators, no WWOX intervention and no patient data. Percentages describe relative signals.

## 1 · How wide is the separation under demand?

**Two readouts.** [PMID 28414271](https://pmc.ncbi.nlm.nih.gov/articles/PMC5415357/), [Fig 5 source data](https://doi.org/10.7554/eLife.24241.018), mouse optic nerve, 3.3 mM glucose plus AR-C155858 versus glucose alone, last 15 s. For each frequency compare the normalized ATP sensor and compound action potential area (CAP). These are different scales. A difference of their changes is a descriptive dissociation.

| Hz | ATP change in points | CAP change, all | CAP change, matched subset | ATP change minus CAP change across every possible subset |
|---:|---:|---:|---:|---:|
| 16 | −13.48 | −1.76 | −2.83 | −12.35 to −10.65 |
| 50 | −35.67 | −3.51 | −6.41 | −34.63 to −29.26 |
| 100 | −34.93 | −6.72 | −9.31 | −33.13 to −25.62 |

**Subset test.** [PMID 28414271](https://pmc.ncbi.nlm.nih.gov/articles/PMC5415357/) sheets 5C/D/F contain five controls, six blocked CAP values and five blocked ATP values per rate. Under published ATP/ratio row ordering, only CAP rows 2–6 of the blocked condition reconstruct the reported ratios within 0.000002 at all rates. At 50 Hz the gap stays negative after removing any one linked observation from each arm (−34.29 to −23.34 points). A second calculation allows every five-of-six CAP subset without matching. The small CAP decline does not establish equivalence. There are no independent replicates across the three frequencies or across the reused glucose controls in Figs 4 and 5. [Alignment](alignment198.tsv) · [Averages](averages198.tsv) · [Contrasts](delta198.tsv) · [All subsets](missing198.tsv).

**Perturbation matters.** [PMID 28414271](https://pmc.ncbi.nlm.nih.gov/articles/PMC5415357/), Figs 3F,H and 4–5. After glucose deprivation alone CAP recovery began at 3.13 min and ATP recovery at 12.62 (four nerves). Under combined blockade and glucose deprivation the corresponding onsets were 0.25 and 0.53 min (four nerves). The order and spacing depend on the preceding condition. Separately, substitution of 10 mM glucose with 10 mM lactate or pyruvate gave ATP changes of −9.48 or −25.39 points and CAP changes of +0.18 or −10.17 at 50 Hz. Three nerves per substitute versus five glucose controls. This comparison lacks concurrent glucose and cannot select a paired supplement. [Reperfusion](reperfusion198.tsv).

## 2 · What if normalized ATP recovers before conduction?

**Baseline and recruitment.** [PMID 33196637](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3000943) · [S1 Data](https://doi.org/10.1371/journal.pbio.3000943.s001) Figs 2–5. Plp-null optic nerves start with an altered ATP sensor ratio (control 2.421 versus null 2.060) and longer reporter lifetime (1.639 versus 1.812 ns), consistent with lower resting ATP. At 100 Hz, ATP sensor 63.0 versus 70.7% of each baseline (6 and 5 nerves) coexists with CAP 42.6 versus 14.7% (7 and 5). A smaller work burden or dispersal beyond a narrow CAP window could preserve ATP signal. The Methods use about 1.5 ms through the second CAP peak. No assignment to individual fibers. [Published summary cells rechecked](plp198.tsv).

**Crossing order.** [PMID 33196637](https://pmc.ncbi.nlm.nih.gov/articles/PMC7704050/), new calculation from Fig 4A,E, after 30 minutes of glucose deprivation. For each time series, take the first recorded point after restoration at which the group mean reaches 50% of its own pre-deprivation baseline and remains there for at least 60 seconds. In controls ATP reaches it at 12.04 min and CAP at 8.25 (+3.79 min). In Plp-null the order reverses, ATP at 5.96 min and CAP at 8.09 (−2.13 min). During minutes 5–15 mean relative ATP rises from 37.8 to 70.4% between groups, while CAP is 57.0 versus 55.6%. A similar CAP time can accompany very different ATP dynamics. [Times](threshold198.tsv) · [Window means](area198.tsv).

**Stress test.** [PMID 33196637](https://pmc.ncbi.nlm.nih.gov/articles/PMC7704050/), same traces. The sign of ATP minus CAP time persists at 20, 30, 40, 50 and 60% of baseline with every single omission per series. At 50%, controls +3.09 to +6.02 minutes across 30 omissions and mutants −3.50 to −1.61 across 20. These are perturbations of the same observations. Half of the rise from reperfusion to the late plateau gives +2.52 and −1.63 minutes. The direction also survives without a duration requirement and with two minutes. Interpolated times agree to within 0.2 min on the 50% baseline comparison. At 70 and 80% the control ATP mean does not meet the sustained criterion before observation ends. Preserve censoring. [Interpolation](cross198.tsv).

**What reverses.** [PMID 33196637](https://pmc.ncbi.nlm.nih.gov/articles/PMC7704050/), summaries 4C,G report onset. CAP begins to recover earlier in both groups, at 2.24 versus ATP 5.53 min for controls and 0.61 versus ATP 1.60 for mutants. The reversal concerns the later crossing. The source supplies five versus four timed ATP trajectories and six versus five CAP trajectories for control versus mutant. Summary counts differ by endpoint, including five versus five for final recovery. Timed means are reproducible from available columns. An untimed trailing ATP row and a missing final CAP value lie outside the 29.5-minute interpolated window. No inference of within-fiber precedence or of equal absolute ATP is justified. [Series audit](trace198.tsv).

## 3 · Does a faster burst consume more per successful event?

**Timing correction.** [PMID 40916622](https://pmc.ncbi.nlm.nih.gov/articles/PMC12415541/), Figs 3–4. In the 1,500-command comparison referenced in [197](assignment197.md), the median ATP fall differed descriptively (309 versus 176 µM), with reported p=.20. Only the cumulative synaptic response separated clearly (lower at 300 Hz, p=.003). Multiplying Fig 4 median rates by duration gives the following concentration equivalents in a different, smaller comparison.

| Input | Loss under blocked production | Estimated concurrent production | Net loss from measured slope |
|---|---:|---:|---:|
| 300 Hz for 5 s | 239 × 5 = 1,195 | 187 × 5 = 935 | 59 × 5 = 295 |
| 100 Hz for 15 s | 126 × 15 = 1,890 | 113 × 15 = 1,695 | 12 × 15 = 180 |

The longer train offers an estimated extra 760 µM of production and 695 µM of consumption. Medians do not add, group sizes are six and five, and the block can alter successful work. Higher consumption per command at the faster rate is unsupported. Hold duration, actual recruitment, cumulative output and basal cost in view.

## 4 · Which comparison survives?

**Remaining glucose.** [PMID 41048117](https://doi.org/10.1111/jnc.70251), Figs 2–4. In hippocampal cultures gamma oscillations were seen in 11/11 slices with 5 mM glucose, 1/7 at 1 mM and 7/13 with additional 8 mM lactate at low glucose. The benefit depended on monocarboxylate transport in that setting. Under better glucose supply the activity did not require the same transport. [PMID 4011131](https://pubmed.ncbi.nlm.nih.gov/4011131/) and [PMID 9778566](https://pubmed.ncbi.nlm.nih.gov/9778566/), abstracts, indicate competition for lactate entry differs between rat barrier and terminal preparations. They do not measure paired exposures in WOREE.

**Research choice.** Maintain glucose in the main comparison, distinguish conditional rescue under limited glucose and demand an increment over each single agent. For creatine plus pyruvate separate loading from absolute and fractional phosphocreatine refill. For lactate plus pyruvate and creatine plus lactate verify transport and preserve timing. Count early conduction, late inhibition, second response and unwanted activity at equivalent workload. Recovery of a normalized pool without output improvement fails the functional claim. There is no clinical timing recommendation.

## Public replay

Run [fetch198.py](fetch198.py) with a cache. Then [dissociate198.py](dissociate198.py), [plp198.py](plp198.py) and [timed198.py](timed198.py) with the cache and dossier directory. [Data reader](reader198.py), [eLife digests](198.sha256) and [PLOS digest](plp198.sha256). [Figure builder](chart198.py) takes an SVG filename. Label allocations are descriptive sensitivities under exchangeability. The single rounded supplementary ratio with nonunique matching was excluded from linked analyses. All endpoints are exploratory.

## Next questions

1. Could a faster return of normalized ATP arise from a lower starting pool or less successful transmission?
2. Can loss of synchronized conduction be separated from loss of recruited fibers in a public WWOX model?
3. Is the timing difference consistent with preserved substrate delivery through myelin or different glial support?
4. Which published combination comparator could protect late function without simply recruiting more fibers?
