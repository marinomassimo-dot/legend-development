# Cycle 148 · The PV peroxide signal survives omissions but remains exploratory

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Prioritize a compartment-resolved GPX1 measurement over a selenium inference. The RNA comparison survives omission of each guide and litter, yet uncertainty over the exploratory family and the absence of an enzyme readout prevent promotion of a compound pair.

## 1 · Does the pattern exceed the background?

**Shuffle.** [Mouse guide preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), PMID 42039528. Same public screen as [147](redoxpanel.md). Run python rdnull.py CACHE OUT with the same UCSC cache. [Script](rdnull.py), [table](rdnull.tsv), verified identical replay. Reuse 96 PV profiles from 44 source animals and 77 hippocampal excitatory profiles from 33, eight litters each. Within source, batch, group, subclass, depth quintile and state indicators, randomly reallocate the three labels preserving arm counts 4,999 times. Compare absolute log2 ratios with one added to numerator and denominator of the tail estimate. Assume conditional exchangeability only for this diagnostic. Use the arithmetic mean of the two depth-normalized control arms before forming ratios. This gives Gsr/Gss 1.647 versus 1.645 using the mean of ratios. Two zero guide counts for Slc7a11 across the two populations are uninterpretable. Retain each invalid test as 1 in the 44-comparison Holm family.

**Stability.** PV Gpx1 0.487 against non-target and 0.579 against safe, 0.529 combined. Omitting each litter on fixed overlap gives 0.416–0.608. Conditional tail 0.0032, Holm 0.1408. Nnt 0.753 (0.702–0.837), tail 0.0082, adjusted 0.3444. Wwox 0.781, adjusted 0.3182. No adjusted result below 0.05. Hippocampal Gpx1 1.574, raw tail 0.1796. Region and class vary jointly. The post hoc family cannot correct for all prior exploration or estimate biological replication.

## 2 · Function

**Function.** [PMID 10759548](https://pmc.ncbi.nlm.nih.gov/articles/PMC18245/), Fig 2A–B. Following hypoxia, CA1 EPSP slope returned to 98%, 65% and 38% in homozygous and hemizygous GPX1 overexpression and control groups. This excitatory response after injury leaves PV inhibition open. [PMID 19890015](https://pmc.ncbi.nlm.nih.gov/articles/PMC2830140/), Fig 5C–F, concerns a distinct peroxidase, GPX4. PV marker density cannot assign the GPX1 mechanism.

## 3 · Reducing equivalents

**Compartments.** [PMID 24722990](https://pmc.ncbi.nlm.nih.gov/articles/PMC4140916/), Figs 3–5. Lower NNT activity in N27 cells reduced peroxide removal, with multiple antioxidant systems involved. [PMID 32786310](https://pmc.ncbi.nlm.nih.gov/articles/PMC7526680/), Fig 4A–C. In the same hippocampal neurons challenged with glutamate, relative mitochondrial sensor oxidation rose 25% while cytosolic oxidation fell 11% (41 cells, four experiments). Sensor oxidation is not a direct measure of NADPH flux. A common whole-cell reset time could miss opposing trajectories.

## 4 · Partner choice

**Chemistry.** [PMID 22594686](https://pmc.ncbi.nlm.nih.gov/articles/PMC3508724/), Figs 3–4. In transformed mouse cell lines, NAC preceding selenite left less than 10% viability relative to corresponding NAC controls. The tracer chemistry used GSH. The model and concentrations limit transfer. [PMID 20541518](https://pmc.ncbi.nlm.nih.gov/articles/PMC2992988/), Fig 2A, raises a different question about NAC reducing sulforaphane uptake. Check speciation, active exposure and viability separately. Neither study establishes a neuronal interaction in WOREE.

**Next four questions.** Does Gpx1 separate PV from excitatory cells in common cortex? Does Nnt follow? Can inhibition be preserved without improving excitation? What evidence would switch the choice between antioxidant substrate and enzyme support?
