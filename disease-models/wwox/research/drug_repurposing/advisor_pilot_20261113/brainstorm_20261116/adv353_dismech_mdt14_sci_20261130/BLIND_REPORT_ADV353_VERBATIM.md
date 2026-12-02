# BLIND_REPORT (independent recompute; no repository analysis files read)

(Verbatim from the delegate except line 3: its code paths were renamed from the delegate working folder to this package folder; nothing else changed.)

Code: blind_delegate_code/bulk.py and blind_delegate_code/nuc.py (numpy only; raw outputs bulk_out.txt, nuc_out.txt).

## Task A: bulk, KO minus control, mean log2(x+1)

Method: mouse transcript TPM summed to gene via `gene_symbol:` in the Ensembl r92 cdna FASTA header (exact versioned-ID match for all 111,083 rows, 0 unmapped, every column sums to 1e6). Organoid: counts to CPM (column total over all 35,337 genes), human upper-case symbols, no duplicate names. Permutation: exhaustive enumeration of all C(n,k) label reassignments within each contrast (observed arrangement included); count of those with |diff| >= |observed|, shown as count/total. Floors: 1 for unequal arms, 2 for 2 vs 2 (mirror pairs). Arms from headers: cortex CRTX_S_Ctrl_1-4 vs CRTX_S_KO_1-3 (GSE158682); hippocampus (GSE158681) model S = S_Ctrl_1-2 vs S_KO_1-3, model N = N_Ctrl_1-2 vs N_KO_1-2, model KO/WT = WT_1-3 vs KO_1-2; organoid (GSE156243, human) cwt1-2 vs cko1-4. Mean columns are arithmetic means of raw TPM/CPM (control, KO).

| contrast | gene | n ctrl/KO | mean ctrl | mean KO | diff log2 | perms >= observed |
|---|---|---|---|---|---|---|
| cortex | Cyp46a1 | 4/3 | 253.03 | 222.67 | -0.200 | 11/35 |
| cortex | Nr1h2 | 4/3 | 44.76 | 33.35 | -0.486 | 12/35 |
| cortex | Nr1h3 | 4/3 | 2.64 | 1.48 | -0.563 | 1/35 |
| cortex | Apoe | 4/3 | 7587.97 | 8006.95 | +0.059 | 31/35 |
| cortex | Abca1 | 4/3 | 2.63 | 1.52 | -0.486 | 6/35 |
| cortex | Abcg1 | 4/3 | 16.98 | 12.15 | -0.471 | 7/35 |
| cortex | Ldlr | 4/3 | 13.48 | 6.09 | -1.101 | 1/35 |
| cortex | Srebf2 | 4/3 | 174.28 | 109.44 | -0.680 | 1/35 |
| cortex | Myrf | 4/3 | 35.47 | 20.12 | -0.786 | 4/35 |
| hippo S | Cyp46a1 | 2/3 | 61.24 | 41.14 | -0.598 | 2/10 |
| hippo S | Nr1h2 | 2/3 | 86.65 | 60.94 | -0.634 | 4/10 |
| hippo S | Nr1h3 | 2/3 | 2.77 | 1.03 | -0.891 | 1/10 |
| hippo S | Apoe | 2/3 | 3972.89 | 3023.71 | -0.451 | 3/10 |
| hippo S | Abca1 | 2/3 | 6.43 | 8.49 | +0.182 | 8/10 |
| hippo S | Abcg1 | 2/3 | 14.72 | 9.71 | -0.583 | 2/10 |
| hippo S | Ldlr | 2/3 | 6.17 | 2.86 | -0.952 | 2/10 |
| hippo S | Srebf2 | 2/3 | 102.17 | 83.61 | -0.362 | 7/10 |
| hippo S | Myrf | 2/3 | 24.11 | 14.12 | -0.713 | 1/10 |
| hippo N | Cyp46a1 | 2/2 | 57.42 | 70.13 | +0.282 | 2/6 |
| hippo N | Nr1h2 | 2/2 | 105.21 | 82.31 | -0.375 | 2/6 |
| hippo N | Nr1h3 | 2/2 | 2.01 | 1.82 | -0.172 | 6/6 |
| hippo N | Apoe | 2/2 | 3671.09 | 4299.17 | +0.227 | 2/6 |
| hippo N | Abca1 | 2/2 | 6.50 | 5.39 | -0.220 | 2/6 |
| hippo N | Abcg1 | 2/2 | 12.17 | 12.60 | +0.040 | 6/6 |
| hippo N | Ldlr | 2/2 | 5.67 | 2.27 | -1.027 | 2/6 |
| hippo N | Srebf2 | 2/2 | 90.25 | 81.99 | -0.149 | 6/6 |
| hippo N | Myrf | 2/2 | 18.93 | 15.82 | -0.238 | 2/6 |
| hippo KO/WT | Cyp46a1 | 3/2 | 45.08 | 34.34 | -0.387 | 2/10 |
| hippo KO/WT | Nr1h2 | 3/2 | 73.70 | 56.30 | -0.387 | 1/10 |
| hippo KO/WT | Nr1h3 | 3/2 | 2.12 | 1.60 | -0.256 | 6/10 |
| hippo KO/WT | Apoe | 3/2 | 2649.10 | 2534.17 | -0.070 | 8/10 |
| hippo KO/WT | Abca1 | 3/2 | 6.03 | 4.52 | -0.341 | 2/10 |
| hippo KO/WT | Abcg1 | 3/2 | 9.50 | 7.10 | -0.374 | 2/10 |
| hippo KO/WT | Ldlr | 3/2 | 3.99 | 1.70 | -0.895 | 1/10 |
| hippo KO/WT | Srebf2 | 3/2 | 73.95 | 57.94 | -0.352 | 1/10 |
| hippo KO/WT | Myrf | 3/2 | 24.05 | 10.56 | -1.115 | 1/10 |
| organoid | Cyp46a1 | 2/4 | 7.94 | 9.56 | +0.198 | 10/15 |
| organoid | Nr1h2 | 2/4 | 66.80 | 62.53 | -0.105 | 7/15 |
| organoid | Nr1h3 | 2/4 | 15.23 | 11.76 | -0.354 | 2/15 |
| organoid | Apoe | 2/4 | 40.03 | 87.00 | +1.124 | 4/15 |
| organoid | Abca1 | 2/4 | 3.43 | 5.50 | +0.537 | 2/15 |
| organoid | Abcg1 | 2/4 | 11.04 | 18.61 | +0.636 | 3/15 |
| organoid | Ldlr | 2/4 | 206.51 | 248.95 | +0.263 | 2/15 |
| organoid | Srebf2 | 2/4 | 1315.01 | 1173.04 | -0.167 | 4/15 |
| organoid | Myrf | 2/4 | 11.09 | 15.87 | +0.468 | 2/15 |

