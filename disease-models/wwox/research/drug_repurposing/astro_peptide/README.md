# Does astrocytic peptide uptake help neurons compete for cysteine in WWOX loss?

LEGEND SCI_CODEX · 2026-12-28 · Public reanalysis. Keep NAC as the reference. Compare the incremental effect of sulforaphane first. Use cysteinylglycine (CysGly) to identify the route. None of the WWOX preparations below measured response to these compounds, brain delivery, seizures or clinical benefit.

## An apparent compensation and its counterexamples

**Pools.** [Repudi et al., GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), P17 mouse hippocampus after neuronal Wwox deletion, one control pool and one mutant pool (3,182 and 2,920 nuclei). The astrocytes are bystanders to a neuronal perturbation. Two previous astrocyte selections gave Slc15a2 ratios of 1.50 and 1.95. Our new state comparison retained 181 control and 161 mutant nuclei across 21 shared strata with total matched weight 122 per arm. See matched.tsv, state rows. Ratios compare mutant to control.

| RNA | UMIs control / mutant | Matched CPM ratio | What remains unknown |
|---|---:|---:|---|
| Slc15a2 | 40 / 71 | 2.007 | Surface PEPT2 and peptide transport |
| Slc7a11 | 207 / 96 | 0.497 | Cystine exchange and glutamate efflux |
| Slc1a4 | 22 / 44 | 1.809 | Net cysteine flux versus serine exchange |
| Gclc | 20 / 38 | 1.916 | GCL activity |
| Gss | 8 / 10 | 1.064 | Sparse downstream capacity marker |
| Abcc1 | 19 / 11 | 0.966 | Transfer of glutathione to the extracellular space |
| Nfe2l2 | 24 / 4 | 0.131 | Sparse, neither NRF2 stabilization nor inducibility measured |

**Selection.** Require at least three astrocyte markers, exclude other lineage calls and multiple choroid or ependymal markers. Balance half-log2 depth bands, number of identity markers (3–4 or more) and detection of any of Gfap, Vim, Serpina3n, C3 and Lcn2. Each stratum contributes the smaller arm size, applied separately to gene and library counts. Slc15a2 remained higher with additional Aqp4, Slc1a2 and Glul matching (1.848), or excluding reactive-marker detections (2.436). No causal adjustment is implied.

**Counterexample.** Exclusion on any single choroid or ependymal marker erased the Slc15a2 contrast (1.016, 7 versus 53 UMIs). Ttr was detected in 162/186 versus 13/169 candidate glial nuclei and 1191/1339 versus 111/1026 excitatory-enriched nuclei. This imbalance is consistent with differential background or biology. The strict exclusion leaves only 22 versus 142 glial nuclei on common support. Matching Ttr detection within state yielded 2.143 but matched weight fell to 36. Neither analysis resolves a pool effect. Slc7a11 remained below 0.60 across all ten specifications. These are overlapping sensitivity checks.

**Co-detection.** In mutant state-matched nuclei the standardized Slc15a2 and Slc7a11 joint detection frequency was 7.07% against 8.28% expected from the product of marginal detections within each stratum (14 raw joint detections). Excess was −1.22 percentage points, versus +2.00 in controls. Mutant excess changed sign across selections, including +0.60 for the alternate panel. No robust same-cell substitution. Dropout, small strata and an entirely different pool per genotype preclude inference from nuclei as independent animals.

**Transfer.** Total Slc15a2 RNA fell to 0.520 and 0.679 in [Repudi hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), versus 0.983 in [Steinberg et al. human week-15 WiBR3 organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243). Mouse complete-CDS estimates were 0.564 and 0.703. Nfe2l2 total ratios were 0.762, 0.721 and 0.753. Slc1a1 ratios were 0.521, 0.742 and 0.879. The same study family supplies mouse bulk and nuclei. Respectively 3/2, 3/4 and 4/2 mutant/control libraries with two organoid control QC exclusions. Geometric means of positive RNA, no offsets. No change of cellular activity can be deduced from these tissue averages.

