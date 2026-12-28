# Cycle 127 · A stable marker and an unstable channel balance

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Withdraw the simple inference of an SK2 deficiency. The transcript contrast with CaV3.3 nearly vanishes with guide-depth matching. Higher Pvalb is more stable, although selection and cell identity remain unresolved. Test the timing of calcium buffering after a prior voltage change, including the possibility of normal SK recruitment.

## 1 · Does the marker rise occur in cells with lower Kcnn2?

**Covariation.** Same mixed RT-ZI thalamic inhibitory group in [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/). [Analysis choices](cosk_plan.md). Among 24 guide profiles from 17 mice and six litters, Kcnn2 and Pvalb were both detected in all. Pearson correlation was +0.536 in raw counts versus +0.115 after library-size normalization, leaving one profile out −0.053 to +0.210. No robust inverse relation within the guide arm. The group mean contrast cannot be interpreted as a paired change within each cell.

**Selection.** [New supports](cosk.tsv). Kcnn2/Cacna1i was 0.815 before guide-depth adjustment and 0.994 among 17 guide profiles with that adjustment. Kcnn2/Pvalb was 0.635 and 0.696. Matching also on detected Spp1 and Ecel1 reduced the guide sample to seven from three litters. Kcnn2 alone then rose to 1.101 while Pvalb remained 1.304. The role of changed support needs a same-profile comparison.

## 2 · Which contrast should survive?

**Shuffles.** [Conditional comparison](sk_shuffle.tsv). Add-one absolute-log fractions from 9,999 permutations were 0.2073 for the planned Kcnn2/Cacna1i contrast, 0.0891 for Kcnn2, 0.0023 for Pvalb, 0.0498 for Pvalb divided by Gad1 plus Gad2 and 0.0009 for the post hoc Kcnn2/Pvalb. Wwox itself gave 0.1209. The low tail for the selected ratio is not independent confirmation. Reused markers, unequal sampling, within-animal dependencies and post-selection all matter. The stable finding is the direction of the marker in the tested matches.

**Calcium.** [PMID 23486206](https://doi.org/10.1152/jn.00375.2012), Table 1, reticular thalamic recordings. PV deletion prolonged type II bursts and lowered intraburst frequency with similar counts. [PMID 23551945](https://pmc.ncbi.nlm.nih.gov/articles/PMC3717224/) Figure 3, striatal interneuron model and recordings. Buffering a peak can coexist with more residual calcium between spikes. Test fast and delayed dendritic calcium and SK current with the same T-type entry. Opposite predictions remain for initial and delayed responses.

## 3 · Does consolidation imply a lower barrier to waking?

**Fragmentation.** [PMID 35902628](https://www.nature.com/articles/s41380-022-01700-w), Figures 1 and 5, mouse Gclm deletion. More wake and non-REM episodes coexisted with similar total state durations. NAC attenuated fragmentation while abnormal coupling of cingulate and anterodorsal thalamic activity persisted. This is a comparator for partial recovery. A behavioral response threshold was not established. Separate wake onset, maintenance, coordination and the next correct response.

## 4 · Can a compound isolate the timing effect?

**Probe.** [PMID 37837643](https://pubmed.ncbi.nlm.nih.gov/37837643/) Figures 3–4. In reticular slices CyPPA and NS309 prolonged the interval after a burst. NS309 also suppressed spike count. [PMID 17486140](https://pubmed.ncbi.nlm.nih.gov/17486140/) indicates that CyPPA also acts at SK3. Require a channel-specific control. [PMID 19944112](https://pmc.ncbi.nlm.nih.gov/articles/PMC3311509/), Figure 3, reports impaired later object recognition with systemic CyPPA. No verified regional free concentration links the experiments. Use these as timing probes only. Neither has a supported combination partner here.

**Replay.** Run [cosk.py](cosk.py) using CACHE and OUTPUT per cycle 126. [Within-guide correlations](sk_corr.tsv), [rematching](cosk.tsv) and [shuffle table](sk_shuffle.tsv). A minimum of five guide profiles is required for displayed subsets. A fine six-way sensitivity is not implied by an absent row.

**Next four questions.** How much change follows the selected nuclei versus control weights? Do alternate inhibitory markers track Pvalb? Can glutathione support change state persistence independently from coupling? Which minimal comparison separates useful stabilization from excessive restraint?
