# Cycle 268 · A cell may normalize its pH while another remains acidified

## Three observables in the same kind of terminal

**Local sign.** [PMID 31964719, Fig. 6G–N](https://pmc.ncbi.nlm.nih.gov/articles/PMC7046337/) measured about +0.01 extracellularly and −0.03 in the presynaptic cytosol at the mouse calyx after a 1 s, 400 Hz burst (9 and 7 recordings respectively). External buffering diminished the extracellular effect. These estimates come from separate reporter configurations and do not locate the signal at every release site.

**Small domain.** [PMID 28159907, Fig. 4f and associated results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6596635/) isolated an ASIC1a-sensitive current capable of driving spikes with competing synaptic receptors blocked. The authors did not find a corresponding loss of ordinary spike fidelity under the tested conditions. [PMID 34774503, Fig. 3A–B](https://pmc.ncbi.nlm.nih.gov/articles/PMC8715252/) is a Drosophila junction simulation in which a proton transient at exocytosis can disappear within 50 microseconds with both buffer systems enabled. A transient acid domain could escape spatial or temporal averaging. Its actual size at the calyx remains unknown.

**Other direction.** [PMID 28254883, abstract](https://pubmed.ncbi.nlm.nih.gov/28254883/) reports reversible extracellular acidification near active synapses of persistently hyperactive cortical cultures and points to Na/H exchange. Neither the calyx nor the cortical interstitial pH trace alone represents all of these conditions.

## Two cell clocks in hippocampal slices

**Separate clocks.** [PMID 27358457, Fig. 5A–F and Results on kinetics](https://pmc.ncbi.nlm.nih.gov/articles/PMC5026294/) studied rat organotypic slices. In two induced seizure-like settings the astrocyte became alkaline and the pyramidal neuron became acidic. Using reported units of event duration since onset gives the following comparison. The simultaneous example in B differs from the sequential comparisons in C and D and from the population summaries. Use the legend for E (peak) and F (return) despite the return paragraph referring to E.

| Induction | Astrocyte peak | Neuron peak | Astrocyte return | Neuron return |
|---|---:|---:|---:|---:|
| Zero Mg | 0.713 (25) | 1.345 (30) | 1.388 (25) | 3.690 (21) |
| Zero Cl | 0.624 (63) | 1.114 (85) | 1.361 (62) | 3.115 (39) |

**Denominator sensitivity.** Suppose every return series is a subset of its peak observations and times are nonnegative. Setting every unavailable neuronal time to zero leaves a mean of at least 2.583 against 1.388 in zero Mg. In zero Cl it leaves 1.429. Here a single unavailable astrocyte return greater than 5.660 event lengths would be sufficient to reverse the mean in that extreme case. The threshold rises by 34.09 for every unit of average unavailable neuronal time. An independent reader using the Blind Reviewer method with labels and prior verdict withheld reached the same conditional bounds. The source does not establish nesting or censoring. Never infer that all unavailable observations recovered slowly.

**Fraction after two durations.** One can ask a more resistant question. With time zero at onset, how many records could still be short of baseline one event length after the end? For reported units of equal weight, empirical variance is (n−1) SEM². Apply the one-sided moment bound v/(v + distance²) to the less likely side of two durations, padding each printed mean and SEM by half the last digit against separation. Assign every missing neuron an early return and every missing astrocyte a late one. In zero Mg at least 16/30 neuron records versus at most 6/25 astrocyte records return beyond two durations. In zero Cl the corresponding bounds are at least 25/85 versus at most 13/63. These are inequalities on the reported moments conditional on nesting and simple SEM calculations, without patient, population or independent-animal inference. Different event lengths, selective recording, recurrence and clustering could change the absolute-time conclusion. Two durations is an exploratory cut. See [return268.tsv](return268.tsv) for other choices.

**Opposite trajectory.** [PMID 3972923, abstract](https://pubmed.ncbi.nlm.nih.gov/3972923/) estimates intracellular pH from tissue CO₂ after prolonged induced seizures. It reports an intracellular overshoot with ongoing extracellular acidity. The pooled signal cannot resolve neuronal versus astrocytic recovery. Keep the alternative of rapid proton export.

## Which signal limits subsequent responses?

**Adenosine component.** Extend [246](split246.md) and [259](origin259.md) within [PMID 19625534, Fig. 5 and sensor methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC2746788/). In bursting rat CA3, an imposed weak-acid challenge increased extracellular adenosine by 0.41 µM in four recordings. Bursting stopped in five of six slices without A1 blockade. With DPCPX there was still a reported 53.5% rate decrease in seven slices but no complete cessation. Blockade altered baseline. The paired sensor barrels account for downstream purines. Concentration alone cannot show release rather than slower clearance. CA1 disinhibition changed the magnitude of the intracellular acid challenge itself. ATP was not matched, astrocyte origin was not established and residual A1-independent inhibition matters.

**Glial coupling.** [PMID 33478985, Fig. 1C–D, 2D–E, 3 and 4B](https://pmc.ncbi.nlm.nih.gov/articles/PMC8018766/) measured slower half-decay of a glutamate-elicited extracellular potassium transient in mouse slices previously exposed to epileptiform activity (9 controls and 6 post-event). Astrocyte alkalinization and reduced dye sharing accompanied the challenge. S0859 attenuated the alkalinization, improved transfer at 50–70 µm and attenuated a later high-frequency response enhancement in a separate protocol. This does not isolate a particular connexin or prove that raising coupling suppresses useful weak inputs.

**Transport confound.** Slice S0859 was 50 µM. [PMID 26027796, abstract](https://pubmed.ncbi.nlm.nih.gov/26027796/) reports NBCe1 IC50 9 µM and MCT1/2/4 IC50 4–10 µM in oocytes, with partial inhibition of mouse astrocyte lactate transport at 50 µM. A response to this compound cannot separate bicarbonate transport from changes in lactate or pyruvate flux.

**Decision.** Separate the interval of glial alkalinization, electrical recovery and later neuronal acidification. Check the recipient neuron during that last interval for sodium loading, extracellular adenosine and return of the weak response at fixed first work. Intracellular acid in the receiver could rise while an astrocyte has already recovered. Keep monocarboxylate combinations conditional on transport and preserved weak response. These observations imply no therapeutic sequence.

Targeted public methods, figures through captions and results, and indicated abstracts only. Run `python3 return268.py OUT` for arithmetic and sensitivity. No trial of a combination or direct WWOX measurement here.

## Next four

1. Does a separate neuronal Na/H exchange route plausibly carry protons into extracellular space during recovery?
2. Do Wwox models show a reproducible change in that route within the relevant cellular populations?
3. Can restoring intracellular pH exchange an acid problem for a sodium or calcium problem?
4. Which substrate or redox pairing can separate proton-coupled supply from intracellular reserve?
