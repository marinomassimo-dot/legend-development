# Cycle 192 · Two Kv3.1 tails and a constraint on cell mixture

**Decision.** Prioritize the state of the Kv3.1 tail in age- and cell-matched cortex. Reduce the weight given to a joint Acan and Sptb decrease. There is no new reason to prioritize a Kv3 modulator with fuel over either constituent. All comparisons are exploratory, including marker selection. Public evidence only. Targeted results and legends, no complete-read claim.

## 1 · What is actually changing?

**Tail identity.** [PMID 34180393, Fig. 6H–I](https://pmc.ncbi.nlm.nih.gov/articles/PMC8257253/) maps an AnkR-binding sequence in the long Kv3.1b tail. In [Ensembl mouse 92](https://ftp.ensembl.org/pub/release-92/gtf/mus_musculus/) the **shorter** Kcnc1 cDNA (3,156 nt, ENSMUST00000160433) encodes the **longer** 585-aa protein with EDCPHI starting at position 517 in our one-based translation and Ser503. The 7,760-nt ENSMUST00000025202 encodes 511 aa without either feature. [Audit](tails192.tsv). This maps sequence capability. Membrane occupancy, modification and binding in Wwox cells remain unknown.

**Regional signal.** In [P17 cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) the mean within-library TPM share of the long protein path decreases from 48.05% to 41.85% under neuronal Wwox loss. In [P17 hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) the corresponding change is larger. The same direction in four contrasts from one study is worth pursuing. The effective-length approximation to relative fragment mass changes the magnitudes. Neither estimator resolves altered terminal processing, RNA stability or cellular origin.

| Region and model | Libraries control/loss | Long share difference, percentage points | Omit any library | Absolute allocations at least as large | Fragment proxy difference |
|---|---:|---:|---:|---:|---:|
| Cortex S | 4/3 | −6.20 | −7.73 to −4.55 | 3/35 | −4.53 |
| Hippocampus S | 2/3 | −14.07 | −19.92 to −8.22 | 1/10 | −8.80 |
| Hippocampus N | 2/2 | −18.38 | −21.07 to −15.69 | 2/6 | −12.05 |
| Hippocampus global | 3/2 | −11.72 | −13.85 to −9.59 | 1/10 | −8.60 |

[Reanalysis](ksplice192.tsv). Label allocations assume exchangeability and do not account for selection. Developmental changes in rat cerebellum in [PMID 9526005, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6792597/) make delayed maturation an important rival.

## 2 · Could a cell mixture explain it?

**Two-source constraint.** Suppose that the PV contribution scales precisely like normalized Pvalb RNA (fold t) and every other source stays constant. A path with overall fold r must have had a control PV contribution (1−r)/(1−t) between zero and one. For a control share x of total Kcnc1 from PV, the share after loss is tx/(1−x+tx). Even with mutually exclusive tails the absolute long-share change cannot exceed |1−√t|/(1+√t). Joint fits to both absolute normalized paths are more demanding. This tests one restrictive model. Pvalb reflects cell state and maturation as well as abundance.

**Cortex.** [Recomputed mixtures](mixture192.tsv) give cortex S Pvalb folds of 0.809, 0.651 and 0.736 under a refitted positive coding-gene median, a synaptic reference and an inhibitory reference respectively. Long-path folds 0.651, 0.516 and 0.594 would require 182.5%, 138.7% and 154.2% PV contributions. None of the 21 single-omission/reference combinations fits both paths using arithmetic means. More source classes, state-dependent Pvalb, regional changes or quantification bias remain viable.

**Hippocampus.** All three full S contrasts fit under both arithmetic and geometric aggregation. Arithmetic fits require 98.5%, 71.2% or 74.9% of the PV-derived Kcnc1 pool to have the long tail versus about 14% elsewhere. Feasibility persists in 2/5, 5/5 and 4/5 respective omissions. The N comparison fails the model and only the synaptic reference fits the full arithmetic global comparison. These are possible contributions under stipulated constraints. No cell fraction is measured.

**Independent junctions.** [Adult single-cell cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE115746) and [visual cortex RiboTag](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE77243) give different support to the two b-linked junctions. In VISp PV cells there are 654 and 1,079 reads versus 22,381 at the common junction. Within mice having at least ten common reads per class, PV exceeds SST in 20/53 and 32/53 comparisons, respectively. ALM gives 15/36 and 17/36. RiboTag PV gives 0.435 and 0.333 relative to common versus 0.379 and 0.246 for SST. Even the ordering of the two indices switches across preparations. [Counts](junction192.tsv) and [paired mice](within192.tsv). A junction ratio here is a read-support index with platform and positional biases. Neither resource identifies the P17 Wwox source.

## 3 · Does the scaffold result generalize?

**Expanded support.** In the [postnatal mouse mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb) from [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), removing the requirement that a PV mouse also support SST comparisons expands PV coverage from 48 to 98 targeted nuclei, 45 mice and eight litters. Wwox is 0.775, Acan 0.993 (omit a litter 0.891–1.061), Sptb 0.924 (0.868–0.961), Ank1 1.006 and Kcnc1 0.998 relative to the equally weighted non-target and safe controls. [Litter sensitivity](litters192.tsv). In [696 related specifications](breadth192.tsv), 64–99 PV nuclei, Acan is lower in 636 and Sptb in 695. Wwox is lower throughout PV and in only 297/696 SST fits. Uncertain perturbation in SST and different capture contexts prevent a selective vulnerability inference.

**Pair calibration.** Across 1,945 other perturbations, 1,022 Acan and 410 Sptb point estimates are at least as low. For each of 1,946 perturbations compare with each control separately in 20,000 conditional reallocations, preserving the other arm (77,840,000 nominal draws). The larger of the two plus-one lower tails for Wwox itself is 0.0207. The joint Acan and Sptb lower rectangle gives 0.1598 and the geometric mean gives 0.3804. Allow any pair among eight scaffold/marker genes to match that geometric mean and the tail rises to 0.8546. The joint rectangle is at least this extreme for 832/1,945 other perturbations or 482/1,111 with both mouse and cell counts within 25%. This weakens specificity. It is a conditional sensitivity to exchangeability and post-selection, with overlapping controls and dependent draws. It is not a family-wise probability of an in vivo phenotype. [Point estimates](target192.tsv) · [target draws](resampling192.tsv) · [reference distributions](calibrated192.tsv).

## 4 · What could preserve function despite a changed tail?

**Scaffold counterexamples.** [PMID 39837996, Figs. 2, 3 and 4B](https://pmc.ncbi.nlm.nih.gov/articles/PMC12185343/) reports PV/WFA overlap falling from 57.2% to 0.4% after constitutive PV-directed Acan loss, without a detected change in firing in the sampled visual cortical cells. The adult intervention has different support. [PMID 32425157, Fig. 2 supplement 1](https://elifesciences.org/articles/56629/figures) reports preservation of tested initial-segment markers in cortical PV cells following neural Sptb deletion. That segment does not settle perisomatic channel retention. Separate developmental compensation, extracellular nets and membrane scaffolding.

**Opposite regulation.** [PMID 12598601, Figs. 3–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC6742259/) reports a 32.4% reduction of Kv3.1b current after PKC activation versus about 2.3% in Kv3.1a in a heterologous system. Removing the b-like tail could reduce anchoring and also reduce sensitivity to this inhibitory modification. [PMID 38514618, Fig. 3, S7 and Methods](https://www.nature.com/articles/s41467-024-46813-8) resolves binding for related modulators in Kv3.1a. This provides no AUT00206 isoform comparison or free brain exposure. Hold all three AUT00206 combinations. Prefer measuring surface distribution, phosphorylation and current per membrane channel alongside late inhibitory output and early responsiveness. If channel reserve is preserved, redirect attention to recruitment and energy supply under matched work.

### Public replay

Use [ksplice192.py](ksplice192.py) and [mixture192.py](mixture192.py) with the [pinned cache](ig1.sha256) and output directory. Synaptic and inhibitory references are geometric means of Syn1, Snap25, Map2 and Syt1, and of Gad1, Gad2 and Slc32a1, respectively. Use [junction192.py](junction192.py) with the cache of [183](cell183.py), output directory and cache of [182](visual182.py), in that order. The common and two longer path introns are mm10 chr7 46398248–46427345, 46428280–46435157 and 46435347–46437271 inclusive. From the repository root run [breadth192.py](breadth192.py) and [null192.py](null192.py) with the UCSC cache, output directory and clean scratch directory. The latter uses deterministic seeds per target and comparator. Reuse [cycle 191](scaffold191.md) inputs and [cycle 187](stand187.py) support rules. Technical sensitivity varies three depth resolutions and subsets of up to three of eleven controls. Estimates are exploratory reuses of source families, with no protein, drug or Wwox physiology observations added.

## Four questions for the next cycle

1. Do the two b-path junctions track a common developmental trajectory in cortex?
2. Can normal maturation explain the joint directions of Kcnc1, Grin1, Nptn and inhibitory synapse events?
3. Is the apparent developmental signal reproduced during acute circuit activity?
4. Which functional change could separate phosphorylation compensation from impaired Kv3 reserve, and does it change the value of a metabolic partner?
