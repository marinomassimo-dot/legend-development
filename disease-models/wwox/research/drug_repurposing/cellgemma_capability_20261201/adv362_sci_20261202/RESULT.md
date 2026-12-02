# ADV-362 RESULT: do the held WWOX-deficiency signatures lie along the CellGemma shared mean-shift axes? (RP-056 P2, zero inference)

SCI, session ca07d999 (Sonnet 5.5, effort high), 2026-12-02. Predictions fixed and committed first: `PRE_REGISTRATION.md` (commit d3e68f4a7); script `overlap.py`
(numpy only, seed 20261202, 5 min 50 s on 4 cores); numbers in `results/`. Exploratory, transcript level, nothing here is WWOX evidence or medical advice; no dose figure; no individual-level detail.

## Header (the fields ADV asked for)

| Field | Value |
|---|---|
| Intake source | ADV desk assessment `ASSESSMENT_CELLGEMMA_20261201.md` (hypothesis source, copy in git, sha256 not re-recorded) and the 13 vendor files `decoders/<name>/mean_delta_global.json` of `google/cellgemma-e4b`, fetched 2026-12-02 02:34Z, one plain request each, generic client name, all HTTP 200, 7.4 MB, no weights. Copies outside git, mode 700, in the job directory; sha256 in `results/results.json` (`shift_sha256`). |
| Checked / confirmed / changed | Checked ADV's descriptive facts (below): confirmed; one factual correction (cell line of GSE156243). The model-level claims (no neuron decoder, decoders not transferable, benchmark gains) are NOT TESTABLE here. |
| Critical errors found in ADV's assessment | None that change a conclusion. One factual error: the assessment (section 4.2) and the assignment call GSE156243 "human iPSC-derived organoids"; the series soft file and the held independent recomputation (recompute_GSE156243, section 2.2) give **hESC line WiBR3** cerebral organoids, week 15. One framing point: "the Tahoe shift is tiny" is true (min -0.203, max +0.144) but K562's is only about twice as large (-0.260 to +0.302); HepG2's is the large one (-0.791 to +0.850), L1000's is on another scale (-1.90 to +2.28), so size is a property of each file, not of Tahoe alone. |
| New verified evidence | **Yes**, a dated negative: query = held GSE156243 lists S1, S2, S3, S0 (symbols, nominal-p lists) and whole-vector log2 fold changes of the organoid and of four mouse deletion contrasts plus three control-versus-control contrasts, against the 13 shipped mean-shift vectors, 2026-12-02. |
| Decision changed | Yes, a narrowing: **H1 is not supported**; the proliferation/arrest and stress axes of HepG2, K562 and Tahoe, and the L1000 axis, do not carry the held organoid KO signature (details below). A51 therefore has **no quantified explanation by this route**; the held explanation (general transcriptional magnitude, PC1; KO-split heterogeneity) stands. |
| Portfolio row | RP-056: P2 done (negative, this file); P3 (inference proof of concept) unchanged, waiting for the operator's hardware decision and Arm 2 reuse terms. Row text updated. |
| What the loop needed from ADV that it did not supply itself | Nothing blocking. I fixed myself: the primary decoder family (ADV's four), the effect-size floor, the comparator (the held four Wnt readouts) and the organoid cell-line correction. |
| Cost | `session_model_census.py` for this session at the time of writing: 46 turns, all claude-sonnet-5-5, effort high, peak context 148k, cache_read 4.42 M, output 41.9 k tokens. One delegate (legend-delegate, sonnet, effort medium, 28 k subagent tokens, 5 tool uses, 26 s), blind: `blind_recompute/`. Compute 5 min 50 s. No spend. |

## 1. ADV's descriptive facts, labelled

| Claim | Label | Reading |
|---|---|---|
| HepG2 shift: STMN1, TUBA1B, MKI67, TOP2A, CENPF, BIRC5, MCM3 down; CDKN1A, MDM2, GDF15, TP53I3 up | REPRODUCED | top-14 down: STMN1, TUBA1B, HMGB2, H2AZ1, CENPF, MKI67, PCLAF, H4C3, BIRC5, MCM3, TOP2A, HMGN2, TPX2, HMGB1; top-14 up: IGFBP1, GDF15, CDKN1A, S100A6, APOE, CYGB, MDM2, AKR1C1, SAA4, RHOC, DST, IL32, TP53I3, SERPINE1 |
| K562: HSPA8, HSPD1, NPM1, NCL down; TXNIP, BTG1/2, DDIT3 up | REPRODUCED | |
| L1000 file has 11,923 genes | REPRODUCED | all non-zero; its down tail holds FABP5, CLIC4, SNCA, NPY, FABP7, GPM6B (not a proliferation signature) |
| Tahoe shift tiny (about 0.1 log units) | REPRODUCED in range, size is relative (see header) | top-14 up are translation/chaperone genes; mitochondrial-encoded genes lead the down tail |

## 2. Main result (labels: signature = GSE156243, human hESC WiBR3 cerebral organoids week 15, bulk, replicate unit = library, 4 KO v 2 WT; lists nominal-p, held `query_sets.json`)

T = mean percentile of the KO-up genes in the shift minus that of the KO-down genes (> 0: the KO-up genes sit at the upward end of the shift). Null A = up/down labels shuffled among the listed genes; null B = expression-decile-matched random gene sets; 10,000 draws each. n = listed genes present in the decoder's non-zero universe.

| Primary decoder | S1 n (up/down) | **S1 T** | pA | pB | null-B 2.5-97.5 % | S3 T | S2 T (pA) | S0 T (random, held) |
|---|---|---|---|---|---|---|---|---|
| hepg2 (CRISPRi, proliferation/p53 axis) | 452 / 280 | **+0.036** | 0.11 | 0.15 | -0.054 to +0.041 | +0.034 | +0.034 (0.023) | -0.003 |
| k562 (stress/ribosome axis) | 459 / 280 | **+0.023** | 0.32 | 0.38 | -0.054 to +0.040 | +0.020 | +0.030 (0.044) | -0.019 |
| tahoe | 500 / 299 | **+0.005** | 0.84 | 0.87 | -0.059 to +0.031 | +0.007 | -0.007 (0.63) | -0.015 |
| l1000 | 376 / 222 | **+0.042** | 0.10 | 0.10 | -0.039 to +0.055 | +0.039 | +0.038 (0.018) | +0.004 |

Predictions against outcome (all fixed in `PRE_REGISTRATION.md` section 3):
- **P1 (H1) NOT met**: in none of the four primary decoders is |T| >= 0.10 or beyond both nulls at p < 0.01. **P2 (H2) met**: 4 of 4 inside both nulls with |T| < 0.10.
- **P3 met** for the four primary decoders (S0 inside both nulls). One non-primary decoder fails it: S0 in sciplex, T = +0.066, pA 0.003 (S0 is a held control that is not expression-matched; it shows the calls are not free of false positives).
- **P4 met**: the Wnt comparator (AXIN2, LEF1, NKD1, APCDD1 and the 9-gene declared module) is inside the matched null in 4 of 4 primary decoders (HepG2 Wnt4 W = -0.273 against a null of -0.286 to +0.327, so close to the edge on 4 genes; L1000 contains only 1 of the 4, not evaluable; the 9-gene module is inside everywhere). The comparator is not informative on its own with 4 genes; it is reported because it was pre-stated.
- **Sanity control met**: the declared cell-cycle module (MKI67, TOP2A, PCNA, CCNB1, CDK1, MCM2) sits at the lower end of the HepG2 shift (W = -0.497, null 2.5th percentile -0.240), of K562 (-0.475), RPE1 (-0.489), Norman (-0.422) and TISCH (-0.451), and at the upper end of Tahoe (+0.356). So the pipeline reads the axis in the orientation ADV described, and a proliferation axis is present in the files; S1 simply does not lie on it.
- **Tail removal** (top 2 % of |d| removed): S1 T = +0.040 (HepG2, p 0.08/0.11), +0.037 (L1000), -0.001 (K562), +0.004 (Tahoe): no loading appears or disappears; the weak positive lean on HepG2 and L1000 is broad, not carried by the axis core.
- **P5 (my sign prior, not required) not met**: expected T < 0 on HepG2, observed +0.036 (not significant).
- Resolution: the null-B SD is about 0.023, so a loading of |T| >= 0.10 is excluded at all four primary decoders; a small loading up to about +0.05 is **not** excluded (S1 is nominally p 0.10 to 0.15 on HepG2 and L1000, and the larger, looser S2 list reaches pA 0.02 on HepG2, L1000, K562; S2 is the padj <= 0.05 subset, a looser and larger list, and no decision rests on it).

Whole-vector measure (secondary; my own computation of log2 fold change, Spearman over the decoder's non-zero genes; p = share of the library-label permutations with |rho| at least the observed, 15 splits for the organoid, so the smallest attainable p is 1/15):

| Signature | hepg2 | k562 | tahoe | l1000 |
|---|---|---|---|---|
| organoid KO v WT (4 v 2) | +0.011 (p 0.80) | -0.035 (0.53) | -0.038 (0.47) | +0.085 (0.20) |
| mouse C_S cortex (3 KO v 4 ctrl) | -0.015 | -0.018 | +0.066 | -0.063 |
| mouse H_S / H_N / H_null hippocampus | -0.016 / +0.039 / -0.068 | +0.012 / +0.070 / -0.060 | -0.001 / +0.028 / -0.032 | +0.005 / +0.012 / +0.004 |
| mouse control-versus-control (SW / NW / SN, no Wwox difference) | -0.032 / -0.038 / +0.029 | -0.067 / -0.078 / +0.066 | +0.002 / +0.003 / +0.002 | **+0.158 / +0.159** / -0.053 |

All organoid and mouse deletion rho values are within the range of the other label splits (P6 met: no mouse deletion contrast exceeds its control-versus-control background; on the L1000 axis the background contrasts, 0.16, exceed every deletion contrast, in line with the held background burden between the two Cre-line control groups and WT). Mouse: P17 bulk, replicate unit = animal, Ensembl 92 symbol upper-cased onto human symbols, ambiguous or absent symbols excluded, genes with mean TPM >= 1.

## 3. Post-hoc, descriptive only (not part of the declared decision)

Among the nine non-primary decoders (no decision attached; 9 decoders x 3 signature lists tested) S1 loads beyond both nulls (p < 1e-4, |T| >= 0.10) on **tisch** (T +0.140), **norman** (+0.110) and **dong** (-0.117, opposite sign); vcc is at +0.064 (p 0.008). The same S3 (declared marker modules removed) gives the same numbers, so the loading does not rest on the declared marker genes. S1 does not load on hepg2, jurkat, rpe1 or k562, which carry the proliferation axis as the cell-cycle sanity control shows; so these three loadings are on **other axes** of the vendor files (tumour-microenvironment cohort shift, K562 CRISPRa shift, PBMC cytokine shift), not on the proliferation/stress axes. What those axes are, and whether they reflect the organoid's regional/maturation content or an immune/inflammatory axis, was not examined. UNVALIDATED HYPOTHESIS: they are the only place where a shared axis of the vendor files might carry part of the organoid signature; a bounded follow-up would be the gene-level contribution to T in tisch and norman (top 20 genes per arm) against the held marker annotation. Not run.

## 4. What this does and does not say

- It says: the held organoid KO list (and its marker-removed version) is not displaced along the shared proliferation/arrest, stress or Tahoe axes by more than about 0.05 on the T scale; the mouse deletion contrasts show no loading above their control-versus-control background.
- It does not say that compounds with anti-proliferative signatures give no false reversal calls. A51 is a statement about the compound side; this tests the disease side. If the disease signature is orthogonal to the axis, an anti-proliferative compound has no direct route to a reversal score through that axis, which agrees with the held level-5 result (R-squared 0.47 for transcriptional-magnitude covariates, PC1 of the compound signatures, K1/K2 pseudo-contrasts reaching S1's strength), but the compound-side projection was **not measured**.
- Step R1 (compound-side projection of the 233 held S1 survivors) was declared conditional on P1 and therefore **not run**. If ever wanted: rows of the local level-5 matrix by `sig_id`, h5py from the lab's earlier copy, about minutes; the L1000 decoder was trained on L1000, so the check would define an axis and not validate CellGemma.
- **Residual-only reading (defined, not needed for this axis):** a compound's signature minus its projection on the matching decoder's shift vector, scored against the disease signature after the same projection is removed from it; a hit counts only if it survives in both. Under the H2 outcome the held LINCS reversal nulls are not explained by the proliferation/stress axes of the HepG2, K562 and Tahoe shifts (as the disease signature does not load on them); the held explanations, general transcriptional magnitude and KO-library heterogeneity, remain.
- Counterexample from the pre-registration stands: the axes come from cancer lines, hESC and PBMC; a null loading is not a statement about neurons, and the organoid contrast is 4 v 2 libraries with clone and batch unrecoverable.

## 5. Limits

The authors' deposited lists are nominal-p cuts (not FDR-controlled; held recomputation) and S1/S2 are their padj <= 0.01 / <= 0.05 subsets; universe is the held proxy (19,694); mouse sets are my own per-gene computation, not a held per-gene result; P5 sign prior failed, reported; null B is matched on organoid expression decile only (not on L1000-space membership, a known content effect of the held iteration 2); S0 is not expression-matched; decoders with exact zeros (genes absent from that dataset) are restricted to non-zero genes. Blind recompute (section 6) covers the primary statistic only (T, null A, cell-cycle W for four decoders); the matched null B, the tail removal, the whole-vector rho and the mouse contrasts were not independently recomputed.

## 6. Blind recompute (one delegate, sonnet, medium; it saw only the definitions in PRE_REGISTRATION sections 0 and 2 and the raw inputs, never `results/`, `RESULT.md` or `overlap.py`)

T for S1, S3 and S0 on hepg2, k562, tahoe and l1000 (12 values) and W of the cell-cycle module on hepg2 and tahoe **REPRODUCED to the printed digits** (for example hepg2 S1 +0.036077, l1000 S1 +0.042109, tahoe S1 +0.004502, hepg2 cell-cycle W -0.496747, tahoe +0.356406; n up/down in the universe identical in all 12 cases). Null-A p-values agree within sampling noise (2,000 against 10,000 draws; for example hepg2 S1 0.106 against 0.113, l1000 S1 0.095 against 0.102). Files: `blind_recompute/blind.py`, `out/blind_T.tsv`, `out/blind_W.tsv`, `README.md`.

Reproduce: `python3 -I overlap.py <dir with decoders/<name>/mean_delta_global.json as <name>/mean_delta_global.json> gse156243/derived/query_sets.json files/geo/GSE156243/GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz gse156243/marker_sets_declared.tsv files/geo/GSE158681/*.txt.gz files/geo/GSE158682/*.txt.gz files/reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz results`.
