# ADV-352 blind recompute: the delegate's report, verbatim (2026-11-30)

Delegate: legend-delegate, sonnet, effort medium, one active delegate, no spend. Brief: the four GEO deposits, the reference FASTA, the frozen gene sets and statistic definitions; no report text, none of the author's values, no access to the repository. Its code is in the job folder (not committed). Comparison with the author's values: section 1 of RESULT_ADV352 (bulk sets, ranks, set differences and organoid correlations agree to the printed digits; composition values differ by class rule). Recovered from the session transcript; only the two-space indentation removed.

---

Hypothesis-level recomputation, not medical advice. numpy only, `python3 -I`; no repository analyses, web or /tmp/claude-1000 were read. Code and the marker rule are in `/home/desktop/.claude/jobs/b9ec2871/tmp/blind352/` (`run.py`, `sn.py`, `run_scd.py`, `rule.txt`). All mouse transcripts mapped to a symbol.

**Q1** (rank 1 = most negative; no ties)

| contrast | set | n | down | median log2 | rb | rank |
|---|---|---|---|---|---|---|
| cortex_S | A | 20 | 19 | -0.477 | -0.471 | 4/35 |
| | B | 10 | 10 | -0.637 | -0.687 | 2/35 |
| | C | 4 | 4 | -0.517 | -0.482 | 5/35 |
| | A-B | | | | +0.216 | 28/35 |
| hippo_S | A | 19 | 19 | -0.807 | -0.549 | 3/10 |
| | B | 10 | 9 | -0.537 | -0.190 | 3/10 |
| | C | 3 | 3 | -0.807 | -0.544 | 3/10 |
| | A-B | | | | -0.359 | 3/10 |
| hippo_Nestin | A | 19 | 19 | -0.992 | -0.708 | 1/6 |
| | B | 10 | 10 | -0.563 | -0.485 | 1/6 |
| | C | 3 | 3 | -0.897 | -0.687 | 2/6 |
| | A-B | | | | -0.222 | 2/6 |
| hippo_null | A | 19 | 18 | -0.553 | -0.599 | 1/10 |
| | B | 10 | 10 | -0.302 | -0.289 | 2/10 |
| | C | 3 | 2 | -0.361 | -0.216 | 3/10 |
| | A-B | | | | -0.310 | 2/10 |
| organoid | A | 20 | 17 | -0.278 | -0.529 | 2/15 |
| | B | 8 | 4 | -0.083 | -0.193 | 4/15 |
| | C | 4 | 2 | +0.056 | -0.067 | 7/15 |
| | A-B | | | | -0.336 | 3/15 |

- Pcsk9 fails the filter in all three hippocampal contrasts.
- Organoid B loses SCD1 and SCD2 under the upper-case rule, because the human gene is `SCD`. Sensitivity with Scd1 mapped to SCD (not the specified rule): B n=9, down 4, median +0.024, rb -0.068, rank 7/15; A-B rb -0.460, rank 2/15.

**Q2** log2 KO minus control (* = fails filter)

| gene | cortex | hip_S | Nestin | null | organoid |
|---|---|---|---|---|---|
| Aacs | 0.40 | 0.03 | 0.21 | -0.34 | -0.19 |
| Acss2 | -0.62 | -0.79 | -0.77 | -0.64 | 0.02 |
| Acly | -0.54 | -0.40 | -0.63 | -0.52 | 0.12 |
| Slc25a1 | -0.28 | -0.70 | -0.76 | -0.43 | -0.32 |
| Acat1 | 0.21 | -0.03 | -0.10 | -0.05 | 0.10 |
| Acat2 | -0.13 | -0.45 | -0.68 | -0.29 | -0.11 |
| Bdh1 | -0.18 | -0.65 | -0.76 | 0.06 | -0.04 |
| Oxct1 | -0.25 | -0.41 | -1.32 | -0.16 | -0.19 |
| Slc16a1 | 0.15 | -0.23 | -1.37 | -0.09 | 0.01 |
| Hmgcs2 | 1.10 | -0.39 | -0.13 | -0.31 | 1.29 |
| Srebf1 | -0.58 | -0.32 | 0.02 | -0.01 | -0.17 |
| Srebf2 | -0.68 | -0.36 | -0.15 | -0.35 | -0.17 |
| Fbxw7 | -0.22 | -0.41 | -0.14 | -0.05 | -0.24 |
| Gsk3a | 0.04 | -0.18 | 0.40 | -0.18 | -0.25 |
| Gsk3b | -0.28 | -0.20 | 0.04 | 0.05 | 0.04 |
| Insig1 | -0.48 | -0.44 | -0.47 | 0.10 | -0.14 |
| Insig2 | -0.31 | -1.34 | -0.81 | -0.24 | -0.15 |
| Scap | -0.13 | 0.17 | 0.43 | 0.01 | -0.10 |
| Mbtps1 | -0.19 | -0.99 | -0.26 | -0.62 | 0.62 |
| Mbtps2 | 0.04 | -0.48 | -0.26 | -0.07 | -0.03 |
| Nr1h2 | -0.49 | -0.63 | -0.37 | -0.39 | -0.11 |
| Nr1h3 | -0.56 | -0.89 | -0.17 | -0.26 | -0.35 |
| Mlxipl | -0.01 | -0.04* | 0.29* | 0.06 | 0.43 |
| Myrf | -0.79 | -0.71 | -0.24 | -1.12 | 0.47 |
| Qk | -0.31 | -0.53 | -0.74 | -0.50 | -0.04 |
| Axin2 | -0.73 | -0.65 | 0.15 | -0.25 | 0.94 |
| Lef1 | -0.61 | 0.62 | 0.20 | -0.42 | 1.15 |
| Sp5 | -0.15* | -0.04* | 0.10* | 0.20* | 0.70* |
| Notum | -0.32 | -0.27 | -0.71 | 0.26 | 0.00 |
| Nkd1 | -0.75 | -0.35 | -0.43 | -0.25 | 1.46 |

