# Cycle 135 · A shared activity contrast and a conditional chloride signal across models

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** The paired directions transfer from P17 deletion to adult P47T hippocampus and cortex. Specificity fails. Both also occur after acquired seizures. Later in the acquired series the direction of Slc12a5 depends on the reference. Interpret Nptx2/Arc as a candidate marker of prior activity and sampling time, with no established link to preservation of motor function.

## 1 · Does the pattern transfer?

**Question.** The P17 coding contrast motivates a joint Nptx2/Arc increase with reduced Slc12a5 relative to Syn1, Syt1 and Snap25. Check whether both direction criteria hold simultaneously in P47T hippocampus and cortex. Examine the same pair of directions in external acquired epilepsy cohorts as a specificity challenge. A single time window of convergence is weak, especially if other windows diverge. Prior expression results are available internally. This is a declared exploratory sensitivity, not a held-out test.

**Contrast.** [New table](pairtime.tsv). Each entry is mutant or post-insult divided by contemporaneous comparison, computed on the log scale. Syn sums Syn1, Syt1 and Snap25. Individual genes use median-of-ratios scaling. Ratios within samples cancel that factor.

|Comparison|Nptx2|Arc|Nptx2/Arc|Slc12a5|Slc12a5/Syn|
|---|---:|---:|---:|---:|---:|
|P47T prefrontal|6.05|0.77|7.84|0.91|0.90|
|P47T hippocampus|5.32|1.18|4.49|0.89|0.91|
|P47T parietal cortex|5.90|0.63|9.39|0.83|0.75|
|P47T cerebellum|2.90|0.99|2.93|0.82|0.91|
|Pilocarpine CA1 12 h|34.82|9.04|3.85|0.63|0.94|
|36 h|9.39|1.30|7.22|0.48|0.66|
|72 h|2.09|0.32|6.57|0.68|1.09|
|Kainate hippocampus day 3|8.12|1.58|5.14|0.55|1.01|
|Day 7|1.89|0.43|4.35|0.64|1.17|
|Day 14|2.31|0.59|3.92|0.72|1.10|

**Limits.** [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), [PMID 36828035](https://pmc.ncbi.nlm.nih.gov/articles/PMC10835625/), Methods and Figure 1. Ages 150–280 days, five per arm outside cerebellum and four controls versus three mutants there. Use deposited sex labels (three male controls and two male mutants outside cerebellum) despite a different general description in Methods. Average the two within-sex log contrasts equally. Regional labels repeat across areas. Do not count four independent cohorts. Three adult monitored mutants had 11–22 seizures over 43–53 hours. Time relative to each RNA sample was not measured here. Neither this nor P17 sampling isolates genotype from seizure history or maturation.

## 2 · Do acquired comparisons challenge specificity?

**Timing.** [GSE241219](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE241219), PMID 38092829, three per arm at the three matched CA1 windows. [GSE319769](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE319769), PMID 42230582, six per arm per window. Omit unmatched 6 and 24 hours. All six Nptx2/Arc contrasts rise, even when both components increase. At 72 hours a falling Arc level magnifies the ratio. Replacing Arc with the sum of Arc, Fos and Egr1 leaves the upward direction at every window. These are between-group comparisons, not within-animal dynamics. No transfer of the calendar time scale to human episodes.

**Dynamics.** [PMID 34818031](https://pmc.ncbi.nlm.nih.gov/articles/PMC8612534/), Figures 2–3. Extracellular NPTX2 reporter puncta after stimulation in mouse cortex increased in the group at two and 24 hours and returned near baseline by 48 hours. A reporter under an exogenous promoter cannot infer transcription from the native locus. Accumulation can reflect release or slower removal. Identify a production, release or residence-time change before assigning function.

## 3 · How stable is the chloride comparison?

**Denominator.** Slc12a5/Syn in P47T hippocampus gives 0.908 (one-library omissions 0.884–0.933) and cortex 0.752 (0.681–0.831). Sex-preserving allocation counts meeting or exceeding the absolute log contrasts are 8 and 3 of 100 respectively. These are descriptive unadjusted counts. For cortex, replacing Syn with Map2 plus Rbfox3 moves the fold to about 0.96, with opposite directions between sex strata. At day seven after kainate Slc12a5/Syn rises to 1.174 while Slc12a5 relative to Map2 plus Rbfox3 stays below one. Damage to presynaptic structures and changing cellular composition can affect either reference. No direct test of within-cell extrusion.

## 4 · Does faster recovery always mean better extrusion?

**Direction.** [PMID 27853135](https://www.nature.com/articles/ncomms13495), Figure 4. Following optogenetic chloride depletion with KCC2 inhibited, adding bumetanide slowed chloride reaccumulation from about 38 to 58 seconds. This is the opposite starting perturbation to loading. Define recovery direction and the initial chloride displacement before comparing rates.

**Probe.** [PMID 36889319](https://pmc.ncbi.nlm.nih.gov/articles/PMC10040380/), Figure 3. OV350 (experimental KCC2 activator) reduced estimated chloride from 7.7 to 5.1 mM versus 7.6 to 7.4 with vehicle. Both conditions included bumetanide and tetrodotoxin. This supports an incremental chloride change on a controlled background. It cannot rank two transporter interventions or identify beneficial drug combinations during ongoing activity.

**Replay.** Run `python3 -B PATH/pairtime.py GEO_FOLDER OUTPUT`. Uses the public [transition reader](../axonal_reserve_20261225/transition.py) and [input manifest](../axonal_reserve_20261225/transition.sha256). The paired metric is new. Single-gene estimates share source material with earlier analyses. Refit scaling after omission when sex strata remain estimable. Unsampled uncertainty in composition is not captured. Byte-identical replay.

**Next four questions.** Does the Nptx2/Arc shift remain in matched P17 excitatory nuclei? Is low Slc12a5 concentrated in mature profiles? What direct readout separates delayed NPTX2 secretion from extracellular persistence? Does inhibition survive chloride loading when initial GABA drive is matched?
