# PREREG ADV-608 (SCI, 2026-12-09): cerebellar OXPHOS, composition or neuron-intrinsic

Written and hashed **before any per-animal OXPHOS score, any class share of an OXPHOS protein or any Pdk/Pdha1/Pdp1
per-animal value was computed**. Reference genotype class only; nothing here is medical advice.

## 0. What I had seen before this file (so a prediction is not mistaken for blind)
* ADV-607 section 2C (the fixed predictions, strong counterexamples and rejecting observations: **used verbatim, not
  revised**) and `gsea_reimpl_it12.tsv` rows for HALLMARK_OXIDATIVE_PHOSPHORYLATION: CB NES 2.85 (q 0.0069, leading edge
  130 of 194), **HPC NES 2.08 (q 0.0025, leading edge 119)**, CTX NES 1.24 (q 0.18), PFC NES 1.20 (q 0.19). The HPC row is
  new to the framing of ADV-607 (which called OXPHOS "the top cerebellar hallmark"): the signal is not cerebellum-only.
* ADV-303 aggregate marker numbers (CB mature set +0.500; +0.304 without WT M3) and the ADV-233 table (CB cholesterol,
  fatty acid and mTORC1 per animal: all three mutants above every wild type).
* I have **not** seen: any per-animal OXPHOS score, any class share of any OXPHOS protein, any per-animal Pdk2,
  Pdha1 or Pdp1 value. Pdk1 CB is stored in `genes_it12.tsv`; I do not open it before the run.

## 1. Dated change of a step (written before running, as the assignment requires)
2026-12-09: the acute "Brain Neurons" group of PXD001250 is **PSA-NCAM+ P8 progenitors, not mature neurons**
(`PREREG_IT44Q05_IT_20261207.md` line 11). Step 2 of the assignment (class markers from protein shares) therefore does
not use the acute neuron group as the neuron class. The neuron class is: cultured cortical neurons (div15) in the
fractionated search; cultured cerebellar granule neurons (`CGNeurons`) in the single-run search. This changes no
prediction, no threshold and no rejecting observation of ADV-607 2C.

## 2. Unit, species, data
* Unit: the animal (one library per animal, bulk cerebellum, mouse, 150 to 280 days, GSE215425 processed integer counts,
  held in `files/deepening_downloads/gse215425/`). **4 wild type (M3, M2, F5, F4) and 3 P47T (M6, F8, F10).** Sex
  partly confounded (WT 2 male 2 female; P47T 1 male 2 female). Transcript, not protein, in the tissue.
* Normalisation: IT12's TMM and log2CPM (`tmm_factors`, `logcpm` copied verbatim); set score = mean over expressed set
  genes (mean CPM >= 1 in the 7 libraries) of the gene's log2CPM centred on its 7-library mean (pattern of
  `per_animal_scores_adv233.py`).
* Protein: PRIDE PXD001250 (Sharma 2015, mouse), MaxQuant `proteinGroups.txt`, iBAQ; the two zips held (sha256 equal to
  `pdk_protein_it50_20261207/SHA256SUMS_IT44Q05.txt`). Replicate unit = one preparation (3 per group).

## 3. Sets (frozen)
* **OXPHOS** = HALLMARK_OXIDATIVE_PHOSPHORYLATION of `mh_msigdb_2023.2.Mm` (the release IT12 used), expressed genes.
  **OXPHOS_LE** = the 130-gene leading edge reproduced by IT12's GSEA code on the 7 libraries (sensitivity only: it is
  selected for the group difference, so its correlations are biased upward).
* **Class markers from protein** (never from RNA). Two independent definitions, from the median iBAQ of the 3
  replicates of each class, a gene counting as detected in a class when iBAQ > 0 in >= 2 of 3 replicates; share of a
  class = median iBAQ of that class over the sum over the four classes:
  * **M-cult** (fractionated search): neuron = cortical neurons div15; astrocyte = Astrocytes; oligodendrocyte = mature
    Oligodendrocytes; microglia = adult microglia.
  * **M-CGN** (single-run search): neuron = CGNeurons; astrocyte = Astrocytes; oligodendrocyte = Oligodendrocytes div04;
    microglia = adult Microglia.
  A class marker set = genes with share >= 0.6 in that class and detected in it, **not** in the OXPHOS hallmark, present
  and expressed in the cerebellar RNA table, the top 60 by median iBAQ in the class; a set with fewer than 15 genes is
  reported as thin and not used for a decision. (Cultured preparations: culture changes mitochondrial protein content;
  this is a stated limit, not a correction.)
* **RNA-side comparators, secondary**: ADV-303 `MATURE` (11 genes: Mbp Plp1 Mobp Mog Mag Mal Opalin Aspa Ermn Klk6
  Cnp) and IT12's NEURON, ASTRO, MICRO, OLIGO sets, shown as "RNA-defined" beside the protein-defined ones; the
  decision uses the protein-defined sets.
