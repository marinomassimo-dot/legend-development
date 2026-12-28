# Cycle 150 · Test the cell definition before interpreting the recovery interval

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Lower confidence in a PV-specific compensatory GSR increase. A supply question survives the first challenge better. Before attributing a transient response to a delayed metabolic reset, distinguish return of membrane voltage from recovery of useful transmission. Test whether exposure timing changes the comparison itself.

## 1 · Does the marker choice determine the finding?

**Identity.** [The source preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), PMID 42039528, Fig 1, uses postnatal mosaic perturbation. [Analysis](identity150.py), [table](identity150.tsv). Run python identity150.py CACHE AUTHOR_METADATA OUT with [the same crosswalk](gverify.py) and [input manifests](redoxpanel.md) as before. Independent rerun matched byte for byte. Same biological samples as [149](rdclass.md). Apply the three-arm state matching separately, then weight common cortical source animals equally. The primary annotated contrast reproduces Gclm 0.567 and Gsr 1.928 (PV guide/control fold divided by excitatory guide/control fold). A QC pass and at least 0.8 subclass probability leaves these at 0.566 and 1.918.

**Alternative.** Avoid selecting on Pvalb or the published identity calls. Require Gad1 or Gad2 detection, no Slc17a7, no Sst, and two of Kcnc1, Kcnc2 and Syt2. Compare with Slc17a7 and Camk2a positive, Gad1 and Gad2 undetected profiles. Retain source, batch, depth quintile and state indicators. Among 73 guides in the first group from 36 shared animals, 58 had PV annotations. Gclm 0.562, Gsr 1.026, Gpx1 0.818. Requiring Lhx6 and one fast marker instead yields 49 guides from 27 animals, all PV annotated, Gclm 0.674, Gsr 1.091. The fast markers can themselves respond to perturbation. These are sensitivity analyses with several simultaneous changes. Neither genetic lineage tracing nor matched functional WWOX loss was available.

## 2 · Two definitions of recovery

**Timing.** [PMID 39473491](https://pmc.ncbi.nlm.nih.gov/articles/PMC11519816/), Figs 2A–B and 3B. After potassium-induced spreading depolarization in oxygenated mouse slices, cytosolic reporter oxidation persisted after the extracellular DC shift had resolved in 8 of 13 slices through about 30 minutes. Five recovered to varying degrees. Crucially, in three slices monitored for evoked field responses, both field amplitude and reporter recovered. A voltage lag does not establish a functional lag. ATP was not measured. [PMID 1588935](https://pubmed.ncbi.nlm.nih.gov/1588935/), abstract, also separates postischemic tissue GSH restoration at 4 h from persistent GSSG elevation. Different insult and scale.

## 3 · Does antioxidant support restore inhibition?

**Inhibition.** [PMID 25132466](https://pmc.ncbi.nlm.nih.gov/articles/PMC4418441/), Fig 6D–E. Developmental NAC reduced excessive pyramidal firing in the 500 ms after a five-pulse input in a rat lesion model. [PMID 28819639](https://pmc.ncbi.nlm.nih.gov/articles/PMC5559903/), Figs 4 and 7D. Following early ketamine exposure in mice, later NAC restored spontaneous inhibitory event frequency without a detected amplitude effect (P=0.480). Neither result resolves inhibition per arriving PV spike. Presynaptic recruitment, maturation and excitation remain alternatives. A decrease in total firing alone would be ambiguous.

## 4 · Does the active pair reach the assay together?

**Order.** [PMID 26269198](https://pmc.ncbi.nlm.nih.gov/articles/PMC4673482/), Fig 5. Removing NAC before sulforaphane restored a protective response in macrophages. In a separate [corrected epilepsy study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6598637/), PMID 31145451, Fig 2B, prior sulforaphane followed by NAC improved a mitochondrial polarization readout relative to NAC. The reversal of schedule across models is not a head-to-head order test.

**Measurement.** [PMID 37584212](https://pmc.ncbi.nlm.nih.gov/articles/PMC10472501/), Fig 4. Plasma preparation that blocked thiols yielded about six times the measured sulforaphane. Distinguish free compound, reversible conjugates and the total recoverable amount. Compare the same exposure windows and each single before attributing an incremental neuronal effect to the pair. Keep NAC plus sulforaphane as a research comparison, without a clinical order claim.

**Next four questions.** Which selection step removes the Gsr contrast? Does direct GCL activity track Gclm under demand? Can a change in afferent drive explain apparent inhibitory rescue? Does a sulforaphane conjugate re-enter cells as an active source?
