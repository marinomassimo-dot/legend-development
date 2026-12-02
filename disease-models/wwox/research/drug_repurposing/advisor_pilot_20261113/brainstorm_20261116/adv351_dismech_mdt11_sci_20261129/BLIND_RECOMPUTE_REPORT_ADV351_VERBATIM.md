# ADV-351 blind recompute: the delegate's report, verbatim (2026-11-29)

Delegate: agent type legend-delegate, model claude-sonnet-5-5 (read back from its transcript: 16 turns, all sonnet-5-5), effort high (read back: all 16 turns), one active delegate, no spend. Brief: the four GEO deposits (hashes given), the questions Q1 to Q8, no report numbers, no individual-level detail, no dose figures, no access to the repository or to the coordination folder. The delegate's Write tool refused to save REPORT.md ("Subagents should return findings as text"); it did not work around the refusal, and the text below is its hand-back recovered from the session transcript with only the two-space indentation removed. Its code and outputs are in the job folder (not committed). Comparison with the author's own values: see BLIND_COMPARISON_ADV351_SCI_20261129.md.

---

# Independent recomputation: sterol genes, WWOX-deficient brain (GSE158682, GSE158681, GSE156243, GSE158684)

Hypothesis-level research, not medical advice.

**REPORT.md was not written.** The Write tool refused it with "Subagents should return findings as text, not write report files". The full report is below instead. I did not work around the refusal.

Files in /home/desktop/.claude/jobs/b9ec2871/tmp/blind/:
- Code: `bulk.py`, `nuc_cluster.py`, `nuc_analysis.py`, `nuc_analysis_altrule.py`.
- Class-assignment rule: `nuclei_rules.md`. I wrote it before counting nuclei by genotype.
- Outputs: `bulk_out.txt`, `nuc_out.txt`, `nuc_out_altrule.txt`, `bulk_q1.json`.

Own code only (numpy, `python3 -I`). All 9 input SHA-256 hashes matched `SHA256_fetched.tsv`. Blindness kept: I opened nothing under disease-models/, files/coordination/, other job folders or /tmp/claude-1000, and did not use the web.

## Choices made
- **Mouse bulk.** Transcript TPM summed to gene symbol with the Ensembl r92 FASTA headers. All 111,083 transcripts mapped, giving 34,794 symbols, and every column sums to 1e6.
- **Organoid.** Salmon counts (non-integer) converted to CPM over all rows (35,337 genes, no duplicate symbols).
- **Filter and difference.** Filter is mean linear TPM/CPM over that contrast's samples >= 1. This is label-independent, so the gene set is identical in every reassignment. Difference is mean(log2(x+1)) KO minus control.
- **Threshold sensitivity** (0, 0.5, 2, 5, in `bulk_out.txt`). Number down and median are unchanged. The rank-biserial (RB) changes size (-0.35 to -0.79) but never sign.
- **RB.** Sterol set against all other filtered genes, 2U/(n1·n2)-1 on the per-gene differences. Negative means sterol genes are lower than the rest.
- **Rank.** Over all C(n, n_KO) label reassignments, 1 = most negative; ties counted as <=.
- **Human mapping.** Exact upper-case symbol, Cyp51 -> CYP51A1. No orthology table was available.
- **Nuclei classes.** Both pools clustered together on 2,000 variable genes (sterol genes and Cntn1 excluded), 20 PCs, k-means k=30. Each cluster is classed by scaled marker scores. The oligodendrocyte lineage is re-clustered into OPC, committed/newly formed oligodendrocytes (COP-NFOL: Bcas1 Enpp6 Gpr17 Tcf7l2 Itpr2) and mature oligodendrocytes (MOL: Mog Mobp Opalin Mag Mal Cldn11). A per-nucleus marker rule without clustering is the sensitivity check.

## Q1. Bulk sterol shift (19 sterol genes, all pass the filter in all five contrasts)

