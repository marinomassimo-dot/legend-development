# PREREG ADV-609 (SCI, 2026-12-09): forebrain arm of question A, stage sets per animal

Written and hashed **before any per-animal stage-set score, OXPHOS score, activity score, class score or random-set
value in HPC, CTX or PFC was computed**. Reference genotype class only; nothing here is medical advice. Discovery
funnel: nothing below is judged against the Foundation lab-contact bar.

## 0. What I had seen before this file (so a prediction is not mistaken for blind)
* ADV-607 section 2A (the fixed predictions, strong counterexample and rejecting observations: **used verbatim**, with
  names mapped: ADV-607 E1 = A2 "two-animal state"; ADV-607 E2 = A1 "genotype effect in the forebrain").
* ADV-303 aggregate numbers (`brainstorm_20261116/adv303_p47t_stage_markers_it_20261128/results/run_log_adv303.txt`,
  GSE215425, median per-gene log2FC of the set, 5 P47T against 5 WT, region by region): MATURE HPC -0.194, CTX -0.460,
  PFC -0.621; **single-library leave-one-out ranges** MATURE HPC [-0.349, -0.068], CTX [-0.526, -0.368], PFC
  [-0.740, -0.462] (so no single library removal flips the sign in any region; the smallest retained fraction of the
  full value is 0.35 HPC, 0.80 CTX, 0.74 PFC); OPC HPC -0.072, CTX -0.087, PFC +0.119; COMMITTED HPC -0.130, CTX -0.233,
  PFC +0.087. These **limit how blind the ratio prediction is for CTX and PFC**; the new parts are the removal of M6 and
  F8 together, the per-animal scores and the activity correlation, the class scores and the matched random sets.
* ADV-608 (cerebellar RNA/protein and one forebrain aside): HPC OXPHOS GSEA call NES 2.08 (q 0.0028), 2.48 without M6 and
  F8; HPC OXPHOS per-animal score group difference +0.057 with P47T at ranks 2, 3, 4, 5 and 8 of 10; CTX and PFC OXPHOS
  GSEA not called (IT12 NES 1.24, 1.20); cerebellar glial composite rho 0.93 to 0.96 with the OXPHOS score. I have not seen
  the HPC per-animal values beyond that sentence, nor any CTX or PFC per-animal value, any forebrain activity score,
  class score or random-set value.

## 1. Unit, species, data
* Unit: the animal (one bulk library each), mouse, 150 to 280 days, GSE215425 processed integer counts (held:
  `files/deepening_downloads/gse215425/GSE215425_processed_data.csv.gz`). Forebrain regions, **5 WT (M3, M2, M1, F5, F4)
  against 5 P47T (M7, M6, F9, F8, F10)** in each of HPC, CTX, PFC (the labels of the ADV-303 run log). Sex partly
  confounded. Transcript, not protein, in the P47T tissue. Removing M6 and F8 together leaves **3 mutants (M7, F9, F10)
  against 5 WT: testable** (the cerebellum could not be).
* Normalisation: IT12's `tmm_factors` and `logcpm` read verbatim from `p47t_reanalysis_it12.py` (lines 42 to 125, as
  ADV-608). Per-animal set score = mean over expressed set genes (mean CPM >= 1 over the region's libraries) of the
  gene's log2CPM centred on the region's 10-library mean. **Group difference = mean(P47T) - mean(WT) of that score,
  animal as unit.** ADV-303's own statistic (median over set genes of the gene's group log2FC, no recomputation of TMM
  on removal) is reproduced as a check (must match the three MATURE values above) and is the statistic of the ratio rule.
* Protein: class markers from **PRIDE PXD001250 (Sharma 2015, mouse), median iBAQ, 3 preparations per class, cultured or
  P8-derived cells of another laboratory, not the P47T animals**; the frozen lists of ADV-608
  (`cerebellar_oxphos_adv608_20261209_sci/marker_sets_adv608.tsv`: share >= 0.6, detected in 2 of 3 preparations, top 60
  by iBAQ, OXPHOS hallmark genes excluded; definitions M-cult and M-CGN decide, acute-P8 descriptive). Two changes
  fixed here: (i) every gene of the ADV-303 OPC, COMMITTED and MATURE sets is **removed from the class lists** for the
  stage-set tests (otherwise the oligodendrocyte class and the mature set share genes: circular); (ii) each list is
  re-filtered to genes expressed in the region; fewer than 15 genes = thin, not used for a decision. The lists were built
  with a cerebellar expression filter, so a forebrain-specific class marker is not represented (stated limit).

## 2. Sets (frozen)
* ADV-303: OPC (Pdgfra, Cspg4, Ptprz1, Cspg5, Vcan), COMMITTED (Gpr17, Neu4, Bcas1, Enpp6, Itpr2, Tcf7l2, Tmem2),
  MATURE (Mbp, Plp1, Mobp, Mog, Mag, Mal, Opalin, Aspa, Ermn, Klk6, Cnp), unchanged.
* OXPHOS = HALLMARK_OXIDATIVE_PHOSPHORYLATION, `mh_msigdb_2023.2.Mm` (expressed genes).
* ACTIVITY (primary) = IT12 `ACTIVITY_IEG` (Fos Fosb Junb Jun Egr1 Egr2 Egr4 Arc Npas4 Nr4a1 Nptx2 Bdnf Dusp1; it contains
  the Nptx2 and Bdnf of ADV-607); sensitivity: Nptx2 and Bdnf alone.
* Glial axis: GLIA3 = mean of the ASTRO, OLIGO and MICRO protein-class scores (as the "glial composite" of ADV-608);
  GLIA2 = mean of ASTRO and MICRO (free of the oligodendrocyte lineage; sensitivity). NEURON class score shown beside.

