# Cycle 199 · A lower starting signal changes the meaning of early recovery

**Decision.** Preserve the direct Wwox timing phenotype. The priority is to separate the number of successfully recruited axons from the precision of their arrival and recovery of the energy pool. The relative ATP lead in [198](reversal198.md) survives several definitions of recovery but does not establish an absolute metabolic advantage. Public data only, selected figures and methods.

## 1 · Does the recovery order survive an unequal starting point?

**Capacity.** [PMID 33196637](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3000943) · [S1 Data](https://doi.org/10.1371/journal.pbio.3000943.s001), reanalysis of Fig 1E,F. At the 0.8 mA point, the raw amplitude means for ten control and eight Plp-null nerves are 11.85 and 8.05 in worksheet units, a ratio of 0.679. After each trace is divided by its own 1 mA value the same means become 0.9704 and 0.9701. The curve at this point looks almost identical even though very different raw capacities are engaged. At 0.3 mA, normalized means are 0.612 and 0.468. Amplitude cannot be substituted for area in the Fig 4 recovery analysis. [Current sweep](dose199.tsv) · [Scale comparisons](ratio199.tsv).

**Scale challenge.** [PMID 33196637](https://pmc.ncbi.nlm.nih.gov/articles/PMC7704050/), Fig 4A,E, same mean curves as cycle 198. Consider a fixed threshold of 0.50 in units of control dynamic range for each signal. Multiply the Plp-null normalized ATP sensor trace by a hypothetical range ratio q and its CAP trace by r. For r=1, q must reach approximately 0.764 for the ATP trace to cross before CAP for at least 60 seconds. At q=0.80 ATP leads by 0.39 min. At 0.75 it lags by 0.82 min. Deleting one trajectory in each series gives boundaries 0.727–0.839. Set r=0.80 and the boundary moves to 0.653. The arithmetic changes without any kinetic change in the original curves. [Breakpoints](breaks199.tsv) · [Sensitivity grid](stress199.tsv).

**Unknown floor.** [PMID 33196637](https://pmc.ncbi.nlm.nih.gov/articles/PMC7704050/), Fig 2A,D,E and Methods. The raw mean resting FRET/CFP ratio gives a null/control ratio of 0.851. Dynamic range depends on the depleted intensity in each nerve. Even with a common floor, a hypothetical value of 1 in FRET/CFP units gives (2.060−1)/(2.421−1) = 0.746. Neither floor nor coupling to Fig 4 is established. Baseline lifetime and intensity are different measures. No extrapolation to absolute ATP from lifetime calibration in a different preparation. [Illustration](floor199.tsv).

## 2 · What is actually known in Wwox?

**Delay.** [PMID 33914858](https://academic.oup.com/brain/article/144/10/3061/6259140), Fig 5D. Cortical recording at 250 µm following callosal stimulation in neuronal S-KO shows increased N1 latency (p=.0104), no detected N2 difference (p=.5737) and a lower N1/N2 peak ratio (p=.0030). Eight slices per arm from five and six animals. One distance and a peak ratio do not separate dispersion, conduction speed, the number recruited or a change in N2 amplitude. This is the study family behind the recurrent P17 expression comparisons.

**Motor contrast.** [PMID 32000863](https://link.springer.com/article/10.1186/s40478-020-0883-3), Fig 2 and Methods, revisiting [the prior comparison](preserved.md). In three-week-old mice latency to the major positive peak was 1.39, 2.13 and 2.44 ms for wild type, heterozygote and null. Peak-to-peak amplitudes were 59.2, 59.6 and 11.8 µV (10, 5 and 4 animals). The heterozygote has a delayed response with little difference in mean amplitude. It is not a model of biallelic SCAR12. The motor pathway includes peripheral and muscle contributions.

**Waveform ambiguity.** [PMID 32000863](https://link.springer.com/article/10.1186/s40478-020-0883-3) supplies the group means, not the following models. Let the individual waveform be a derivative of a Gaussian. Adding Gaussian arrival jitter broadens the width by a factor w. At relative gain g the peak ratio becomes g/w² and the rectified area ratio g/w. Aligning the positive peak independently, the observed null peak ratio 0.199 is compatible both with gain 0.199 at fixed width and gain 1 at width 2.24. Predicted rectified areas are 0.199 and 0.446. This is a counterexample to unique attribution from a peak, not a reconstruction or a biologically calibrated jitter estimate. Biphasic cancellation can reduce even a wide-window area. Require width, arrival distribution and independent confirmation of successful spikes. [Arithmetic](ambiguous199.tsv).

## 3 · Could oligodendroglia affect both timing and fuel?

**Dual mechanism.** [PMID 38267524](https://pmc.ncbi.nlm.nih.gov/articles/PMC10917689/), Figs 3e–f, 5h–k and Extended Data 5e, 7. Blocking barium-sensitive channels reduced the activity-associated axonal lactate increase by 34 ± 11% at 50 Hz (seven mice). Elevated extracellular potassium can increase lactate even with spike blockade. In a separate oligodendroglial Kir4.1 loss comparison, CAP peak latency recovered more slowly at 50 Hz. The initial ATP recovery rate did not show a difference (p=.54), while the later ATP endpoint was slightly reduced (p=.0498). This leaves both extracellular potassium handling and substrate transfer open. The pharmacological block lacks specificity and the measurements do not identify a sole mediator.

**Bypass boundary.** [PMID 27292539](https://pmc.ncbi.nlm.nih.gov/articles/PMC9084537/) Fig 4C–E reports poorer conduction recovery after oxygen and glucose deprivation in oligodendroglial NR1 loss (12 versus 11 nerves). With 20 mM lactate the difference was no longer detected (six versus eight). This is compatible with a substrate limitation under injury. It does not show equivalence, a useful pediatric concentration, or preservation of routine high-frequency timing.

## 4 · Does chronic adaptation change what to compare?

**Adaptation.** [PMID 30919030](https://pmc.ncbi.nlm.nih.gov/articles/PMC6570703/) Fig 3h–n. In the different Plp1tgB model, following prolonged 5 Hz activity with lactate and subsequent glucose restoration, reported compound potential amplitude recovery was about 80% after ketogenic feeding and 40% after standard feeding (seven to eight nerves per group). The diet also altered tissue features and starting output. This comparison provides no evidence of an incremental effect from a D-β-hydroxybutyrate plus creatine pair. Preserve the distinction between long-term adaptation, an acute substrate response and a reserve-loading effect.

**Decision test.** At a comparable first recruitment level compare proximal and distal timing, the full waveform, successful transmission, extracellular potassium recovery, local energy and the absolute second response. If latency distribution explains amplitude loss at maintained throughput, a strategy aimed solely at increasing recruitment loses priority. If transmission fails in a wide time window at equivalent recruitment, distinguish ion recovery from substrate limitation. No changes to delivery positions.

## Replay

Run [scale199.py](scale199.py) with the public S1 cache of [198](plp198.py) and the dossier directory. The threshold is defined on a hypothetical common signal range for each measurement, without forcing a mapping from a fluorescence signal to ATP concentration. [ambiguity199.py](ambiguity199.py) takes the output directory only. No raw signal has been synthesized as observation.

## Next questions

1. What changes in the public oligodendroglial Kir4.1 perturbation proteome when myelin content is taken into account?
2. Do Wwox public cohorts show the same ordering across potassium, glucose, lactate and mitochondrial modules?
3. Is there evidence for rapid potassium handling versus a slower transport adaptation at comparable recruitment?
4. Which combination comparisons remain meaningful if metabolic delivery and ionic recovery fail at different times?