* **Activity context**: IT12 `ACTIVITY_IEG` (descriptive only).

## 4. Tests and decision rules (the C1/C2 predictions, copied from ADV-607 2C, with operational definitions added here)
* **T1 tracking.** Spearman rho between the per-animal OXPHOS score and each class score over the 7 libraries ("tracks"
  = rho >= 0.7, as fixed). Because any score that differs by genotype correlates with any other over 7 libraries, I also
  report rho after centring each score on its genotype mean (T1b, df 5); a pooled rho >= 0.7 with a centred rho below
  0.5 is read as **genotype-confounded, not tracking**.
* **T2 partial-out.** For a class score S: OLS OXPHOS ~ S on the 7 libraries, residuals r; for each mutant,
  residual difference = r_mutant minus the mean r of the 4 WT; unadjusted difference = OXPHOS_mutant minus mean WT.
  "Survives" = residual difference > 0 **and** >= 25 percent of that mutant's unadjusted difference; "absent" otherwise.
  Strengthening note only: whether the mutant residual is above every WT residual. Sensitivity: the line fitted on the 4
  WT only. Limit stated in advance: partialling out a marker that is itself changed by the genotype over-adjusts.
* **T3 class share of the leading edge (step 3).** For each of the 130 leading-edge genes detected in the four classes of
  a definition: class with the largest share (argmax) and the median share vector. Comparators: the 64 other OXPHOS
  genes, and all expressed cerebellar-RNA genes detected in the deposit. "Enriched in class X" = the class-X argmax
  fraction of the leading edge >= 1.5 times that of the comparator **and** one-sided Fisher p < 0.05. The class that
  "carries the composition change" is the oligodendrocyte class (ADV-303 CB mature +0.500, ADV-198 +0.288).
* **T4 PDK/PDH (step 4).** Pdk2, Pdha1, Pdp1 per animal (also Pdk1, Pdk3, Pdk4, Pdp2 as context): centred log2CPM,
  mutant-minus-WT-mean per mutant, and the WT within-group SD. **No predicted sign.**
* **T5 leave-one-out (step 6, and A's cerebellar half).** OXPHOS score group difference with each single library
  removed (7 runs); GSEA (IT12 re-implementation, seed 20261031, 2000 gene-label permutations, BH over the hallmarks of
  that region) with each library removed, call = NES > 0 and BH q < 0.05 as ADV-233; whether M6 and F8 are the top two
  OXPHOS scores of the 7; expression-quintile-matched random sets (1000, seed 20261209) giving the fraction in which
  M6 and F8 are the top two and the percentile of the real group difference among random sets of the same size
  (library-wide-shift control, as ADV-233 section 2). Dropping both M6 and F8 leaves one mutant: **not testable**, said.
* **Disposition (fixed).**
  * **C1 supported** iff OXPHOS tracks the neuron class (T1 >= 0.7 and T1b >= 0.5 in at least one of M-cult, M-CGN) and
    does not track the oligodendrocyte class or the ADV-303 mature set (< 0.7), and the residual survives T2 in all
    three mutants after the neuron score, and the leading edge is not OL-enriched.
  * **C2 supported** iff OXPHOS tracks the oligodendrocyte (or another glial) class (>= 0.7 and T1b >= 0.5), and the
    residual is absent in at least two of three mutants after that score, and the leading edge is enriched in the
    class that carries the composition change.
  * **C1 rejected** if it tracks glia (>= 0.7, centred >= 0.5) and the residual vanishes after partialling out; **C2
    rejected** if it tracks neuron class (>= 0.7, centred >= 0.5) with a surviving residual, or the leading edge is not
    enriched in the oligodendrocyte class.
  * If the partial-out (T2) and the protein-class share (T3) disagree, or the two protein definitions disagree, the
    result is **"not resolvable"**, as in ADV-233.
  * Strong counterexamples fixed in ADV-607 2C stand: C1, progressive cerebellar degeneration (PAPER 007 title) would
    lower, not raise, neuron-weighted transcripts; C2, oligodendrocyte-lineage cells are not an OXPHOS-rich class by
    transcript atlases, which T3 tests at protein level. I add one: **cell-type-agnostic state change**, a
    library-wide shift (ADV-233 found it in CTX and PFC) would raise OXPHOS without any class; T5's random-set
    control reports it.
* **Extra, not predicted.** The same OXPHOS score and the same LOO on HPC (NES 2.08), as an observation for the
  forebrain arm that follows; no decision rests on it.

## 5. Limits fixed now
n = 4 against 3; a rank correlation of 0.7 over 7 points is reachable by chance (two-sided exact p about 0.08);
nominal statistics; GSEA gene-label permutation is anti-conservative; cell-type protein shares come from cultured or
P8-derived preparations of another lab; Purkinje neurons are not a class of the deposit; no per-animal age, seizure or
batch record exists; the leading edge has the group difference built in. No dose, regimen, concentration or exposure
figure is written anywhere.
