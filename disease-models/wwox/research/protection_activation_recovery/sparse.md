# Cycle 124 · A rare channel signal and two measures of a cue

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Test the balance between absolute bursting and information carried by bursts. Reduced overall bursting, fewer units preferring the rewarded cue and a smaller mean cue effect are different claims. Only the first two are robust descriptive directions in the workbook. The sparse Wwox RNA result is weaker than its raw fold suggests.

## 1 · How much of the apparent increase is detection?

**Detection.** [Analysis choices](sparse_plan.md). In the [Wwox guide screen](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), PMID 42039528, the 1.450 thalamic glutamatergic Cacna1h ratio decomposes into 1.308 for detection and 1.109 for abundance among positives. The latter uses weighted total divided by weighted prevalence within each arm or equally pooled controls. Detection was 10.65% versus 8.14%. Restricted to Slc17a6 with no detected Gad1, Gad2 or Slc32a1, the ratio rose to 1.763, but only 19 of 191 guide nuclei contributed signal. Restricting to both Hcn2 and Hcn4 gave 1.343. The double negative had insufficient support.

**Scale.** [Conditional shuffles](sparse_null.tsv), seed 124, 4,999 draws as in cycle 119. The add-one absolute-log fraction was 0.117 for Cacna1h, 0.181 for its detection and 0.0374 for Cacna1g/Hcn2. The last is nominal in the same post-selection panel. Exchangeability within strata is an assumption. Dependence across nuclei from the same mouse and multiple contrasts prevent a validation claim. The Hcn4 substitution reversed the latter contrast in [cycle 123](relay.md).

## 2 · Location and direction

**Site.** Cacna1h mean in the matched thalamic inhibitory control group was 240 per million compared with 7.17 in thalamic glutamatergic controls. The guide contrast in inhibitory profiles was only 1.035, with 24 supported guide profiles. The two populations have different matched strata. [PMID 10066243](https://pubmed.ncbi.nlm.nih.gov/10066243/) rat in situ mapping distinguishes alpha1H-rich reticular from alpha1G-rich relay cells. A broad thalamic label does not localize a channel current.

**Circuit.** [PMID 29468672](https://pmc.ncbi.nlm.nih.gov/articles/PMC5900875/), Figure 6. Regional knockdown in adult GAERS shortened discharge duration from 7.9 to 3.0 s with no detectable frequency difference. [PMID 21639922](https://pmc.ncbi.nlm.nih.gov/articles/PMC3127773/), Figure 4D. Global loss increased the share of ventroposterior spikes in bursts from 69.7% to 86%. This juxtaposition raises an indirect reticular effect and separates a seizure endpoint from physiological relay firing.

## 3 · Does the numerical interpretation change with unit selection?

**Selection.** [Heimburg et al.](https://www.nature.com/articles/s41467-026-76581-6), PMID 42581298, same workbook as cycle 123. Mean overall burstiness was 0.276 on vehicle, 0.251 with Z944 and 0.202 with genetic perturbation, 422, 422 and 305 units in Figure 6i. Figure 6j restricts analysis to touch-modulated units. Its labels cannot all be linked to 6i. Only 64 of 140 vehicle labels even overlap, so avoid a direct join.

**Missing.** Figure 6j rows 511–512 and 517–518. Of 140 nominally paired units, the wide cue exceeded narrow in 89 on vehicle. With Z944 the direction held in 60 of 123 complete units. Even assigning all 17 incomplete units to that direction gives at most 77. These counts describe the sign of a contrast, without requiring significant preference per unit. They do not measure discrimination by animals.

**Bounds.** Mean difference of wide-minus-narrow indices under Z944 minus vehicle was +0.0082 on the 123 complete units. Assuming zero for each missing value would give −0.0067. The deposited 12 absent narrow and five absent wide values could yield −0.128 to +0.115 using the index bounds of −1 to +1. Unknown entries cannot be equated to an observed zero spike count. The mean direction is unresolved. Animal clustering cannot be recovered from these sheet labels. No comparison of within-condition p values substitutes for the interaction.

## 4 · Would the same pharmacology always be unfavorable?

**Context.** [PMID 27282256](https://pubmed.ncbi.nlm.nih.gov/27282256/), abstract. Z944 improved crossmodal and visual recognition in a genetic absence model. The expert whisker result in cycle 123 had the opposite behavioral direction in a different task and population. No matched free exposure comparison. Retain the blocker as a single experimental probe only.

**Ascorbate.** [PMID 19357270](https://pmc.ncbi.nlm.nih.gov/articles/PMC2754076/) Figures 2 and 6. Thirty-one days after experimental status, thalamic CaV3.2 transcript was 2.1-fold control. A 1 mM ascorbate bath reduced midline T-current to 87.6% of baseline. Injury can precede channel recruitment. A redox intervention could change excitability directly. Test that possibility at measured exposure before attributing functional change to antioxidant reserve.

**Replay.** [sparse.py](sparse.py) with the previous CACHE and OUTPUT gives [sparse.tsv](sparse.tsv) and the shuffle table. [units.py](units.py) uses the source-data cache per cycle 123 and OUTPUT to generate [unit summaries](units.tsv) and [bounds](unit_bounds.tsv). No participant or cell identifiers released.

**Next four questions.** Does extracellular ascorbate reach a channel-relevant range? Could a reducing agent increase current instead? Can an independent seizure model separate protection from expenditure? Does any Wwox population indicate a selective vulnerability to ascorbate handling?