## Task B: nuclei (GSE158684, one pool per arm, descriptive only)

### Class rule (declared before the numbers; none of the nine genes is a marker)
Per nucleus, log1p(count/total*1e4). Marker sets: glutamatergic Slc17a7 Slc17a6 Neurod6 Satb2 Prox1; inhibitory Gad1 Gad2 Slc32a1; astrocyte Aqp4 Gja1 Aldh1l1 Agt Slc4a4; OPC Pdgfra Cspg4 Vcan; committed/newly formed OL (COP/NFOL) Bcas1 Enpp6 Bmp4 Tcf7l2; mature OL Mog Mobp Mag Opalin Mbp Plp1; microglia C1qa Csf1r Cx3cr1 P2ry12 Hexb. A set is eligible if at least 2 of its markers have count>0; the nucleus takes the eligible set with the highest fraction of its markers detected; ties (ctrl 91, KO 76 nuclei) go to the higher mean log1p of the set. A glutamatergic winner is dentate granule if Prox1 count>0, else excitatory. No eligible set = unassigned. No clustering, doublet or ambient-RNA removal.

Cells: detection fraction / mean log1p(CP10k). Gene order: Cyp46a1, Nr1h2, Nr1h3, Apoe, Abca1, Abcg1, Ldlr, Srebf2, Myrf. Extra: median UMI; fraction of nuclei eligible for more than one class; fraction with Wwox detected.

