# Is there a narrow temporal signal after local rate control?

**Reference.** [PMID 43149623 and Itatani–Zavaglia spike data](https://doi.org/10.5281/zenodo.22755004), same 43 non-WWOX preparations as [cycle 210](coordination210.md). Keep a channel if it contributes ≥60 spikes over the first 600 seconds. Count all cross-electrode event pairs. This differs from STTC, which uses the existence of a match for each event. For half-width w within bin width B let a = w/B. Under independent uniform timing preserving each electrode's count in every bin, the coincidence probability for events in the same bin is 2a − a² and in neighboring bins a²/2. All other bins contribute zero. See [PMID 22031767, §§2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3349623/). Direct simulation checks same, adjacent and mixed bins. Uniformity is an assumption, especially during rapid bursts.

**Central events.** One preparation supplies 1,752 of the 2,716 exact coincidences on the exported microsecond grid. Among 342,833 spikes, only 3.03% align within 0.016 samples of a common zero-origin 30 kHz grid. Acquisition rate alone cannot recover the effective exported timing grid. A hypothetical 30 kHz lattice yields an expectation of 512 exact pairs in 50 ms bins. The continuous model's zero for exact coincidence is unsuitable for a claim of excess. A shared event could be biological or recorded by several electrodes.

**Timing scale.** Exclude ±100 μs in both observations and expectations. For each pair divide excess event pairs by the geometric mean of the two spike counts, multiply by 1,000 and take the median within each preparation. For a fixed 10 ms half-width the result depends on how quickly the reference is allowed to track common rate changes.

| Bin width | Positive records | Positive source medians | Median excess | Offset by half a bin |
|---|---:|---:|---:|---:|
| 1 s | 42/43 | 16/16 | +6.414 | +7.269 |
| 200 ms | 39/43 | 16/16 | +2.838 | +2.506 |
| 50 ms | 30/43 | 13/16 | +0.837 | +0.494 |
| 20 ms | 20/43 | 8/16 | −0.109 | 0.000 |

**Concentration.** With 50 ms bins, the ±10 ms contrast excluding the center totals 309,332 event pairs against 302,580 expected. Remove the preparation richest in exact coincidences and the corresponding totals become 287,390 versus 284,974. The positive median count remains 29/42. At ±1 ms the number of positive medians falls from 34/43 to 23/43 with central exclusion. The hypothetical discrete reference gives 23/43 at ±1 ms and 29/43 at ±10 ms. Shared transients account for part of the apparent precision. Tight conditioning can also remove genuine coordination, so this is not evidence against coupling.

**Repeatability.** Using 24 records with common channels across six 300-second halves, 8/24 retain the sign of the activity-linked ±10 ms change in all three windows after central exclusion (5.625 expected under independent marginal signs). For ±1 ms it is 2/24 (5.917 expected). The 10 ms change has first-to-second and first-to-third rank correlations of −0.033 and +0.478. Choosing only the stronger interval obscures the inconsistency. This reuses the same recordings as [cycle 211](stability211.md).

**Cx36.** [PMID 26180200, Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC4502264/) finds no significant difference in spike synchrony between fast-spiking pairs in WT and Cx36 knockout mouse cortex (25 versus 16 pairs, p=0.48). A shared excitatory input remains possible. This is not equivalence or evidence for the molecular identity of the organoid events.

**Kv3 comparator.** [PMID 34539351, Fig. 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC8446535/) reports a fall of population frequency from 25.9 to 14.9 Hz with AUT1 and a rise of maximal synchrony index from 0.46 to 0.53. The analyses use different n and cannot be multiplied to recover a paired count. AUT1 and AUT00206 are different investigational compounds. Retain all three AUT00206 comparisons on hold. Require absolute timely inhibitory output per command, failures, recovery, off-time extra spikes and verified exposure. An index can rise as activity disappears.

[Plan](plan212.md), [pair calculation](tally212.py), [all pairs by record](allpairs212.tsv), [scale sensitivity](bins212.tsv), [six halves](repeat212.tsv), [signs](consistent212.tsv), [grid and simulation](grid212.py), [phase](grid212.tsv), [discrete comparison](discrete212.tsv) and [validation](check212.tsv). Targeted results only. Next test how selective event loss can raise an index, compare expected and observed absolute output, isolate the effect of denominator choice and return to WWOX evoked response evidence.