| contrast (ctrl v KO) | genes tested | sterol down | median diff (log2) | background median | RB vs rest | rank of RB among reassignments | rank of median | rank of (sterol median minus background median) |
|---|---|---|---|---|---|---|---|---|
| cortex S (4v3) | 13,126 | 17/19 | -0.457 | -0.198 | -0.365 | 5 of 35 | 2 of 35 | 1 of 35 |
| hippo S (2v3) | 13,458 | 19/19 | -0.781 | -0.382 | -0.545 | 3 of 10 | 1 of 10 | 1 of 10 |
| hippo N (2v2) | 13,340 | 19/19 | -0.992 | -0.252 | -0.691 | 1 of 6 | 1 of 6 | 1 of 6 |
| hippo null (3 WT v 2 KO) | 13,278 | 19/19 | -0.514 | -0.204 | -0.581 | 1 of 10 | 1 of 10 | 1 of 10 |
| organoid (2v4) | 14,367 | 17/19 | -0.276 | +0.029 | -0.593 | 1 of 15 | 1 of 15 | 1 of 15 |

- **Not down.** Cortex Fdft1 +0.047 and Hsd17b7 +0.048. Organoid HMGCR +0.019 and HSD17B7 +0.020.
- **Rank floor.** The smallest attainable one-sided value is 1/C(n,k). For N (2v2), assignments come in mirror pairs, so two-sided is at best 2/6.
- **Global shift.** 72-82% of all filtered mouse hippocampal genes are lower in KO (47% in organoid), so "number down" alone says little. The RB and the relative median are the informative measures.
- **Hippo S.** The observed RB ranks 3rd rather than 1st because two other reassignments give an RB as negative.

## Q2. Cortex S x organoid

- **Shared genes.** 10,718 filtered in both, 19 of them sterol.
- **Fractions down.** Cortex 73.4%, organoid 48.4%, both 33.9% (non-sterol genes 33.8%; independence predicts 35.5%).
- **Sterol down in both.** 16 of 19. The exceptions are FDFT1 (cortex +0.047), HMGCR (organoid +0.019) and HSD17B7 (+0.048 / +0.020).

Matched resampling (non-sterol genes drawn within strata of the sterol genes, 200,000 draws; observed 16 down in both):

| matching | expected number down in both | p |
|---|---|---|
| expression 5x5 bins | 7.24 | 4.5e-05 |
| expression 10x10 bins | 7.07 | 4.5e-05 |
| expression 20x20 bins | 6.63 | 5e-06 |
| magnitude (\|diff\|) 5x5 bins | 6.39 | 1e-05 |
| magnitude (\|diff\|) 10x10 bins | 6.54 | 1e-05 |
| expression + magnitude 4-D, 4 bins | 7.20 | 3e-05 |
| expression + magnitude 4-D, 5 bins | 7.37 | 1.5e-05 |

Joint label-reassignment test: 35 cortex × 15 organoid = 525 combinations. I chose these statistics before computing.

| joint statistic | observed | rank of 525 | p |
|---|---|---|---|
| sterol fraction down in both minus non-sterol fraction (primary) | +0.504 | 6 | 0.0114 |
| number of sterol genes down in both | 16 | 10 | 0.019 |
| mean of the two RBs | -0.472 | 13 | 0.0248 |
| weaker-arm RB | -0.364 | 25 | 0.0476 |

The gene-level resampling treats genes as exchangeable and ignores sample-level uncertainty. The 525-combination test is the sample-level answer, and it is 2-3 orders of magnitude weaker (floor 1/525).

## Q3. Nuclei classes

Primary rule, cluster-based. Percent is of the pool (ctrl 3,182 nuclei, KO 2,920). These are two pools, not replicates, so I give no test of the proportions.

| class | ctrl n (%) | KO n (%) | KO%/ctrl% |
|---|---|---|---|
| excitatory neurons | 1785 (56.1) | 1763 (60.4) | 1.08 |
| inhibitory neurons | 229 (7.2) | 191 (6.5) | 0.91 |
| astrocytes | 360 (11.3) | 291 (10.0) | 0.88 |
| OPC | 154 (4.8) | 241 (8.3) | 1.71 |
| COP-NFOL (committed/newly formed) | 86 (2.7) | 50 (1.7) | 0.63 |
| MOL (mature) | 215 (6.8) | 28 (1.0) | 0.14 |
| microglia | 219 (6.9) | 214 (7.3) | 1.06 |
| vascular | 57 (1.8) | 78 (2.7) | 1.49 |
| unassigned | 77 (2.4) | 64 (2.2) | 0.91 |

