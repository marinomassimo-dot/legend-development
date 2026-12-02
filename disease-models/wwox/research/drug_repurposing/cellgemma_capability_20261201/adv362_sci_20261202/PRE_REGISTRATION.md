# ADV-362 / RP-056 P2: overlap of held WWOX-deficiency signatures with the CellGemma mean-shift axes. PRE-REGISTRATION

SCI (session ca07d999), 2026-12-02. Written and committed BEFORE any overlap value was computed. What was seen before writing:
the HTTP status, size and sha256 of the 13 shipped files and their structure (a JSON object `gene symbol -> float`; HepG2 18,238 genes with
exact zeros for genes absent from that dataset; L1000 11,923 genes), plus ADV's descriptive top-14 genes per tail (ASSESSMENT section 4.3).
Nothing here is WWOX evidence and nothing is medical advice. A knockout contrast is not a rescue signature. No dose or regimen figure appears.

## 0. Inputs and labels

- Shift files: `google/cellgemma-e4b`, `decoders/<name>/mean_delta_global.json`, 13 names, fetched 2026-12-02 02:34Z, one plain request each
  (generic client name), all HTTP 200, 7.4 MB in total, no weights. Copies kept outside git, mode 700, in the job directory; sha256 in
  `RESULT.md`. They are the vendor's files: a hypothesis source, imported as an axis only, never as a score or verdict.
