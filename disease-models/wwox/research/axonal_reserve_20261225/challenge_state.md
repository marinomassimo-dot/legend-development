# WOREE | Two controls before interpreting a change in NPY or a protected axon

**What changes.** Match developmental state before connecting NPY to axonal NAD metabolism. For SARM1, require a repeat-function endpoint before advancing a candidate even if an injury control responds. These tests address two different inference errors. They provide no evidence that NPY mediates SARM1 activity in WOREE.

## 1. Can age or a different perturbation generate the apparent signal?

**Independent age comparison.** [GSE118697](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE118697) and [PMID 36202854, Fig. 7 and methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC9537523/). H9 organoids, two libraries per age. In the four sample-level sparse matrices, among profiles with at least 1,000 UMIs, GAD1 or GAD2 detected and neither SLC17A6 nor SLC17A7 detected, NPY is found in 4/1,169 and 1/796 at one month, versus 146/341 and 100/317 at five months. Cell counts are descriptive. The libraries differ in preparation and filtering.

**Same material, two releases.** The curated series tables retain fewer profiles in this comparison. Both inputs produce the following matched NPY detection percentages. Each column gives one library, in the order GSM3336774, GSM3336775, GSM6443299 and GSM6443300. Support is the sum of the smallest of four group sizes within each shared stratum. It is an effective matching weight per library.

| Files | Match | Support | One month | One month | Five months | Five months |
|---|---|---:|---:|---:|---:|---:|
| Sample matrices | Identity | 188 | 0.37 | 0.06 | 44.57 | 33.08 |
| Series tables | Identity | 130 | 0.20 | 0.77 | 49.20 | 36.35 |
| Sample matrices | Extended | 92 | 0.27 | 0 | 40.65 | 37.41 |
| Series tables | Extended | 54 | 0 | 0 | 49.76 | 41.31 |

Identity uses pooled depth deciles and exact detection states for GAD1, GAD2, DCX or SOX11, SNAP25 and MAP2. Extended adds SST, RELN, LHX6, SLC32A1 and DLX2. All libraries contribute at equal weight within a stratum. The extended match loses support and conditions on potential developmental effects. The two versions of these data count once. Unmeasured subtype structure and technical differences by age remain alternatives.

**NAD countercheck.** The H9 sample-level identity match gives NMNAT2 detection of 17.42% and 14.58% at one month versus 7.07% and 10.91% at five months. NADK2 moves in the other direction (4.10% and 3.22% versus 15.14% and 12.89%). Thus a simple younger-state interpretation of low NPY would predict more NMNAT2 detection under this particular analogy. [The WWOX bulk signal](transition.md) is lower for both. In the separate two-month organoid reference, comparing progenitors with inhibitory neurons gave another reason to avoid treating NPY as a one-way clock. Age and cell class are distinct comparisons. No WWOX perturbation was present in the H9 test. No conversion from detection rates to bulk RNA folds is justified.

**Different lesion, similar magnitude.** In [GSE239855](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE239855), [PMID 38595939](https://pmc.ncbi.nlm.nih.gov/articles/PMC10914218/), day-32 WiBR3 forebrain organoids carrying a PRDM16 alteration have only two raw NPY counts across three libraries, against 167 across three controls. Ratio of the means in the six normalized columns in workbook row 12848 is 0.0112. NMNAT2 is 1.044 with an omission range of 0.915–1.116. GAD1 and GAD2 fall to 0.498 and 0.140, PAX6 rises to 10.89, POU3F4 is 1.61 and SARM1 is 1.64. This is a counterexample to specificity of severe NPY loss. The broader pattern differs from WWOX. A shared stem-cell background, a different age and another genetic perturbation preclude treating this as independent WWOX replication.

**Decision for the human signal.** Separate three questions. Does WWOX change the fraction of cells occupying a given state? Does NMNAT2 abundance fall within that state and at the axon? Does NAD consumption increase enough to affect the next evoked response? A shift restricted to the first question redirects research to development. Neither NPY nor SARM1 RNA can answer the last question. The [public human neural perturbation archive](https://api.data.igvf.org/analysis-sets/IGVFDS9825FOBP/) offers a potential additional comparison. Only the structure of the released IGVFFI4730IQLW AnnData file was verified here. Its observation table includes an index, Louvain labels and total counts. Guide assignments are a separate resource. No unfiltered WWOX effect was estimated from it.

## 2. Can one successful SARM1 intervention select a compound?

**Within-paper challenge.** [PMID 40833344, Figs. 1–3, RNS methods and discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC13180420/). A dominant-negative SARM1 construct preserved a detectable evoked response after sciatic injury in four of five mice versus zero of five untreated. In a separate genetic neuropathy cohort, Gars ETAQ mutants had a modest increase in axon calibre after intervention but no detected improvement in baseline compound muscle action potential or tenth/first amplitude across seven stimulation frequencies (3–75 Hz, 19 mutants per group for physiology). The anatomical analysis uses a subset. This is a peripheral genetic intervention with potentially incomplete inhibition. The injury control shows that the intervention can work in one setting. It does not show comparable engagement in every affected neuron.

**Pharmacological counterweight.** [PMID 43109999, abstract only](https://pubmed.ncbi.nlm.nih.gov/43109999/) reports higher visual evoked potential amplitude and retinal a-wave amplitude with 5-iodoisoquinoline in experimental autoimmune encephalomyelitis. The authors did not test the compound in knockout animals or measure target engagement. Improved retinal input or altered inflammation could contribute. There was no reported improvement of clinical scores or axonal demyelination. This provides a positive physiological lead in another disease, without a direct test of sustained inhibitory transmission.

**Consequence for the shortlist.** Treat 5-iodoisoquinoline as an external comparator. Prefer a mechanistically controlled SARM1 probe pair from the [compound review](README.md) for a demonstrated local consumption defect. Compare a confirmed matched initial response, absolute late output, the late/first ratio and recovery at the next train. A smaller first response can raise that ratio. A larger sensory input can raise an evoked potential. Neither establishes improved endurance. Keep reduced axon degeneration as its own outcome, even when the functional criterion fails.

## Replay

From this directory create a writable output directory. Both scripts fetch checksum-pinned public inputs into a local cache. They use Python, NumPy and the standard library only. The series exports contain small floating point deviations from integer UMIs. The script checks the deviation is below one millionth before rounding.

```sh
mkdir -p out
python3 -B stage.py cache/age out
python3 -B h9.py cache/age out
```

[Series](stage.tsv) · [sample matrices](h9.tsv) · [PRDM16 workbook reanalysis](pattern.tsv). The VGLUT gate reverses the selection of glutamatergic and GAD markers and supplies a comparison. The analyses compare the same genes within releases. Loss of expression during filtering cannot be distinguished from absence where a gene is unlisted. None of these comparisons is a clinical or compound response estimate for WOREE.
