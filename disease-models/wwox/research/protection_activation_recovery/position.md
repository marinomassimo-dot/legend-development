# Cycle 143 · No common Rgs7bp decrease in the postnatal mosaic comparison

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Withdraw generalized Rgs7bp loss as the basis for choosing a compound. Preserve a state-dependent experiment on termination kinetics. Compare connection strength with decay at equal recruitment. The strongest human relative change may reflect developmental stage, cell mix or a specific line.

## 1 · Does the marker contrast replicate after matching?

**Screen.** [Preprint PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [public browser](https://cells.ucsc.edu/?ds=whole-brain-perturb), [new feature checksums](position.sha256), [results](position.tsv). Match guide-labelled Wwox, non-target and safe-target profiles within animal, batch, predicted group and subclass, regional depth quintile and detection of Dcx or Sox11 and of Calb1. Within each stratum weight each arm to its smallest size. Compare weighted guide mean CPM to the equal mean of the two control arms. State markers provide sensitivity to composition. They cannot establish developmental age or exclude selection after perturbation.

**Results.** Guide Rgs7bp folds 1.065 hippocampal excitatory (77 profiles, 33 mice), 0.959 cortical excitatory (359, 62), 0.998 cortical PV-labelled (96, 44), 0.993 thalamic excitatory (257, 62). All comparisons include eight litters. Wwox folds 0.683, 1.011, 0.781 and 0.870 respectively. Cortical excitatory target engagement is particularly uncertain. Guide labels do not establish protein loss. This result opposes assuming a shared cell-autonomous transcript decrease, while leaving severe congenital loss open.

## 2 · Does a partner move instead?

**Partners.** Hippocampal Rgs7bp is 1.166 without the additional maturity indicators. After including them, ratios relative to Rgs7, Gnb5 and Gpr158 are 1.158, 0.825 and 0.916. The Rgs7-relative direction remains above one on omission of each guide UMI count group (1.086–1.186). This is guide depth. See [cycle 144](identity_check.md) for a separate analysis by guide identity, opposite to [the human organoid result](anchors.md). Values are ratios of means within each arm, followed by equal control-arm averaging. Omission checks reuse the same support. No independent repetition of the perturbation screen.

**Development.** [PMID 18248908](https://pmc.ncbi.nlm.nih.gov/articles/PMC2292831/), Figure 5. R7BP and Gβ5 rise postnatally in whole mouse brain. That comparison cannot specify the trajectory in one human cell type. [PMID 18842904](https://pmc.ncbi.nlm.nih.gov/articles/PMC2587022/), Figures 3–4. In retinal bipolar cells loss of R7BP can leave dendritic localization and much of the measured response intact. Compensation is circuit dependent. No visual phenotype is inferred.

## 3 · Could the other anchor change recruitment independently?

**Architecture.** [PMID 30290982](https://pmc.ncbi.nlm.nih.gov/articles/PMC6351853/), Figures 3 and 5–7. GPR158 can organize contacts through its extracellular region. In deficient mouse mossy-fiber synapses active zones were 26% shorter and both AMPA and NMDA responses declined. A preserved receptor ratio can hide a weaker input. The contribution of intracellular GIRK signaling in vivo remains unresolved. Compare absolute mossy-fiber and recurrent inputs to CA3 alongside current decay.

## 4 · How should a late benefit be judged?

**Intervals.** [PMID 12832501](https://pmc.ncbi.nlm.nih.gov/articles/PMC2966496/), Figure 3, CA3 to CA1 synaptic inhibition by baclofen depended on the preceding interval. [PMID 23940376](https://pmc.ncbi.nlm.nih.gov/articles/PMC3800460/), Figures 5–6, a reduction in relative depression in a specialized auditory synapse coexisted with a smaller first current and more failures during sound stimulation. Require absolute first and late output, failure frequency and timing under controlled input. A better late-to-first ratio alone would not promote ganaxolone plus tiagabine.

**Replay.** Run `python3 -B PATH/position.py CACHE OUTPUT` with the public screen cache described in [statecell.py](statecell.py), [sst.py](sst.py) and the additional hashed features. The script reuses the established data readers. Table matched on replay.

**Next four questions.** Does input identity explain the hippocampal sign difference? Does guide-specific engagement track the scaffold? Which evidence separates maintenance from reversal of the state? Can a response score distinguish preserving a late signal from suppressing its first component?
