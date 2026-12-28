# Cycle 134 · Separate extracellular support from the response of the receiving cell

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Deprioritize a common shortage of Nptx2 transcript in candidate excitatory source cells. A mismatch between transcript supply and synaptic deposition remains plausible. Pair this question with the sign of GABA in the receiving circuit. No evidence that recovery can be inferred from larger first responses.

## 1 · Which side contributes the RNA?

**Source.** [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [reanalysis](neighbor.tsv) of the mouse mosaic screen. Match as in [cycle 129](animal.md), original subclass support. In cortical excitatory profiles with Wwox guides (407 profiles from 67 mice), Nptx1, Nptx2 and Nptxr give 1.071, 1.026 and 0.998 versus pooled controls. In thalamic excitatory profiles (278 from 63 mice) they give 1.155, 0.968 and 1.075. For Nptx2 the corresponding raw guide UMI counts are 437 and 346. Tissue identity does not identify a specific presynaptic partner. No direct information on secretion, cleavage or localization.

**Transfer.** [P17 hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), [bulk results](neighbor_bulk.tsv). Complete coding Nptx2 rises to 2.138 (single-library omissions 1.499–3.314) and 1.370 (1.166–1.549). The three-member sums give 0.877 and 0.939. Nptxr gives 0.863 and 0.843. Nptx2 remains higher relative to Syt1, Snap25 and Syn1 summed (2.330 and 1.171), whereas Fos plus Egr1 plus Arc gives 0.613 and 0.333 before scaling. Different kinetics, changes in tissue composition and recent activity can separate these readouts. This does not establish a compensatory program.

## 2 · What does the mixed signal mean?

**Mixture.** In RT-ZI the 0.585 three-member contrast includes just one Nptx2, two Nptx1 and 31 Nptxr guide UMIs. The lower family mean is poor evidence of reduced supply of secreted NPTX2. In PV cortex Nptxr is 1.202 and the only eight Nptx2 guide UMIs do not resolve a deficit. No inference about connected donor cells.

**Redundancy.** [PMID 25754824](https://pmc.ncbi.nlm.nih.gov/articles/PMC4368480/), Figures 2–4. In juvenile hippocampus, single deletions did not reproduce the full functional deficit of joint Nptx2 and Nptxr loss. Synaptic membrane GluA4/actin fell from 5.8 to 0.57 (three mice per genotype) despite similar measured GluA4 RNA. [PMID 40750687](https://www.nature.com/articles/s41422-025-01157-w), Figure 3, selective deletion in adult dentate ensembles shows context-dependent dependence on Nptx2. The effect of one member cannot be estimated from the family sum. No claim of impaired WWOX protein deposition.

## 3 · Does more inhibition have the same meaning on both sides?

**Chloride.** In the screen Slc12a5 is 1.013 and 0.988 in cortical and thalamic excitatory profiles, versus 0.707 in mixed RT-ZI. Bulk complete coding estimates are 0.644 in hippocampus and 0.617 in cortex. Compare the receiving cell directly. [PMID 29273603](https://pmc.ncbi.nlm.nih.gov/articles/PMC5792478/), Figures 2, 5 and 7. Gramicidin measurements gave GABA reversal of −62 versus −79 mV in reticular versus ventrobasal relay cells (13 and 14 cells). Transport capacity under repeated chloride load matters. The resting reversal potential cannot establish spike probability.

**Burst.** [PMID 22674255](https://pmc.ncbi.nlm.nih.gov/articles/PMC3376355/), Figure 4. In a separate preparation blocking T-type calcium channels reduced GABA-evoked spikes from 4.8 to zero in five reticular cells. Depolarization can also shunt excitation. Require initial membrane voltage, native chloride recovery and spike response at matched afferent drive. Mixed RT-ZI data cannot map to either recording unambiguously.

## 4 · Can a first response spend the reserve?

**Release.** [PMID 38346189](https://doi.org/10.1073/pnas.2301449121), Figures 1–2. In mouse medial habenular terminals GABA-B activation shifts release toward a strong initial response with 4.1-fold estimated readily releasable pool size. Advantage wanes during a train. Conversely [PMID 11245670](https://pmc.ncbi.nlm.nih.gov/articles/PMC6762601/), Figures 1–3, in avian auditory synapses baclofen depressed the first response while enhancing later responses at 200 Hz. Different sites, concentrations and stimulus histories. These are physiological controls. Neither response pattern establishes a metabolic mechanism.

**Comparison.** Preserve both absolute endpoints and recovery over multiple intervals. For energy pairs, measure terminal demand and later useful output. For OV350 (experimental KCC2 modulator) plus creatine, require region-specific chloride and potassium trajectories and preserved function. For AMPA pairs, check whether any history-dependent gain survives on a subsequent train. No new joint exposure evidence.

**Replay.** Run `python3 -B PATH/neighbor.py CACHE OUTPUT` from the directory with [cycle 130 files](vpack.md), using [additional features](neighbor.sha256). Bulk and guide tables reproduced exactly. All ratios use separate preparations and the same original cohorts as previous cycles.

**Next four questions.** Do divergent activity markers replicate in independent Wwox material? Could NPTX2 regulation reflect a different time window? Is neuronal KCC2 lower in a different Wwox model? Does preserving GABA function require preventing chloride loading rather than increasing extrusion?