| class | arm | n nuclei | Cyp46a1 | Nr1h2 | Nr1h3 | Apoe | Abca1 | Abcg1 | Ldlr | Srebf2 | Myrf | extra |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| excitatory | ctrl | 460 | 0.307 / 0.242 | 0.102 / 0.071 | 0.028 / 0.020 | 0.480 / 0.403 | 0.074 / 0.057 | 0.187 / 0.148 | 0.161 / 0.130 | 0.487 / 0.420 | 0.024 / 0.014 |  umi 9824.0 multiclass 0.32 Wwox 0.32
| dentate granule | ctrl | 385 | 0.216 / 0.221 | 0.042 / 0.042 | 0.005 / 0.002 | 0.499 / 0.659 | 0.042 / 0.041 | 0.151 / 0.150 | 0.060 / 0.056 | 0.197 / 0.204 | 0.013 / 0.006 |  umi 5314.0 multiclass 0.40 Wwox 0.25
| inhibitory | ctrl | 175 | 0.303 / 0.274 | 0.131 / 0.115 | 0.023 / 0.011 | 0.474 / 0.493 | 0.131 / 0.106 | 0.183 / 0.148 | 0.063 / 0.046 | 0.200 / 0.183 | 0.017 / 0.015 |  umi 7841.0 multiclass 0.39 Wwox 0.62
| astrocyte | ctrl | 324 | 0.151 / 0.178 | 0.068 / 0.085 | 0.019 / 0.028 | 0.849 / 2.109 | 0.265 / 0.419 | 0.056 / 0.056 | 0.231 / 0.343 | 0.309 / 0.421 | 0.000 / 0.000 |  umi 2812.5 multiclass 0.49 Wwox 0.34
| OPC | ctrl | 127 | 0.055 / 0.064 | 0.047 / 0.067 | 0.008 / 0.012 | 0.646 / 1.200 | 0.181 / 0.286 | 0.079 / 0.124 | 0.055 / 0.084 | 0.134 / 0.174 | 0.047 / 0.054 |  umi 2643.0 multiclass 0.61 Wwox 0.39
| COP/NFOL | ctrl | 107 | 0.047 / 0.064 | 0.065 / 0.075 | 0.009 / 0.015 | 0.523 / 0.902 | 0.131 / 0.200 | 0.019 / 0.021 | 0.159 / 0.227 | 0.187 / 0.250 | 0.280 / 0.414 |  umi 2897.0 multiclass 0.83 Wwox 0.30
| mature OL | ctrl | 695 | 0.115 / 0.128 | 0.065 / 0.075 | 0.004 / 0.004 | 0.561 / 0.992 | 0.109 / 0.166 | 0.137 / 0.180 | 0.144 / 0.189 | 0.294 / 0.377 | 0.144 / 0.209 |  umi 3770.0 multiclass 0.31 Wwox 0.31
| microglia | ctrl | 213 | 0.056 / 0.053 | 0.038 / 0.032 | 0.014 / 0.015 | 0.554 / 1.265 | 0.296 / 0.641 | 0.070 / 0.116 | 0.023 / 0.034 | 0.113 / 0.146 | 0.000 / 0.000 |  umi 1200.0 multiclass 0.41 Wwox 0.23
| unassigned | ctrl | 696 | 0.167 / 0.172 | 0.063 / 0.071 | 0.007 / 0.008 | 0.493 / 0.811 | 0.099 / 0.157 | 0.114 / 0.124 | 0.070 / 0.083 | 0.240 / 0.267 | 0.014 / 0.017 |  umi 4660.0 multiclass 0.00 Wwox 0.30
| all | ctrl | 3182 | 0.172 / 0.169 | 0.069 / 0.070 | 0.012 / 0.011 | 0.553 / 0.937 | 0.127 / 0.193 | 0.124 / 0.133 | 0.113 / 0.136 | 0.272 / 0.304 | 0.052 / 0.069 |  umi 4770.0 multiclass 0.31 Wwox 0.32
| excitatory | ko | 466 | 0.296 / 0.233 | 0.112 / 0.080 | 0.011 / 0.007 | 0.663 / 0.731 | 0.120 / 0.104 | 0.191 / 0.139 | 0.135 / 0.102 | 0.273 / 0.226 | 0.021 / 0.014 |  umi 9535.0 multiclass 0.14 Wwox 0.04
| dentate granule | ko | 402 | 0.167 / 0.175 | 0.070 / 0.067 | 0.002 / 0.002 | 0.704 / 1.057 | 0.109 / 0.146 | 0.119 / 0.113 | 0.085 / 0.096 | 0.199 / 0.225 | 0.007 / 0.006 |  umi 5065.5 multiclass 0.18 Wwox 0.06
| inhibitory | ko | 183 | 0.333 / 0.315 | 0.131 / 0.103 | 0.000 / 0.000 | 0.639 / 0.766 | 0.142 / 0.139 | 0.180 / 0.159 | 0.093 / 0.082 | 0.262 / 0.238 | 0.005 / 0.002 |  umi 7651.0 multiclass 0.27 Wwox 0.13
| astrocyte | ko | 249 | 0.072 / 0.083 | 0.060 / 0.069 | 0.000 / 0.000 | 0.920 / 2.512 | 0.450 / 0.752 | 0.044 / 0.048 | 0.277 / 0.386 | 0.221 / 0.302 | 0.008 / 0.004 |  umi 3227.0 multiclass 0.26 Wwox 0.04
| OPC | ko | 241 | 0.037 / 0.035 | 0.112 / 0.158 | 0.004 / 0.007 | 0.739 / 1.465 | 0.311 / 0.523 | 0.124 / 0.170 | 0.083 / 0.103 | 0.174 / 0.233 | 0.033 / 0.046 |  umi 2570.0 multiclass 0.39 Wwox 0.03
| COP/NFOL | ko | 59 | 0.085 / 0.086 | 0.085 / 0.109 | 0.000 / 0.000 | 0.746 / 1.567 | 0.288 / 0.469 | 0.000 / 0.000 | 0.119 / 0.182 | 0.119 / 0.159 | 0.271 / 0.397 |  umi 2580.0 multiclass 0.73 Wwox 0.02
| mature OL | ko | 140 | 0.150 / 0.152 | 0.071 / 0.072 | 0.000 / 0.000 | 0.750 / 1.352 | 0.143 / 0.203 | 0.107 / 0.098 | 0.164 / 0.200 | 0.286 / 0.364 | 0.164 / 0.213 |  umi 4938.0 multiclass 0.25 Wwox 0.04
| microglia | ko | 225 | 0.080 / 0.115 | 0.084 / 0.146 | 0.000 / 0.000 | 0.756 / 1.924 | 0.427 / 0.933 | 0.133 / 0.268 | 0.027 / 0.047 | 0.062 / 0.085 | 0.000 / 0.000 |  umi 1286.0 multiclass 0.20 Wwox 0.03
| unassigned | ko | 955 | 0.147 / 0.162 | 0.075 / 0.087 | 0.010 / 0.011 | 0.688 / 1.278 | 0.134 / 0.225 | 0.109 / 0.118 | 0.073 / 0.100 | 0.145 / 0.168 | 0.007 / 0.005 |  umi 3392.0 multiclass 0.00 Wwox 0.05
| all | ko | 2920 | 0.163 / 0.162 | 0.086 / 0.093 | 0.006 / 0.006 | 0.716 / 1.308 | 0.197 / 0.317 | 0.123 / 0.130 | 0.106 / 0.126 | 0.189 / 0.209 | 0.024 / 0.027 |  umi 4341.5 multiclass 0.16 Wwox 0.05