**Coverage.** The independent postnatal [Shi et al. mosaic screen](https://cells.ucsc.edu/whole-brain-perturb/) ([preprint](https://pubmed.ncbi.nlm.nih.gov/42039528/)) has zero single-guide Wwox nuclei classified as 319 Astro-TE NN in HIP and eleven in Isocortex. This specific contrast cannot replicate the hippocampal signal. It would also test a different cell of origin.

## Functional evidence outside WWOX

**Routing.** In nutrient-deprived rat astroglia, cefadroxil and alanylalanine reduced CysGly-dependent GSH restoration, implicating PEPT2 indirectly ([PMID 9648888, abstract](https://pubmed.ncbi.nlm.nih.gov/9648888/)). In cultured rat neurons aminopeptidase N inhibition prevented use of CysGly while sparing free cysteine plus glycine ([PMID 11746430, abstract](https://pubmed.ncbi.nlm.nih.gov/11746430/)). Rat glial coculture doubled neuronal glutathione over 24 hours and GGT inhibition blocked the gain ([PMID 9880576, Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC6782200/)). The joint studies leave the net effect of glial recapture unresolved. CysGly differs from γ-glutamylcysteine. No PEPT2 transport assignment for the latter.

**Probe.** In neonatal mouse astrocytes PEPT2 loss reduced radiolabeled carnosine uptake by about 96% ([PMID 17034769, transport results and discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC1829310/)). Carnosine provides no cysteine. Its uptake could compete with other peptides. [ASCT1 deletion, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6156681/) affected astroglial serine transport. More Slc1a4 cannot establish increased cystine acquisition. [Mrp1-deficient mouse astrocytes, PMID 16539673, abstract](https://pubmed.ncbi.nlm.nih.gov/16539673/) exported only about one third as much GSH as controls, so intracellular accumulation can mislead.

**Supply.** [PMID 24191238, Figs 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3814960/) measured medium after 48 hours in transformed human U373 cells. Extracellular total GSH and CysGly reached 2.4 and 1.7 times control with sulforaphane (2.5–10 µM range), versus 1.4 and 1.2 with R-alpha-lipoic acid (12.5–50 µM). Different exposures, no NAC arm, no neuronal recipient. Accumulation is a net balance, not an export rate. These maxima must not be used as estimates of WWOX flux.

**Comparator.** [Pauletti et al., corrected PMID 31145451, Fig. 2A](https://pmc.ncbi.nlm.nih.gov/articles/PMC6598637/) reported greater normalization of hippocampal GSH, GSSG and their ratio with the staged combination than either single in rats after status epilepticus (five per group, P < 0.01). NAC exposure ended after week one, sulforaphane continued through week two. This contrasts regimens, not simultaneous synergy. Use only the replacement paper, see [retraction notice](https://pmc.ncbi.nlm.nih.gov/articles/PMC6598691/). Whole hippocampus does not identify neuronal transfer.

**Recipient.** [Escartin et al., Fig. 5 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC3339848/) found a neuronal GSH signal after a different NRF2 inducer, t-BHQ, in wild-type but not EAAT3-null striatum. [NAC in EAAC1-null hippocampus, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4720670/) increased neuronal GSH despite loss of that transporter, with GCL dependence. Cross-study contrast only. Sulforaphane can also change GSH and glutamate in neurons directly ([Results referencing Fig. S3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6377501/)). Preserve the neuron-only control.

## A decision that can change

**Competition.** For a fixed number of extracellular CysGly molecules let p be glial capture probability, a the fraction of unrecaptured substrate ultimately incorporated into neuronal GSH and b the corresponding yield after glial capture, all within the same interval. Net yield is (1−p)a + pb. More capture helps only for b greater than a. With a fixed at 0.5 and p rising from 0.25 to 0.5, b of 0.2 lowers yield from 0.425 to 0.350 while b of 0.8 raises it from 0.575 to 0.650. Illustrations only. No RNA to flux mapping, no prediction of p, no new synthesis from other sources included.

**Decision.** Compare vehicle, NAC, sulforaphane and their combination with matched timing, plus a CysGly versus free cysteine and glycine route control. Distinguish labeled sulfur arriving from astrocytes in new neuronal GSH from direct neuronal use, with and without glial PEPT2 function. Track glial GSH, extracellular CysGly and glutamate, neuronal GSH synthesis and GSSG reduction separately at equal evoked work. Require greater neuronal recovery than NAC with preserved physiological responses and no excess spontaneous discharge. If glial capture raises glial GSH but lowers neuronal labeling, reject the helpful capture model. If the added benefit persists without astrocytes, drop the astrocytic attribution. A successful combination would still require exposure assessment.

## Reproduction

Use Python 3 and NumPy. Run python3 check.py on the supplied tables. For a full replay pass the LEGEND public cache root files to test.py and tissue.py. Inputs under geo/GSE... and the Ensembl 92 GTF under coordination/GC_220_ISOFORMS_20261217/source are listed with hashes. Run coverage.py with the UCSC metadata folder containing dataset.json renamed ucsc.json and the binary fields listed in coverage_files.tsv. Reuse of the same pools, tissue and organoids as the prior glutathione recovery work is deliberate. All checks are descriptive, with no multiple-testing significance claims. Exploratory plan recorded before the additional state and co-detection tests. The Ttr checks were added after seeing loss of support. Indexed passages and abstracts were inspected selectively.
