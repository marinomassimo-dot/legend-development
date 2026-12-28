# Cycle 156 · Retention versus recycling at neuronal EAAT3

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Ask whether neuronal transport differs under load even when the RNA for the carrier looks stable. Opposing regulators move together in a mouse screen. Resolve surface availability, cysteine flux per unit surface and inhibitory output before proposing a trafficking partner. This extends [155](clean155.md).

## 1 · A candidate with a built-in rival

**Profiles.** [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [code](shuttle156.py), [six public features](surface156.sha256), [results](shuttle156.tsv). Run python shuttle156.py CACHE AUTHOR_METADATA OUT with [150](identity150.md) inputs. Match within mouse, batch, cell labels, maturation indicators and depth. Average each arm equally across supported mice. Divide guide mean by average of the two comparison means. One-litter omissions measure sensitivity only.

**Contrast.** In 96 cortical PV guide profiles on 44 mice in eight litters Slc1a1 is 0.988, Arl6ip5 1.163 and their regulator-to-carrier contrast 1.177 (omit a litter 1.043–1.280). The annotation and fast-marker intersection gives 1.248 in 56 profiles. Other inhibitory and excitatory profiles give 1.008 and 0.995 on different support. Rab11a is also higher at 1.312 and 1.339 in the two PV definitions. Pick1 switches sign across definitions. Results do not demonstrate specificity or a protein change. [PMID 20357106](https://pmc.ncbi.nlm.nih.gov/articles/PMC3842456/), Rab11Q70L experiment, increased Rab11 activity improved surface targeting, cysteine uptake and GSH in a Huntington model. Expression of a recycling factor does not establish active recycling.

## 2 · Two transporters, one imperfect intervention

**Kinetics.** [PMID 18167356](https://pmc.ncbi.nlm.nih.gov/articles/PMC4502942/), Figs 1 and 4 and Table 1, [mean-parameter replay](kin156.py), [output](kin156.tsv), python kin156.py OUT. In HEK293 cells GTRAP3-18 slowed ER exit. For EAAC1, Vmax fell from 11.41 to 5.393 and apparent Km from 152.4 to 75.21 µM. Evaluating Vmax × S/(Km + S) at 1, 100 and 1000 µM gives 95.1%, 68.1% and 50.7% of control. GLT-1 also changes, to 81.4%, 54.5% and 35.7%. A common upstream perturbation could change two sides of the comparison. The calculated curves have no published joint uncertainty here. They are for glutamate in transfected cells, not for cysteine, pulse clearance, or physiological occupancy. [PMID 11242046](https://pubmed.ncbi.nlm.nih.gov/11242046/), abstract, reported decreased affinity, warning against a universal kinetic mechanism.

**Surface.** [PMID 18096700](https://pmc.ncbi.nlm.nih.gov/articles/PMC2581797/), Figs 5–6, RTN2B increased surface fraction and transport by roughly a quarter but did not overcome GTRAP3-18. Total Rtn2 RNA cannot separate this isoform. [PMID 18799673](https://pmc.ncbi.nlm.nih.gov/articles/PMC6671108/), Figs 5, 6F and 9, an induced GTRAP3-18 setting dissociated surface recruitment from a GSH gain. Cyclodextrin effects complicate attribution.

## 3 · Does more substrate imply more sustained inhibition?

**Inhibition.** [PMID 12151515](https://pmc.ncbi.nlm.nih.gov/articles/PMC2483507/), Figs 3 and 5. Hippocampal knockdown reduced labelled GABA specific activity from 4.03 to 1.65 and miniature current magnitude from 39.4 to 29.8 pA. Glutamine supply and GABA degradation were constrained during tracing. [PMID 37435808](https://pmc.ncbi.nlm.nih.gov/articles/PMC10411972/), Fig 6D–K, a detectable inhibitory difference at only one of four tested striatal connections after Slc1a1 loss. [PMID 38154957](https://pmc.ncbi.nlm.nih.gov/articles/PMC10869154/), Figs 4–6. In hypothalamic neurons glutamate strengthened inhibition with similar reported depression time constants at 20 Hz (123 and 121 ms, six cells) and no detected recovery difference. Knockout validated staining, not this causal assignment. Compare first, last and next-train charge per delivered spike with glutamine available.

## 4 · Exposure without selective action

**Probe.** [PMID 40699683](https://pmc.ncbi.nlm.nih.gov/articles/PMC12025355/), Figs 2–5. Intranasal insulin decreased co-immunoprecipitation of EAAC1 and GTRAP3-18. Both membrane and cytosolic hippocampal EAAC1 increased in mice. A GSH gain was detected in fed animals and not in the smaller fasted group. This is not a formal interaction. [PMID 29257872](https://pmc.ncbi.nlm.nih.gov/articles/PMC5906198/), Figs 1 and 5, separate mouse brain exposure study with concurrent energetic alternatives. [PMID 33568779](https://www.nature.com/articles/s42003-021-01706-0), Fig 5, a microRNA intervention can also affect carrier production directly. Neither comparison isolates release from retention. These are mechanistic controls only.

**Next four questions.** Does the RNA contrast hold on identical mouse support, and across study families? Can cysteine compete with glutamate in the relevant direction? Could a glial clearance change oppose the neuronal gain? What measurements separate precursor bypass from a transporter-mediated gain at attainable exposure?