**Q3** organoid, mean centred log2(CPM+1)

| set | cko1 | cko2 | cko3 | cko4 | cwt1 | cwt2 |
|---|---|---|---|---|---|---|
| A | -0.134 | 0.040 | -0.195 | -0.055 | 0.155 | 0.188 |
| B | -0.088 | 0.182 | -0.100 | -0.110 | 0.017 | 0.100 |

| pair | r, six libraries | r, genotype means removed |
|---|---|---|
| A vs neuron | 0.984 | 0.944 |
| A vs astrocyte | -0.509 | -0.856 |
| B vs neuron | 0.605 | 0.580 |
| B vs astrocyte | -0.792 | -0.823 |

- A and B here are filtered at mean CPM >= 1. The panels use all listed genes, including AQP4, which is below that threshold.
- With SCD included in B: neuron r 0.099 (within 0.373), astrocyte r -0.651 (within -0.669). B's neuron correlation therefore depends on that mapping.
- n=6, so these correlations are descriptive only.

**Q4** nuclei

Rule, written before counting: score = fraction of a class's markers detected; highest score wins; a tie or all zero gives Unassigned.
- ExN: Slc17a7 Slc17a6 Neurod6 Satb2 Prox1
- InN: Gad1 Gad2 Slc32a1
- OL: Plp1 Mog Mag Mobp Mbp
- OPC: Pdgfra Cspg4 Bcas1 Enpp6
- Astro: Aqp4 Aldh1l1 Gja1 Slc1a3
- Micro: C1qa Cx3cr1 Tmem119 Csf1r
- Vasc: Cldn5 Flt1 Pdgfrb
- Ependyma: Foxj1 Ttr Ccdc153

| share | ExN | InN | OL | OPC | Astro | Micro | Vasc | Epend | Unass. |
|---|---|---|---|---|---|---|---|---|---|
| control (n=3182) | .209 | .062 | .246 | .040 | .100 | .036 | .017 | .162 | .127 |
| KO (n=2920) | .343 | .110 | .068 | .082 | .129 | .056 | .050 | .033 | .130 |

Prediction = control class means weighted by each pool's shares; log2(CPM+1) difference. Genes need mean CPM >= 1 across the two pools, which leaves A at 18 (Fdps and Pcsk9 excluded) and B at 10.

| weighting | set | share-only median (down) | observed pooled median (down) | hippo_S bulk median | predicted / bulk |
|---|---|---|---|---|---|
| per-nucleus CPM mean (primary) | A | -0.150 (16/18) | -0.186 (12/18) | -0.807 | 0.19 |
| | B | -0.097 (7/10) | +0.014 (3/10) | -0.537 | 0.18 |
| UMI-sum CPM (sensitivity) | A | -0.123 (17/18) | -0.133 (13/18) | -0.807 | 0.15 |
| | B | -0.051 (7/10) | -0.055 (6/10) | -0.537 | 0.09 |

**What this could not establish**
- There is one nuclear pool per genotype, so no replicate test or uncertainty for any Q4 number. The shares may also reflect dissection or nucleus capture.
- The marker rule is not validated. I did no clustering, doublet removal or ambient-RNA correction, and did not test other rules.
- The share-only fraction compares nuclear 10x data with whole-tissue bulk TPM on different gene subsets (18 genes vs 19 for A). It does not show that the remaining 80-90% of the bulk change is within-cell regulation. The observed pooled nuclear change is itself far smaller than the bulk change.
- The smallest attainable one-sided rank is 1/6 (Nestin), 1/10 (hip_S, null), 1/15 (organoid) and 1/35 (cortex). None of the set tests can carry strong evidence alone, and no multiple-testing correction was applied.
- The contrasts were not tested for sample overlap or independence.
