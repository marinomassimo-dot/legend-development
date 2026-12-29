# Does the apparent late advantage survive a one-spike error?

Cycle 190 · Targeted public data and result checks. Keplero independently read the feature extraction code, SCI_CODEX checked the onset versus persistence alternative and Galeno assessed the pharmacological comparison. Explore First tested whether an earlier start could hide a later problem. Atlas par-au189 unresolved at 2cd4d2b26b09cb9f088e54b18d0bb6d360a273fe. Direct fallback [cycle 189](motor189.md), c4d843e4c.

**Decision.** The PV versus SST separation survives a conservative one-spike bound. Its magnitude depends on input scale. Change the comparison to show failures across the entire input range. Do not select a channel and substrate pair on the basis of initial latency or retained frequency alone.

## 1 · What is removed from the count?

**Source.** [Scala et al., PMID 33184512](https://pmc.ncbi.nlm.nih.gov/articles/PMC8113357/), [DANDI 000008 v0.211014.0809](https://doi.org/10.48324/dandi.000008/0.211014.0809), CC BY 4.0. The [pre-analysis note](plan190.md) identifies 20 PV and 20 SST cells ordered by a hash of cell ID within class. These 40 cells from 36 mice contribute 3,160 nonzero-current sweeps. The resource review stopped expansion beyond this subset. No population waveform estimate or temperature replication. No human or WWOX recordings.

**Boundary mechanism.** The [first threshold search, lines 294–308](https://github.com/berenslab/mini-atlas/blob/3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9/code/ephys_features.py#L294-L308) can backtrack before the current starts. The [notebook, lines 277–311](https://github.com/berenslab/mini-atlas/blob/3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9/code/preprocess-ephys-files.ipynb#L277-L311) assigns zero current there. The tally includes all detected events, but the ratio requires an exact current match. A threshold exactly at the midpoint can also drop out. This predicts a bias toward apparently better persistence in cells activated promptly.

**Timing.** Of 20 cells compatible only with N−1, 16 crossed the independent voltage criterion within 3 ms, compared with one of 20 compatible with N. Median latencies 2.40 vs 7.56 ms. The groups also differ in composition (17 vs 3 PV cells) and median selected current (540 vs 260 pA). The 3 ms descriptive cut was chosen after inspection. [Onset table](early190.tsv).

**Event attribution.** For the 20 N−1 cases, ten independent counts matched the selected total N. For nine of those, removing one early spike produced the reported ratio. One required removing a late spike. Using zero crossings, 14 counts matched, 11 favored early omission and three late omission. The independent 15 mV/ms threshold surrogate placed only two of 20 first thresholds before onset and one event at midpoint. Thus the evidence favors an early discrepancy where counts agree but does not identify a particular missing event. No claim of an error in the original article. [Detection and sweep sensitivity](crossings190.tsv).

## 2 · Could that explain the entire class difference?

**Allocation bound.** For all 559 released SFA values assign any one unmatched event to either half. Allow both totals where possible. PV median late/early is bounded by 0.8644–0.9063 and SST by 0.7029–0.7183. The smallest possible gap is 0.1461. This bound is conditional on the published selected counts. It cannot cover alternative detectors, sample selection or protocol changes.

**Expression limit.** Holding the additive design from cycle 189 fixed, independently choose each allowable allocation according to the sign of its residualized predictor. This bounds the ordinary least squares slope exactly under the one-event model. Cacna1g in SST spans −0.00255 to +0.00429 per log2(1+CPM). Kcnc2 in PV spans −0.00939 to +0.01014. Both kinase ratios include zero. These are identification ranges, not confidence intervals. [Bounds](bounds190.tsv).

## 3 · Does the input change the phenotype?

**Input scale.** With fixed 400 pA, 17/20 SST and 3/20 PV cells lack a qualifying spike in the last 100 ms. At twice the first positive current producing a detected spike, this becomes 3/20 and 0/20. At each cell's selected maximum, 1/20 and 0/20. A fixed current can compare cells in very different parts of their input ranges. A missing crossing alone cannot diagnose depolarization block, metabolic exhaustion or a protective switch.

**Waveform.** At the selected maximum in PV, all 18 cells with measurable paired widths broadened. Their median within-cell change from first to last 100 ms was +0.057 ms and median peak change −6.79 mV. At twice threshold in 20 PV cells median changes were +0.006 ms and −0.45 mV. The latter width difference is smaller than the 0.04 ms sampling interval. At the maximum in SST, 15/18 broadened. These are paired survivors within each condition. [Window table](wave190.tsv).

## 4 · Which comparison would reveal harmful early recruitment?

**Scaffold rival.** [PMID 34180393, Fig. 5](https://elifesciences.org/articles/66491) reports shorter latency with loss of interneuron ankyrin-R. At twice threshold frequency adaptation was similar and amplitude declined more. Before 1,450 pA, block affected 13/15 altered vs 3/19 control cells. This establishes that earlier activation and failed endurance can coexist. It involves altered perineuronal nets and Kv3 organization in another model. The link to WWOX is a research question.

**Probe limit.** [PMID 18466749, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2730466/) shows that Kv1 blockade can remove delayed firing while preserving rapid firing at higher current. ISI1/ISI10 changed from 1.14 to 0.98 (six cells). This ex vivo probe distinguishes latency and acceleration. No evidence of relevant systemic peptide delivery. Hold the AUT00206 pairs. A fuel contribution would require failure remaining after recruitment has been accounted for, an energetic deficit at matched output and benefit above each component.

### Replay and limits

Use Python with requests, h5py, NumPy, [the previous inputs](motor189.sha256) and [the pinned secondary metadata set](phys190.sha256) for follow-up only. The latter is not needed to replay the 40 recordings. Run in this directory.

```sh
python3 trace190.py "$M1" "$CACHE" pilot
python3 window190.py "$M1" "$CACHE" "$OUT"
python3 bounds190.py "$M1" "$OUT"
```

[Extraction](trace190.py) uses one NWB at a time in memory and caches derived features. [File digests](raw190.sha256) refer to DANDI asset IDs. [Analysis](window190.py) rechecks their mapping. Sweep numbers join current and voltage with no zero-current command needed. The stored magnitudes multiplied by conversion factors are interpreted on the scale of mV and pA as in the authors' [reader](https://github.com/berenslab/mini-atlas/blob/3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9/code/preprocess-ephys-files.ipynb#L58-L74), despite nominal SI unit labels. For each crossing at −20 mV require a peak of at least −5 mV within 1.5 ms and separation ≥0.9 ms. Use independent zero crossings and alternate slope times for sensitivity. Choose the first maximum and step back when spikes fall outside the command. Half-height widths use interpolation. A pair requires at least two measurable widths per 100 ms window. [Bound calculation](bounds190.py) uses every released SFA independent of trace availability. This is a new detector, with no attempt to reproduce the original filtering exactly. Differences in maximum counts remain material.

## Next questions

1. Can the loss of late spikes be distinguished from attenuation below the voltage threshold?
2. Which input scale best separates earlier recruitment from loss of output with amplitude decline?
3. Is the ankyrin-R and Kv3 organization signal present in Wwox, independently of cell abundance?
4. Which existing pairs would have to be reassessed if earlier activation carries a cost at high drive?
