# Cycle 152 · Account for sparse counts and distinguish precursor supply from enzyme rescue

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** A subset is contributing disproportionate Gsr signal. Whether that subset is biologically distinct depends on how common animals were selected. Before treating a free cysteine gain as evidence that neuronal synthesis is restored, require incorporation into new glutathione and separate rapid surface effects on channels.

## 1 · What is actually excluded?

**Partition.** [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [script](count152.py), [table](count152.tsv). Run python count152.py CACHE AUTHOR_METADATA OUT as in [151](swap151.md). Replay matched. Freeze weights in the original PV annotation after restricting to the 29 shared animals. Partition each arm by fast-marker membership without reweighting the retained cells. Of 79 Wwox-guide profiles, 24 fail the alternative rule. These represent 23.1% of weight yet 34.3% of the Gsr mean (27 UMIs, 16 profiles across six litters). The largest excluded profile accounts for 7.1% of the whole guide mean. Several profiles contribute.

**Conditioning.** The 55 retained profiles account for 76.9% of guide weight versus 52.6% and 54.0% in the controls. Requiring overlap in selected animals can preferentially retain rare target cells meeting the rule. Gpx1 among the 55 profiles is supported by just nine UMIs in seven profiles. No inferred increase in the abundance of fast interneurons. Assess selection by resampling labels before imposing the rule.

## 2 · Neighbor supply

**Processing.** [PMID 9880576](https://pmc.ncbi.nlm.nih.gov/articles/PMC6782200/), Fig 7 and Table 2, four rat coculture experiments. Under acivicin, mean total glutathione in medium increased from approximately 4.83 to 11.38 nmol per 2 mL while the neuronal amount fell from 7.85 to 4.33 nmol per well. [PMID 11746430](https://pubmed.ncbi.nlm.nih.gov/11746430/), abstract. Antibody interference with aminopeptidase N suppressed utilization of cysteinylglycine but spared use of free cysteine plus glycine. Extracellular processing is plausible. Neither test quantifies intact astrocyte-to-neuron transfer.

**Alternatives.** [PMID 21490221](https://pmc.ncbi.nlm.nih.gov/articles/PMC6622811/), Fig 1g. No detected hippocampal GSH effect of xCT deletion. [PMID 36862034](https://pmc.ncbi.nlm.nih.gov/articles/PMC10152234/), Fig 2F–H. Brain derived less than 3% of measured cysteine from labeled serine in a four-hour mouse comparison. These observations leave other uptake routes, longer windows and cell-specific demand open.

## 3 · Redox modulation before replenishment

**Current.** [PMID 35079122](https://pmc.ncbi.nlm.nih.gov/articles/PMC9126813/), Figs 1 and 3. Adult Gclm-null reticular thalamic neurons needed a more negative starting voltage for repeated bursts than controls (−82.5 versus −69.2 mV). In younger challenged animals, extracellular GSH rapidly enhanced T-current. Prior NAC increased current without establishing a difference in burst threshold in that younger comparison. Never combine these age groups into a rescue estimate. A rapid electrical change can precede proof of synthesis. Same source as cycle 125.

## 4 · Brain signal and blood signal

**Brain.** [PMID 29888232](https://pmc.ncbi.nlm.nih.gov/articles/PMC5981770/), Fig 2, Methods. In an uncontrolled study of nine healthy adults, water-referenced hippocampal GSH was estimated at 1.11 then 1.38 mM after a week of a standardized broccoli sprout preparation. Exact usable hippocampal pairs uncertain. Nominal P=0.041 would yield 0.123 with a simple three-region Bonferroni sensitivity. This is not a controlled neuronal target-engagement result.

**Peripheral.** [PMID 34034808](https://pmc.ncbi.nlm.nih.gov/articles/PMC8146218/), Table 6. In 22 children receiving a different preparation and 23 on placebo, treated plasma free and total GSH did not show a significant rise over 15 weeks. Ratios fell within the treated group. Separate within-arm tests do not demonstrate a treatment interaction. Different disease, tissue and preparation. Retain the delivery uncertainty without assuming oral failure.

**Next four questions.** How much marker enrichment follows from sample eligibility alone? Which cysteine routes remain after xCT loss? Does a redox-sensitive channel change without glutathione replacement? Can the apparent brain signal survive a controlled comparison with reliable reference measures?