- **Per-nucleus rule (ctrl/KO %).** ExN 51.5/51.1, astro 16.8/18.5, OPC 4.3/7.3, COP-NFOL 2.8/1.7, MOL 7.8/1.4, microglia 5.7/6.4.
- **What is robust.** The direction of the oligodendrocyte-lineage shift is the same under both rules: MOL falls about 5-7x and OPC rises about 1.7x. The astrocyte share depends on the rule (11% vs 17%).
- **Agreement between rules.** 84% of nuclei overall. By primary-rule class: astro 99%, MOL 98%, ExN 85%, COP 80%, OPC 66%.
- **Depth.** Median UMI per nucleus is ctrl 4,770 and KO 4,342.

## Q4. Sterol genes within astrocyte and excitatory nuclei

RB is KO vs ctrl on depth-normalised values; negative means lower in KO.

| class (ctrl/KO nuclei) | sterol genes detected >5% | sterol median RB (all 19) | (a) background: other genes detected >5% | sterol RB vs background | (a) resampling p (mean, one-sided lower) | (b) detection-matched null mean RB | (b) p (mean / median) |
|---|---|---|---|---|---|---|---|
| astrocytes (360/291) | 17 of 19 | -0.011 (15 of 19 negative) | n=8,303; median +0.012; 38% negative | -0.41 (19 genes), -0.43 (17 genes) | 0.033 (19), 0.030 (17) | +0.010 | 0.0126 / 0.0074 |
| excitatory (1785/1763) | 13 of 19 | -0.008 (16 of 19 negative) | n=9,446; median -0.019; 71% negative | +0.16 (19), +0.085 (13) | 0.84 (19), 0.70 (13) | -0.011 | 0.40 / 0.61 |

- **Method for (b).** Each sterol gene is paired with one random draw from its 40 nearest non-sterol genes by detection fraction (genes detected in >=1% of the class), 20,000 draws.
- **Sterol genes >5% only.** Same picture: astro p 0.012, excitatory p 0.39.
- **Per-nucleus class rule.** Astro (b) p 0.0034 mean / 0.0007 median, (a) p 0.083 mean / 0.015 median, RB -0.31. Excitatory (b) p 0.44 / 0.61, (a) 0.69 / 0.75.
- **Pseudobulk log2(CP10k KO/ctrl), median over sterol genes.** Astro -0.217 (all genes >5%: +0.066). Excitatory -0.018 (+0.003).
- **Depth is not constant across pools.** The RB of total UMI (KO vs ctrl) is +0.16 in astro and -0.10 in excitatory. The background median RB follows it (+0.012 and -0.019).
- **Effect size.** Per-gene effects are tiny (|RB| mostly <0.06). These are comparisons of a small, shifted set, not strong single-gene signals.

## Q5. Cntn1

- **Excitatory nuclei.** RB -0.244, detected in 82.9% of nuclei. Rank 44 among 9,459 genes detected >5%, and also 44 among genes detected >=1% (13,666) and among all genes detected (23,337); 1 = most decreased. Under the per-nucleus rule: RB -0.237, rank 46.
- **Control pool, mean CP10k per class (% of nuclei detected).**

| class | mean CP10k (% detected) |
|---|---|
| excitatory | 6.11 (90%) |
| inhibitory | 5.35 (93%) |
| astro | 2.28 (39%) |
| OPC | 11.29 (86%) |
| COP-NFOL | 10.12 (67%) |
| MOL | 2.27 (37%) |
| microglia | 1.32 (16%) |
| vascular | 0.58 (16%) |
| unassigned | 6.38 (52%) |

