# Cycle 157 · A higher trafficking ratio can mean different things

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Withdraw priority for PV-specific Arl6ip5 retention from [156](shuttle156.md). Carry forward a possible recycling response. A rise in Rab11a relative to Slc1a1 recurs across preparations, but the same ratio can signal less cargo, more regulator or a change in cell mixture. Restoring one carrier at the expense of another is a plausible adverse outcome.

## 1 · What transfers?

**Same mice.** [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [code](matched157.py) and [full table](matched157.tsv), python matched157.py CACHE AUTHOR_METADATA OUT as in [156](shuttle156.md). Compute each arm mean across exactly the same mice for the two populations. Form regulator-to-cargo ratios in each arm, divide the guide ratio by the mean control ratio, and compare these folds across classes. This order differs from dividing two control-averaged expression folds. Resample eight whole litters with replacement 20,000 times, preserving mouse and class membership. These are exploratory stability ranges.

**Specificity.** With cell state included, PV relative to other inhibitory cells on 33 animals gives Arl6ip5/Slc1a1 0.973 (central resampling range 0.615–1.756), versus Rab11a/Slc1a1 1.401 (1.077–1.749). Against excitatory cells on 43 animals the respective contrasts are 1.090 and 1.343. For Rab11a alone PV versus excitatory is 1.390, whereas versus other inhibitory cells it is 1.180 (0.829–1.626). Omitting the state indicators reduces the ratio contrast against other inhibitory cells to 1.081 (0.857–1.293). A direct cell-type interaction remains provisional.

**Transfer.** [Script](multi157.py), [table](multi157.tsv) and [pinned public inputs](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv). From repository root run python on multi157.py with OUT as argument. Within-library ratios and geometric genotype folds without offset. Coding mouse TPM uses Ensembl release 92, human counts are Salmon gene estimates. NEUR is geometric SYN1, SNAP25, SYT1, MAP2. These are sensitivity denominators and not a correction for neuron abundance.

|Series and libraries control/loss|RAB11A/SLC1A1|RAB11A/NEUR|SLC1A1/NEUR|RAB11A/RAB11B|
|---|---:|---:|---:|---:|
|[Hippocampus Syn 2/3](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681)|1.674|1.033|0.617|1.089|
|[Cortex Syn 4/3](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682)|1.613|1.179|0.731|1.343|
|[Human organoids 2/4](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243)|1.153|1.457|1.265|1.101|

The first ratio stays above one on every single-library omission here and with all mouse transcripts. The last ratio spans one in hippocampus. Same-study regions, cell populations and transcript definitions provide sensitivity, not new biological replications. Human organoids do not reproduce the relative carrier decrease. A broadly shared trafficking or maturation change is a competing explanation.

## 2 · Two substrates

**Competition.** [PMID 25275463](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0109245), Figs 3, 4 and 7. Against 30 µM glutamate, cysteine inhibited uptake with IC50 631 µM in HEK-EAAT3 cells. The reciprocal comparison in oocytes gave roughly 32–43 µM across two pH conditions. Do not divide these estimates to infer selectivity in vivo. At 300 µM cysteine, EAAT3/ASCT1 oocytes released 7.5% of preloaded labelled glutamate over ten minutes. [PMID 9133579](https://pubmed.ncbi.nlm.nih.gov/9133579/), abstract, rat extracellular caudate cysteine averaged 2.3 and 3.3 µM before and during potassium stimulation at coarse temporal resolution. The oocyte result does not establish a cost at those levels.

**Circuit.** [PMID 37435808](https://elifesciences.org/articles/81830), Fig 6H and N–O, reinspection of the same study as [156](shuttle156.md). Transporter blockade reduced D1-to-D1 inhibition more in wild type than knockout. PV-to-D1 had no detectable genotype difference in sensitivity. Preserve a null hypothesis of maintained PV output despite greater antioxidant synthesis.

## 3 · A sign reversal

**Glial control.** [PMID 29500411](https://www.nature.com/articles/s41419-018-0381-8), Figs 3, 4 and 6. Astrocytic JWA deletion lowered baseline nigral GLT-1 RNA by 32%, with protein also lower. Neonatal midbrain astrocyte JWA overexpression increased labelled glutamate uptake 1.81-fold and knockdown reduced it by about half. The assay did not isolate GLT-1. A CREB-linked transcriptional response may override retention measured after cotransfection in [PMID 18167356](https://pmc.ncbi.nlm.nih.gov/articles/PMC4502942/), Table 1. Do not prioritize nonspecific JWA suppression. Separate neuronal surface carrier, glial total abundance and actual removal.

## 4 · Intact compound versus liberated precursor

**Delivery.** [PMID 26572666](https://pmc.ncbi.nlm.nih.gov/articles/PMC4720670/), Figs 2–3 and 6. Mouse EAAC1 loss still allows a GCL-dependent NAC response. CSF parent detection cannot locate deacetylation. [PMID 26052837](https://pubmed.ncbi.nlm.nih.gov/26052837/), abstract, the small labelled increment was measured in erythrocytes. [PMID 22137594](https://pubmed.ncbi.nlm.nih.gov/22137594/), Fig 2C, rat accumbens EPSCs at 0.5 µM were approximately 80% of baseline with NAC and 125% with cysteine. This is the same study as [155](clean155.md). [PMID 43086225](https://pmc.ncbi.nlm.nih.gov/articles/PMC13809659/), Fig 4, adult crossover MRS, ten evaluable, cingulate GSH relative to water differed from placebo while Glx did not show a detectable difference. No direct estimate of extracellular glutamate or PV delivery. Resolve local parent, cysteine and labelled products before interpreting a bypass.

**Next four questions.** Is the Rab11a signal selective relative to other Rab genes and guides? Which data separate increased expression from defective recycling? Could other cargo such as calcium channels alter inhibition more than EAAT3? Could an existing compound probe this without impairing inhibitory recruitment?