- Organoid signatures (GSE156243; PMID 34268881; **human hESC line WiBR3** cerebral organoids at 15 weeks, bulk, 4 KO against 2 WT libraries; the
  assignment and ADV's assessment say "iPSC": the soft file says hESCs, to be reported as a small correction): held query sets
  `gse156243/derived/query_sets.json`: S1 (padj <= 0.01; 517 up and 317 down symbols), S2 (padj <= 0.05; 1,067 / 821), S3 (S1 with the declared
  marker modules removed; 505 / 313), S0 (random control, held, 517 / 317). The replicate unit is the library, 4 v 2, clone and batch
  unrecoverable. The lists are a nominal-p cut, not FDR-controlled (held independent recomputation).
- Mouse signatures (GSE158682 cortex, GSE158681 hippocampus; mouse P17 bulk Salmon TPM, deletion contrasts C_S 3 KO v 4 ctrl, H_S 3 v 2, H_N 2 v 2,
  H_null 2 v 3, plus the control-versus-control contrasts CC_SW, CC_NW, CC_SN as a background): the held reading is a gene-set result
  (`mouse_wwox_p17_it6_p4_20261029`). Whole-transcriptome log2 vectors here are **my own computation, not a held result**, labelled as such.
- Human symbols: uppercase; mouse to human by the held P4 rule (Ensembl 92 symbol, uppercase match, ambiguous or absent excluded).

## 1. Hypotheses fixed before values

- **H1.** The held organoid KO signature loads strongly on the shared proliferation/stress axes (HepG2, K562, and by extension L1000, Tahoe),
  which would give the documented anti-proliferative confound of signature reversal (A51; IT7 and OREVID nulls; held local level 5 result: P4 R-squared
  0.47, PC1 of compound signatures) a quantified explanation.
- **H2.** It does not, and the confound lies elsewhere (general transcriptional magnitude, content/coverage, the KO-library heterogeneity K1/K2 axis).
- **Two explanations of any loading (both stated, this test cannot separate them):** E1 shared proliferation/arrest/stress response of the axis;
  E2 the KO and WT organoids differ in maturation (held covariate; differentiation lowers cell-cycle genes), which a proliferation-arrest axis
  would also read. Predicted observable that would split them is not available from this zero-inference step; the held maturation calibration is the
  existing handle, and S3 plus the tail-removal sensitivity below only reduce, never separate.
- **Strong counterexample.** The axes come from cancer lines (and hESC, PBMC): a loading measures overlap with a proliferation/stress axis and says
  nothing about neurons. A null result does not show neuronal safety of anything; a positive one does not show the axis is the cause of any reversal null.

## 2. Measures (own choice, stated before values)

For decoder D with shift d (gene -> delta): universe U_D = genes with d != 0 exactly and present in the organoid universe (held proxy: total count >= 10;
19,694 genes). Percentile p(g) = midrank of d(g) among U_D, divided by |U_D| (ties by midrank).
- **T (two-arm, lists).** T = mean p over the signature's up genes in U_D minus mean p over its down genes in U_D. Range -1..1; T > 0 means the KO-up genes sit at
  the upward end of the shift. Evaluable only when each arm has >= 50 genes in U_D (else "not evaluable", with coverage).
- **W (one-arm, comparator and sanity sets).** W = mean p over the set minus 0.5.
- **Nulls (10,000 draws each, seed 20261202).** (A) label shuffle: up and down labels permuted among the listed genes that are in U_D, sizes kept (content
  preserved). (B) matched random sets: each listed gene replaced by a random gene of U_D in the same decile of mean organoid CPM (six libraries), arms
  disjoint, listed genes excluded. Report z against each null and the two-sided empirical p; a "beyond both nulls" call needs p < 0.01 in both.
- **Effect-size floor.** |T| >= 0.10 (about 3 null SD for 517/317 genes) to call a loading, |T| >= 0.20 strong.
- **Primary decoders (declared, ADV's four):** hepg2, k562, tahoe, l1000. The other nine are reported descriptively with no decision attached.
- **Comparator pre-stated:** the four transcriptional Wnt readouts (AXIN2, LEF1, NKD1, APCDD1; held 4 of 4 up) as a one-arm set, and the nine-gene declared Wnt module
  (marker_sets_declared.tsv). Prediction: both inside the matched null [2.5, 97.5] in at least 3 of the 4 primary decoders.
- **Sanity controls (pipeline, not hypotheses):** the declared cell-cycle module (MKI67, TOP2A, PCNA, CCNB1, CDK1, MCM2) must sit at the lower end of the HepG2 shift
  (W < 0, below the matched 2.5th percentile) if my reading of the axis orientation agrees with ADV's top-14; if not, stop and verify before anything else.
- **Tail-removal sensitivity:** repeat T for S1 after removing the top 2 percent of U_D by |d| (the core of the axis). Loading that persists is broad; loading that vanishes
  rests on a core of genes.
- **Whole-vector measure (secondary, organoid and mouse):** Spearman rho between the signature's log2 fold change (own computation, 0.5 pseudocount on mean CPM or
  TPM, genes expressed in the contrast) and d over U_D. Null: exact permutation of the library labels (15 splits for 4 v 2 organoid; 35 cortex; 10 H_S;
  6 H_N; 10 H_null) and the control-versus-control contrasts as background. With so few splits the smallest attainable p is coarse and is reported as such.

## 3. Predictions (fixed now)

- **P1 (H1).** For S1 in at least 2 of the 4 primary decoders, |T| >= 0.10 and beyond both nulls (p < 0.01); same sign in S2 and S3.
- **P2 (H2).** |T| < 0.10 or inside a null in at least 3 of the 4. Anything between is MIXED and carries no stronger label than UNVALIDATED HYPOTHESIS.
- **P3.** S0 (held random control) inside both nulls in all primary decoders. If not, the pipeline is picking up expression content and every other number is void.
- **P4 (comparator).** Wnt comparator inside the matched null in at least 3 of 4 primary decoders.
- **P5 (sign, my prior, not required).** The strongest loading is on the HepG2 axis, with KO-down genes aligned with proliferation-arrest-down genes (T < 0); if the sign is the opposite
  it is reported as such and E2 is considered first.
- **P6 (mouse).** P17 postmitotic bulk loads less than the organoid on the HepG2 axis (smaller |rho| in C_S and H_S than in the organoid whole-vector rho); control-versus-control
  contrasts are not zero (the held background burden), so a mouse deletion contrast counts only if it exceeds them.
- **P7 (reversal side, conditional).** Step R1 runs only if P1 holds. Measure: for the 233 held S1 survivor rows (`gse156243/derived/lincs_it3_S1_survivors.tsv`, first signature of each) and
  2,000 random compound signatures from the local level 5 matrix (seed fixed; read with the lab's earlier local h5py copy if it can be used without a new install), (i) Spearman rho of each signature
  with the L1000-decoder d over the shared genes, survivors against random; (ii) the S1 score (mean z over S1 up genes minus mean z over S1 down genes) after regressing each signature on d.
  A survivor "survives the residual-only reading" if its residual score is still below the 1st percentile of the residual scores of the random signatures. Prediction: fewer than half survive;
  if at least half survive the shared axis does not explain the held reversal hits. The L1000 decoder was trained on L1000, so this check is circular as a validation of CellGemma and is used
  only as an axis definition.
- If H1 holds: a **residual-only reading** of a reversal result is the compound's signature minus its projection on the shift axis of the matching decoder, scored against the disease signature after the
  same projection is removed from it; a hit counts only if it survives in both. If H2 holds: this rules out the shared proliferation/stress axis as the main carrier of the held LINCS reversal nulls, and leaves general
  transcriptional magnitude (PC1) and KO-library heterogeneity (K1/K2) as the held explanations.

## 4. Limits

No CellGemma inference, no compound ranking, no score imported, no dose, no individual-level data. Multiple decoders and several signatures are tested, so only the declared decision rules above carry a label. One bounded
increment; one delegate at most, only if a new matrix computation needs a blind recompute (sonnet, medium effort, stated in the dispatch). Cost recorded with `session_model_census.py`.