- **KO pool CP10k.** Excitatory 4.53, COP-NFOL 4.18, OPC 10.82, MOL 3.03.
- **Bulk log2 difference.**

| cortex S | hippo S | hippo N | hippo null | organoid |
|---|---|---|---|---|
| -0.094 | -0.752 | -0.601 | -0.162 | -0.154 |

In hippo S and N every KO sample is below every control. The fraction of filtered genes with a lower difference is 18% (S) and 22% (N), against 62% in cortex and 58% in null.

## Q6. Other genes

Columns are bulk log2 differences, then excitatory nuclei as RB / pseudobulk log2FC / % nuclei detected.

| gene | cortex S | hippo S | hippo N | hippo null | organoid | excitatory nuclei |
|---|---|---|---|---|---|---|
| Nrg1 | -0.17 | -1.23 | +0.22 | +0.20 | -0.27 | +0.21 / +0.50 / 79% |
| Nrg3 | +0.04 | +0.17 | +0.63 | +0.11 | +0.21 | +0.26 / +0.24 / 98% |
| Nfasc | -0.99 | -1.32 | -0.97 | -1.27 | +0.37 | +0.19 / +0.55 / 73% |
| Ncam1 | -0.23 | +0.15 | -0.33 | -0.01 | +0.12 | +0.12 / +0.27 / 90% |
| Bdnf | +0.005 | -0.20 | -0.27 | -0.45 | -0.13 (fails filter, mean 0.3 CPM) | +0.04 / +0.52 / 19% |
| Lingo1 | -0.40 | -0.42 | -0.14 | -0.19 | -0.05 | +0.07 / +0.40 / 53% |
| Apoe | +0.06 | -0.45 | +0.23 | -0.07 | +1.12 | +0.26 / +1.13 / 59% |
| Abca1 | -0.49 | +0.18 | -0.22 | -0.34 | +0.54 | +0.04 / +1.35 / 8% |
| Ldlr | -1.10 | -0.95 | -1.03 | -0.90 | +0.26 | -0.01 / +0.17 / 10% |
| Srebf2 | -0.68 | -0.36 | -0.15 | -0.35 | -0.17 | -0.11 / -0.49 / 26% |

- **Down in all four mouse bulk contrasts, up in organoid.** Nfasc and Ldlr (Ldlr is the strongest and most consistent, -0.9 to -1.1).
- **Down in all five bulk contrasts.** Srebf2.
- **Nfasc and Ldlr are not lower in excitatory nuclei.** Nfasc is +0.19 and Ldlr about 0.
- **Astrocyte-nuclei values** for the same genes are in `nuc_out.txt`.

## Q7. Per-sample scores (mean of centred log2(x+1) over the panel)

Organoid (AQP4 has mean CPM <1 but is included):

| sample | sterol | neuron | astro |
|---|---|---|---|
| cwt1 | +0.171 | +0.240 | -0.412 |
| cwt2 | +0.220 | +0.176 | -0.724 |
| cko1 | -0.129 | -0.222 | +0.396 |
| cko2 | +0.009 | +0.100 | -0.224 |
| cko3 | -0.211 | -0.334 | +0.701 |
| cko4 | -0.060 | +0.040 | +0.263 |

Cortex S:

| sample | sterol | neuron | astro |
|---|---|---|---|
| Ctrl1 | +0.295 | -0.381 | +0.070 |
| Ctrl2 | +0.205 | +0.294 | -0.068 |
| Ctrl3 | -0.019 | +0.007 | -0.380 |
| Ctrl4 | +0.202 | -0.003 | +0.044 |
| KO1 | +0.143 | +0.049 | +0.080 |
| KO2 | -0.551 | -0.027 | -0.089 |
| KO3 | -0.276 | +0.061 | +0.342 |

| Pearson r | organoid, all (n=6) | organoid, genotype means removed | cortex, all (n=7) | cortex, genotype means removed |
|---|---|---|---|---|
| sterol v neuron | +0.920 | +0.917 | -0.130 | -0.056 |
| sterol v astro | -0.979 | -0.968 | -0.027 | +0.474 |
| neuron v astro | -0.907 | -0.809 | -0.086 | -0.169 |

