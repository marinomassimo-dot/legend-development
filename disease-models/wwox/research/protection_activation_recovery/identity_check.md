# Cycle 144 · Categorical guide audit and direct Wwox evidence for pathway dependence

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Preserve the challenge to a common scaffold deficit. The clearest Wwox-specific functional distinction is pathway-dependent population recruitment. Separate amplification at onset from the ability to sustain or reset activity.

## 1 · A corrected guide check

**Correction.** In [cycle 143](position.md) the initial label for a sensitivity analysis conflated guide UMI count with guide identity. The corrected [table](position.tsv) names the count grouping explicitly. Main estimates did not use this grouping. Here the [same public preprint, PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), is linked to categorical guide calls using the [cycle 131 reader](gverify.py). All 2,111 Wwox-labelled profiles joined one-to-one with source, target, RNA depth and guide count verified. No sample identifiers exported.

**Identity.** [New results](identity_check.tsv). Refit matching after each guide omission. Hippocampal Rgs7bp/Rgs7 is 1.130–1.176 when leaving out one of four guides and 1.054–1.247 when keeping one guide. The count-based omissions in the preceding table were 1.086–1.186. Both comparisons oppose a common deficit. The four single-guide Wwox contrasts span 0.491–0.948 with only 6–12 guide-arm Wwox UMIs per subset. They do not establish an ordered relation of scaffold expression with degree of protein loss.

## 2 · Is an afferent class responsible?

**Subfields.** Independently rematching predicted CA3 gives 36 guide profiles with Wwox 1.096 and Rgs7bp 1.079. CA1 plus prosubiculum and dentate groups have only one and two guide-arm Wwox UMIs respectively. Target engagement cannot be assumed from reporter or guide detection. These observations cannot select a CA3-specific mechanism or a cell type to treat.

## 3 · What has actually been measured in Wwox?

**Responses.** [PMID 34634460](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/), Figure 5 and electrophysiology methods. In the authors' CA1-to-CA3 configuration, neuronal loss increased population spikes at 40–100 µA. The CA3-to-CA1 configuration did not show a corresponding detected difference. WT six slices from five mice and loss eight from four. Stabilized, widely spaced pulses and averaging do not provide a recovery curve. Electrical stimulation does not identify a unique afferent or exclude antidromic activation.

**Alternative.** [PMID 31749686](https://doi.org/10.3389/fncel.2019.00465), Figures 2 and 4. In Gpr158-deficient mice both Schaffer-evoked CA1 currents were lower while paired-pulse ratio remained similar (p=0.945). Increased intrinsic excitability could coexist with weaker input. This external comparison shows why absolute first and second responses, presynaptic recruitment and spike failures belong together. It does not identify the Wwox mechanism.

## 4 · Does a combination meet that functional standard?

**Energy.** [PMID 33318177](https://pmc.ncbi.nlm.nih.gov/articles/PMC7776900/), Results referring to S7, reports a roughly 2.6-fold risk reduction for degeneration in the combined arm of a mouse glaucoma comparison. It is not a 2.6-fold improvement over the best component in repeated firing. [Patent application EP3364973A1](https://patents.google.com/patent/EP3364973A1/en), descriptions of Figures 14–15, provides a lead on evoked retinal function. Treat as overlapping until provenance and the comparator can be checked. No independent confirmation credited.

**Selection.** Keep nicotinamide plus pyruvate as a priority laboratory comparison when metabolic recovery fails. No change in delivery confidence. Testing an inhibitory combination requires measuring recovery of useful transmission as well as absence of pathological bursts. No treatment implication.

**Replay.** Run `python3 -B PATH/identity_check.py CACHE AUX OUTPUT` with [cycle 143 inputs](position.md) and [the categorical data](gverify.md). Base comparisons and separate guide subsets use identical matching variables, with depth quintiles re-estimated on each subset. The categorical and corrected depth tables each replayed byte for byte.

**Next four questions.** Are the retinal functional claims incremental over both ingredients? How does normal sensory adaptation change the sign of a desirable response? Can independent evidence connect this to WWOX development? Which exposure or reserve limitation would move a combination in either ranking?
