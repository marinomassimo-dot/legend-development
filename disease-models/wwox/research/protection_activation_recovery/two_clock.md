# Cycle 117 · The larger voltage change did not identify the larger spike response

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** In non-anesthetized mice starting in a cortical Down state, the larger voltage change occurred under SST suppression and the larger firing change under PV suppression. The ordering depends on what is measured. A direct counterexample weakens the assumption that glutamine supply and creatine loading are necessarily complementary. Keep that pair on hold.

## 1 · What can be reproduced?

**Availability.** [Analysis note](two_clock_plan.md), [Zucca et al., Figs. 4–5 and electrophysiological analysis](https://elifesciences.org/articles/26177), PMID 28509666. Reported latencies from photoinhibition to an Up state were 30 ± 5 vs 67 ± 11 ms (PV vs SST) in non-anesthetized mice. The spreadsheets [Fig. 4](https://cdn.elifesciences.org/articles/26177/elife-26177-fig4-data1-v2.xlsx) and [Fig. 5](https://cdn.elifesciences.org/articles/26177/elife-26177-fig5-data1-v2.xlsx) contain window averages and lack individual transition times. The text and captions differ on animal counts for the PV Down comparison. Figure 5 methods mention Down starts while the workbook and legends include Up starts. Use the Down panels as primary, eight cells per condition. No animal-level precision inferred.

**Recalculation.** Each entry is a within-cell change from the preceding window, averaged over that panel. The duration of illumination was 500 ms. For non-anesthetized animals voltage used 50 ms before and 100 ms after, whereas firing used one second before and one second after. The panels cannot resolve the same post-light instant. [Window results](two_clock.tsv) and [differences](two_clock_difference.tsv).

| Start in Down | PV suppressed | SST suppressed | PV minus SST | Range omitting one cell |
| --- | ---: | ---: | ---: | ---: |
| Voltage during, mV | +12.30 | +16.71 | −4.41 | −5.20 to −3.15 |
| Rate during, Hz | +4.48 | +2.46 | +2.02 | +0.84 to +2.93 |
| Voltage after, mV | +8.25 | +6.00 | +2.25 | +1.68 to +2.84 |
| Rate after, Hz | +0.24 | +0.29 | −0.05 | −0.27 to +0.11 |

**Firing.** During light, all eight PV-suppression changes were positive. Under SST suppression three were positive, three zero, two negative, median zero. Absolute mean rates were 4.92 vs 2.62 Hz, so unequal starting rates alone cannot explain the ordering. Group differences do not establish coupling between voltage and spikes within an individual neuron. The post-light firing contrast changes sign on deletion of one observation. The voltage order during light also reverses in anesthetized Down trials (PV minus SST +5.47 mV). Use the actual starting state.

## 2 · Can either population sustain the state longer?

**Persistence.** The paper supports prolongation during inhibition of either population. The reported windows cannot rank the duration after inhibitory drive returns. Even on Up starts, the mean rate change in non-anesthetized animals was +5.86 versus +1.85 Hz during suppression and +0.13 vs +0.03 Hz afterwards. Fast entry, membrane depolarization, firing persistence and the ability to respond to another input remain distinct. A cortical Up state is not a clinical awakening.

## 3 · Why more spikes can mislead

**Precision.** [Whisker study, Fig. 4D–E](https://pmc.ncbi.nlm.nih.gov/articles/PMC9653449/), PMID 36371511. Partial PV suppression increased activity but neural detectability at half intensity fell from AUROC 0.64 to 0.61 (98 units). The full-intensity difference was inconclusive. [Auditory decoding, Figs. 3–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC10356822/), PMID 37468561, showed poorer rate-independent temporal decoding during PV suppression in clean and masked conditions. Total spike counts decoded poorly. Neural classification cannot establish behavioral accuracy. For WWOX, seek a response at the correct time with preserved rejection of non-targets.

## 4 · Could an energy partner weaken transmitter supply?

**Counterexample.** [Rat neostriatal slices, abstract](https://pubmed.ncbi.nlm.nih.gov/1971006/), PMID 1971006. Creatine reduced accumulation of labelled GABA synthesized from labelled glutamine or glutamate, with the lowest reported effective bath concentration 5 mM. At 25 mM it reduced glutamate decarboxylase activity in vitro and labelled GABA release. These bath conditions are not a measured pediatric exposure. Distinguish total tissue loading, free extracellular creatine and presynaptic concentration. This evidence specifically challenges assumed compatibility in a precursor experiment. It does not show general harm from creatine.

**Comparator.** [Synaptosomes, abstract](https://pubmed.ncbi.nlm.nih.gov/17290782/), PMID 17290782, showed more labelled GABA exocytosis with pyruvate plus glucose, under 4-aminopyridine and without a glutamine arm. [System A study, abstract](https://pubmed.ncbi.nlm.nih.gov/17504265/), PMID 17504265, found no basal miniature-current gain with added glutamine. If both substrate and precursor limitation are observed, prioritize the glutamine plus pyruvate comparison over glutamine plus creatine. Neither has a verified selective benefit. Galeno retains the latter hold, with a weaker mechanistic rationale and no change of delivery tier.

**Replay.** Run `python3 two_clock.py CACHE OUTPUT` with NumPy. [Code](two_clock.py) verifies both source hashes and reads cached cells in Sheet1. Lines in the tables identify the heading position, source figure, state and condition. Deletion ranges are descriptive across observations, without animal linkage.

**Next four questions.** Does activating inhibitory cells show the reverse pattern? Is the effect local or distributed? Does a creatine effect on GABA persist outside the high-concentration slice conditions? Is an ATP-mediated gain separable from neurotransmitter recycling?