## 3. Predictions (fixed now) and decision rules
**Ratio** = (ADV-303 median per-gene log2FC of the set with M6 and F8 removed, WT kept) / (the full-set value).

**Q-A, the stage reading (MATURE set; ADV-607 2A verbatim).**
* **A2 (two-animal state)** predicts: ratio < 0.5 in at least 2 of 3 regions, **and** among the five mutants within
  region the per-animal MATURE score falls as the ACTIVITY score rises (Spearman rho <= -0.7 in at least 2 regions;
  n = 5, coarse).
* **A1 (genotype effect)** predicts: ratio >= 0.7 in at least 2 of 3 regions, **and** |rho| < 0.5 in at least 2 regions.
* Anything else: **not resolvable.** Descriptive per animal: how many of the 5 mutants lie below the WT mean in each
  region; ratio for single removals of M6 and of F8; OPC and COMMITTED sets and the OXPHOS set under the same removals.
* **Strong counterexample to A2:** mature-marker transcripts (Mbp, Plp1, Mog type) are long-lived; an acute state of
  two animals at euthanasia cannot lower them in hours, so A2 survives only as a **chronic** burden that the deposit
  does not record (no per-animal seizure record). In addition, the single removals of the ADV-303 table already keep
  74 to 80 percent of the full value in CTX and PFC. **Rejecting observation for A2:** ratio >= 0.7 in at least 2
  regions **and** no correlation with the activity score.
* **Strong counterexample to A1:** a genotype effect of the oligodendrocyte lineage would show in the earlier stage sets
  too (committed, OPC), but OPC and COMMITTED are flat or of mixed sign in the forebrain (ADV-303), and the cerebellum
  of the same animals shows the opposite sign for MATURE: an effect that reverses by region is region-dependent
  biology or a composition/state effect, not a plain property of reduced function. **Rejecting observation for A1:**
  ratio < 0.5 in at least 2 regions (the fall depends on the two animals).
* **OXPHOS, same removals (descriptive; the HPC GSEA call is not re-run, its removal result is carried from ADV-608).**
  A2 predicts the OXPHOS group difference shrinks to under half with M6 and F8 removed; A1 predicts it keeps >= 70
  percent. HPC is expected to be small either way (+0.057 seen).

**Q-B, the glial protein-marker axis (step 3).** For each region and each of the two definitions: Spearman rho of the
per-animal MATURE score with GLIA3 over the 10 libraries (pooled), and after centring both on the genotype mean
(centred); OLS partial-out of GLIA3 from MATURE (residual group difference); survive rule per mutant: the residual has
the same sign as the unadjusted difference **and** is >= 25 percent of it (else "absent"; 5 mutants).
* **"Same glial axis as the cerebellar bars"** iff in at least 2 of 3 regions, in **both** definitions, |rho| pooled
  >= 0.7 and |rho| centred >= 0.5, **and** the residual is absent in at least 4 of 5 mutants.
* **"Not the glial axis"** iff in at least 2 regions neither the tracking nor the partial-out criterion holds
  (and the residual survives in at least 4 of 5 mutants).
* **If the tracking and the partial-out disagree, or the two definitions disagree: "not resolvable"** (ADV-608 rule).
* No sign of the glial composite is predicted in the forebrain; it is recorded. **Strong counterexample to a shared axis:**
  if the glial composite rises in the forebrain mutants while MATURE falls, the fall is not a fall of glial
  composition (the sign flips relative to the cerebellar pairing: both rose there). **Rejecting observation:** |rho|
  centred < 0.5 in both definitions in at least 2 regions with the residual surviving in at least 4 of 5 mutants.
* Collinearity of the three glial scores is reported; as in ADV-608 the astrocyte and microglia classes may not be
  separable.

**Q-C, matched random-set control (step 4).** For MATURE and OXPHOS in each region: 1000 expression-quintile-matched
random sets of the same size (seed 20261209; quintiles of the region's mean log2CPM over expressed genes); statistic =
per-animal-score group difference and the ADV-303 median per-gene log2FC; report the real value's one-sided tail
fraction (towards the observed sign, floor 1/1001) and the fraction of random sets whose two extreme animals are M6
and F8. **A real set whose group difference lies inside the middle 95 percent of random sets of its size is not
distinguishable from a library-wide shift** (stated now as the rule); a smaller tail than 0.05 with M6 and F8 not the
two extremes is evidence against A2.

## 4. What the answer will change (decision, fixed before the run)
* A1 supported in the forebrain: the ADV-303 sign reversal may be cited as a regional property of the hypomorph
  (nominal, 5 against 5), the RP-036 stage line stays with that wording, and question B is assigned next.
* A2 supported: the forebrain half is withdrawn as a regional property; RP-016 pilot must carry per-animal seizure
  burden beside the myelin readout.
* Not resolvable: both readings stay open; the ADV-303 line is quoted with the removal result; B proceeds only for the
  allele-table check.
* If Q-B returns "same glial axis" the glial-axis row (new combination, discovery funnel) gains a second region
  (feasibility of a nuclei or protein-fraction measure UNCONFIRMED, assumptions none held).

## 5. Limits stated in advance
n = 5 against 5 (3 against 5 without M6 and F8), nominal statistics (exact permutation floor 1/252 for 5v5, 1/56 for 3v5);
per-animal scores for a class of 20 to 60 markers sampled from cultured or P8 cells of another laboratory; partialling
out a score that itself differs by genotype over-adjusts (the verdict is "indistinguishable from", not "caused by");
neuron-to-glia ratio shifts are not separated from glial-state shifts in bulk; age unresolved per animal; the activity
score is an RNA surrogate, not seizure burden; abstract depth only (no paper read in this window).