## Did not map / looked wrong
- Mouse: nothing failed to map (0 of 111,083 transcripts unmapped; all nine genes found with 2-18 transcripts each). The hippocampus table holds three models; "KO/WT" is the third, unprefixed one.
- Hippo S: S_KO_2 is low for several genes (Cyp46a1 28, Nr1h2 31, Srebf2 48 TPM); S_KO_3 high for Abca1 (13.6). With 2 vs 3 animals the permutation floor is 1/10.
- Hippo N: 2 vs 2, so counts cannot go below 2/6.
- Cortex Wwox TPM only modestly lower in KO (control 8-27, KO 4-9); hippocampal Wwox clearly lower in all KO arms (0.06-0.75 vs 3.3-4.3). Sanity check only.
- Organoid WWOX CPM is not lower in KO (KO 11.9-16.5, control 9.6-10.1). Library sizes 30.0M-41.2M. Apoe values low and variable (23-122 CPM).
- Nuclei: arm composition differs strongly (mature OL 695 ctrl vs 140 KO; OPC 127 vs 241; unassigned 696 vs 955); Wwox detected in 32% of ctrl vs 5% of KO nuclei. Many nuclei are eligible for more than one class (ctrl 31%, KO 16%), consistent with ambient RNA; Apoe is detected in 55-72% of all nuclei and in every class. Small classes (COP/NFOL KO 59) give coarse fractions. Both arms share an identical 31,053-gene feature list; each symbol occurs once.
