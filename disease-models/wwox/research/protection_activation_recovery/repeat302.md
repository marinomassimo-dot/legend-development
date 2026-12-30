# Cycle 302 · Technical return, anatomical transfer and a receptor control

[301](refine301.md) identified a reference-dependent class contrast. The first question is how much tissue signal survives remeasurement. The second is whether a small relative cell shift would support reversing the drug comparison. No clinical outcome is inferred.

## Complete public P47T comparison

**Completion.** [Mouse GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), [ENA PRJNA890254](https://www.ebi.ac.uk/ena/browser/view/PRJNA890254), using the [292 assay](spec292.md) and [294 comparison plan](spec294.md). Both sets of six million read-one sequences per experiment are complete for ten cortical and seven cerebellar experiments. In total 34 prefixes or 204 million sequences, 17 tissue experiments and ten distinct animal-like labels, not 34 independent animals. All 20 cortical prefix hashes and the six previously measured Nptn and Gabrg2 counts per run agree with the historical [97 series](ig1.md). This is a technical replay. Technical counts are summed within an experiment before division. Contrasts below weight the two sexes equally within genotype unless specified.

**Fgf14 starts.** The first cortical block did not resolve all ten samples. In the sum, junction totals for the 247/252 protein paths are 7/39 WT and 7/21 P47T. Average 247 fraction increases by 8.66 points (leave one 0.32–16.99, 45 of 100 sex-compatible assignments as or more extreme). Mean 247 tag counts per 12 million sequences are 1.42 and 1.33 vs 7.50 and 4.17 for 252. The relative change does not establish gain of the shorter form. Only three of five internal comparisons are estimable, with one showing no shorter-form hits. Overlapping sequence words are not independent.

**Sodium channels.** Scn8a D fraction from counts averaged across junction sides changes by −1.94 points in block one, +8.85 in block two, and +1.99 in the sum (58/100 assignments). Only one right-side N hit across the ten cortical samples limits interpretation. Scn2a D is essentially unchanged in the sum (−0.03 points). No cortical exon-18 bypass hits were found under this exact tag definition. No full-length channel assignment or preferred gating direction follows.

**Two exon paths.** Cortical Nptn inclusion fraction falls by 4.97 and 7.89 points in the two blocks. Summed, it falls by 6.17 (leave one −8.29 to −4.06, 9/100 assignments). Mean inclusion tags per 12 million decrease from 63.88 to 53.96 and skipping rises from 50 to 54. Gabrg2 shifts by −4.57 points but mean inclusion and skipping both increase (33.13 to 37.79 and 23.00 to 31.58). These are tag counts, not protein concentrations. Their respective implications for neuroplastin and the GABA receptor differ even when the fraction falls in both.

**Anatomical boundary.** Under the same seven labels, cortical Nptn changes by −2.70 points compared with +1.72 in cerebellum. For Gabrg2 cortex changes by +0.99 against −6.27 in cerebellum. Six of 18 sex-compatible allocations give an absolute tissue difference as large for each. The regional Gabrg2 contrast in fractions emerges even though the shifts in inclusion counts are very similar (+9.88 cortex and +10.38 cerebellum). Neither transfer nor a region-specific rescue can be established. The labels suggest pairing but provide no additional independent cohort.

**Sensor retest.** The cortical Syt2 WT and P47T tag totals are 16 vs 4 and then 10 vs 12. The second block reverses the direction. Combined, the sex-balanced count ratio is 0.581, vs 0.952 for the complete count matrix. The same two estimates are 1.058 vs 1.155 for Sv2a and 1.022 vs 0.983 for Syt1. Wwox itself gives 0.243 vs 1.016, whereas cerebellum gives 2.417 vs 0.917. This strongly cautions against interpreting a single sparse sequence tag as a whole-gene effect. The complete matrix reuses the underlying libraries.

## Does GluN2D change its preferred cell type?

**Magnitude and direction.** In [the postnatal guide mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb), six glutamatergic subclasses and PV plus SST were combined within their respective groups while matching each nucleus only within its subclass, mouse, batch, depth quintile and guide UMI tertile. With the Wwox guide, 35 Grin2d UMIs enter the glutamatergic overlap and 342 the inhibitory overlap. Matched means in counts per million are 7.77 and 186.97. In the 48 animals contributing both groups, with equal animal weights, the relative change is 1.31 and 1.32 times larger on the glutamatergic side against the two respective controls. The ratio falls below one in at least one litter omission for each comparator. A relative shift does not establish a reversal of the much larger absolute difference.

**Transfer check.** The Fmr1 guide yields comparable relative contrasts of 1.02 and 0.99 under that same recipe (36 common animals), despite the [different functional result in an Fmr1 model](refine301.md). Grin2d guides yield quotients of 2.28 and 2.46, despite nominal targeting of the very transcript measured. A guide label does not prove amount or direction of functional receptor change. The screen does not reproduce the reference model well enough to rule a functional switch in or out in WWOX.

**Decision.** Retain (+)-EU1180-453 (experimental research compound) with creatine on hold. Require subtype-specific functional current and the direction of the late network effect before assigning a role to the second component. Maintain the holds on the channel and GABA interventions. Nptn deserves a better-controlled anatomical comparison, with a second check that the uneven seven-label subset did not manufacture a result.

## Replay

Run [block294.py](block294.py) with the public run-summary cache, this directory and the arguments CTX both 302 after completing [298](cortex298.md). Run [region298.py](region298.py) with this directory and 298 302 302, and [sensor299.py](sensor299.py) with this directory and 302. [New tags](tags302.tsv), [absolute counts](absolute302.tsv), [fractions](fraction302.tsv), [regional labels](region302.tsv), [full-matrix controls](capture302.tsv). Some numeric summaries use rounded presentation. Use exact table fields for replay. Read-one sampling, fixed words, repeated tissue labels and sparse denominators limit all comparisons.

Run [class302.py](class302.py) with the public mosaic cache and this directory using the [pinned features](class302.sha256). [Raw counts](unmatched302.tsv), [matched means](receptor302.tsv), [class quotients](preference302.tsv). Same source subclasses and control definitions as [300](circuit300.md), with an additional control for guide depth. Class quotients are ratios of changes vs matched controls on common animals. They measure nuclear RNA only.

## Next four

1. How exceptional is the shared seven-label cortical estimate against all sex- and genotype-compatible seven-label subsets?
2. Can a single low-coverage Wwox tag calibrate other paths, and does it overlap the coding change?
3. Is the apparent glutamatergic Grin2d shift concentrated in a small set of detections, and what remains after a stricter control comparison?
4. Which proposed combination or no-drug comparison should be tested first under the resulting uncertainty about PV recruitment, energy and release?