- **KO minus control mean score.** Organoid: sterol -0.294, neuron -0.312, astro +0.852. Cortex: sterol -0.399, neuron +0.049, astro +0.194.
- **Organoid.** The sterol score is nearly collinear with the neuronal score and inversely with the astrocyte score, even within genotype. That rests on 6 libraries (4 df after removing genotype means).
- **Cortex.** No such relation. The sterol drop comes from KO2 and KO3 and is not paralleled by the neuronal or astrocyte markers.

## Q8. Composition-only expectation (hippocampal nuclei, sterol genes)

**Method.**
- Take each class's control mean expression (control nuclei only) and the per-pool class proportions from Q3.
- Expected KO pooled value is the sum over classes of (KO proportion × control class mean).
- Divide by the control pooled value, which uses control proportions, and take log2.
- Two weightings: equal weight per nucleus on CP10k, and UMI-weighted (summed counts over summed totals).
- The ratio is also applied to control bulk TPM to move it to the bulk scale.

Median over the 19 sterol genes, log2:

| quantity | nucleus-weighted | UMI-weighted |
|---|---|---|
| composition-only expected pooled change | -0.150 (19/19 genes negative; bootstrap 95% interval over nuclei [-0.19, -0.11]) | -0.118 (18/19 negative; [-0.15, -0.09]) |
| observed pooled change in the same nuclei | -0.220 | -0.135 |
| composition-only as fraction of observed pooled nuclei change | 0.68 | 0.88 |
| bulk-scale prediction (log2(TPM+1) diff) | -0.146 | -0.115 |
| observed hippo S bulk median | -0.781 | -0.781 |
| fraction of bulk change | 0.19 | 0.15 |

- **Where the signal sits.** The control pool's sterol-gene signal comes from excitatory 43%, astro 24%, MOL 14%, COP 6%, OPC 5%, inhibitory 4.5%, microglia 4%. The composition effect is driven mostly by MOL falling from 6.8% to 1.0%.
- **Observed vs bulk.** The observed pooled nuclei change (-0.14 to -0.22) is much smaller than the hippocampal bulk change (-0.78). To first order, composition alone does not account for the bulk change.
- **Limits.**
  - One pool per genotype; the bootstrap resamples nuclei and ignores animal-level variance.
  - Control class means are used, so within-class change is ignored (it was small in Q4).
  - Class labels came from clustering that may partly separate by pool.
  - Nuclear RNA differs from whole-tissue RNA (cytoplasm, processes, myelin).
  - Many sterol genes are detected in <10% of nuclei, so class means are noisy.
  - The bulk comparison is hippo S only, and no cortex nuclei exist.
  - The model assumes no genotype difference in nuclear yield per class.

## Surprises and things I could not do
- **Clusters split by pool.** Several large clusters are almost exclusive to one pool, with counts as ctrl/KO: astro clusters 28 (240/4) and 15 (26/177), an excitatory cluster 0 (506/24), and oligodendrocyte-lineage cluster 3 (218/32). Within-class genotype contrasts (Q4-Q6, Q8) and the class counts (Q3) therefore mix biology with pool-level technical differences (ambient RNA, depth, dissociation). One pool per genotype cannot separate them.
- **Nuclei samples.** GEO lists 8 nuclei samples (S_Ctrl1-4, S_KO1-4), but only one ctrl and one KO matrix are deposited. I used them as the two pools and could not recover animal identity.
- **Global shift.** 72-82% of hippocampal genes are lower in KO, so counting genes down is weak evidence on its own.
- **Gene mapping.** Cross-species matching is by symbol only, and I did not quantify the loss from that.
- **Permutation resolution.** Permutation p-values bottom out at 1/6, 1/10 and 1/15 for the small contrasts. Only cortex (35) and the joint test (525) are finer.
- **Not done.** No multiple-testing correction across questions, no animal-level model for nuclei, and no edgeR/limma-type models (not installed).
