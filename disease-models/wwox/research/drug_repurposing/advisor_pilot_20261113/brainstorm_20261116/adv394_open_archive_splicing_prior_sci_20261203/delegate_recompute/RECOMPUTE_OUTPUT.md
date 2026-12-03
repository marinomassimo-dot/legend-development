# RECOMPUTE_OUTPUT

Hypothesis-level, not medical advice.

## Convention established
- + strand: Sequence is ascending genomic, index = position - Upstream Int Adj (window length = Down Int Adj - Upstream Int Adj + 1 for every control). Exon up = FIRST exonic base, Exon down = LAST exonic base, both inclusive, offset 0.
- - strand: Sequence is in transcript orientation (reverse complement of ascending genomic); index = (len-1) - (position - Upstream Int Adj). Exon down (higher coordinate) = FIRST exonic base in transcript, Exon up (lower coordinate) = LAST exonic base. Offset 0, inclusive. ids carry genomic + letters (complemented here for minus); Sequence carries the alt allele (checked per variant).
- AG before first base and GT after last base, unique control exon windows: + strand 66/67; - strand 42/43. Offsets -2..+2 on each boundary were scanned; the best alternative confirmed at most 8 windows.
- Variants placed in exons (SNV, in delta table, Sequence alt matches): 1049; first=10, last=17, inner=1022.

## S1 variants (transcript orientation)

| id | strand | ref>alt | +2 | -3 | -1 | -3..-1 \| +1..+3 | delta_PSI | delta_K | delta_H | S2 |
|---|---|---|---|---|---|---|---|---|---|---|
| chr11_85623692_G_T | + | G>T | T | C | G | CAG/TTA | -10.85 | -10.10 | -11.61 |  |
| chr15_66735618_G_C | + | G>C | A | T | G | TAG/CAT | 7.43 | 10.66 | 4.19 |  |
| chr17_19449748_G_T | + | G>T | T | C | G | CAG/TTT | -18.66 | -12.32 | -25.00 |  |
| chr18_23615887_C_T | - | G>A | T | T | G | TAG/ATC | -24.12 | -20.96 | -27.29 |  |
| chr18_77736787_A_T | - | T>A | T | T | G | TAG/ATA | 6.04 | -2.18 | 14.27 |  |
| chr19_50019371_G_A | + | G>A | C | C | G | CAG/ACT | -9.53 | -11.11 | -7.95 |  |
| chr22_30384469_G_C | + | G>C | T | C | G | CAG/CTT | 0.24 | 4.30 | -3.81 |  |
| chr2_3425471_C_T | + | C>T | G | C | G | CAG/TGT | -30.49 | -27.42 | -33.56 |  |
| chr2_48722818_C_T | + | C>T | C | T | G | TAG/TCC | -2.37 | -1.03 | -3.71 |  |
| chr4_78870951_T_C | + | T>C | T | C | G | CAG/CTG | 4.93 | 8.22 | 1.65 |  |

Note: -3/-1/+2 are read from the alt-carrying Sequence; -3 and -1 are unaffected by the +1 substitution, and +2 is the base after +1.

## S1 (first exonic base, all SNVs)
- primary |delta_PSI|>=10: n=10, k=4, k/n=0.400, CP95=[0.122,0.738]
- sensitivity |delta_PSI|>=20: n=10, k=2, k/n=0.200, CP95=[0.025,0.556]
- K562 |delta_psi_K|>=10: n=10, k=6, k/n=0.600, CP95=[0.262,0.878]
- HepG2 |delta_psi_H|>=10: n=10, k=5, k/n=0.500, CP95=[0.187,0.813]

## S2 (subset: G>A, +2=G, -3 in C/T, -1=G)
- primary |delta_PSI|>=10: n=0, k=0: not informative
- sensitivity |delta_PSI|>=20: n=0, k=0: not informative
- K562 |delta_psi_K|>=10: n=0, k=0: not informative
- HepG2 |delta_psi_H|>=10: n=0, k=0: not informative

## Comparison: last exonic base
- primary |delta_PSI|>=10: n=17, k=12, k/n=0.706, CP95=[0.440,0.897]
- sensitivity |delta_PSI|>=20: n=17, k=11, k/n=0.647, CP95=[0.383,0.858]
- K562 |delta_psi_K|>=10: n=17, k=12, k/n=0.706, CP95=[0.440,0.897]
- HepG2 |delta_psi_H|>=10: n=17, k=13, k/n=0.765, CP95=[0.501,0.932]

## Comparison: strictly inside exon
- primary |delta_PSI|>=10: n=1022, k=234, k/n=0.229, CP95=[0.204,0.256]
- sensitivity |delta_PSI|>=20: n=1022, k=84, k/n=0.082, CP95=[0.066,0.101]
- K562 |delta_psi_K|>=10: n=1022, k=255, k/n=0.250, CP95=[0.223,0.277]
- HepG2 |delta_psi_H|>=10: n=1022, k=230, k/n=0.225, CP95=[0.200,0.252]

## Rows not placed
(Summary: 103 indel/non-SNV ids skipped by rule; 3 SNV ids absent from the delta table, listed first; every other SNV placed with Sequence base equal to alt. The exon-window check failed for 1 + window and 1 - window (chr1 91731574-91731664, - strand, no GT after last base); their variants were kept. The 42/43 vs 43/43 difference between a prior scan and the script reflects Control rows of one window with differing Sequence text; the first Control row per window is used in the script.)
- chr1_24666116_CCCTT_C: indel/non-SNV skipped
- chr1_24666134_CCTT_C: indel/non-SNV skipped
- chr1_24666169_GA_G: indel/non-SNV skipped
- chr1_24666199_GA_G: indel/non-SNV skipped
- chr1_55307282_TC_T: indel/non-SNV skipped
- chr1_91731667_AT_A: indel/non-SNV skipped
- chr1_114161136_AT_A: indel/non-SNV skipped
- chr1_115456548_AT_A: indel/non-SNV skipped
- chr1_115456561_CAA_C: indel/non-SNV skipped
- chr1_115456686_CT_GT: indel/non-SNV skipped
- chr1_119584866_TG_T: indel/non-SNV skipped
- chr1_150114969_AG_A: indel/non-SNV skipped
- chr1_155173096_CCT_C: indel/non-SNV skipped
- chr1_161643206_GC_AC: indel/non-SNV skipped
- chr1_162487844_CTTGT_C: indel/non-SNV skipped
- chr1_162487911_AG_A: indel/non-SNV skipped
- chr1_230910362_AT_A: indel/non-SNV skipped
- chr2_61147524_CAG_C: indel/non-SNV skipped
- chr2_98795788_AAC_A: indel/non-SNV skipped
- chr2_171358254_T_G: no delta_PSI row
- chr2_171358328_AG_A: indel/non-SNV skipped
- chr2_171358365_TAATC_AAATC: indel/non-SNV skipped
- chr2_171358394_TCA_T: indel/non-SNV skipped
- chr2_190617411_T_TA: indel/non-SNV skipped
- chr2_191862927_GA_G: indel/non-SNV skipped
- chr2_191863003_A_AG: indel/non-SNV skipped
- chr2_236923533_CCG_C: indel/non-SNV skipped
- chr3_9729472_TCTC_T: indel/non-SNV skipped
- chr3_9729507_TTTC_T: indel/non-SNV skipped
- chr3_10132069_GGTGA_TGTGA: indel/non-SNV skipped
- chr3_38134321_CCTT_C: indel/non-SNV skipped
- chr3_50212506_AC_GC: indel/non-SNV skipped
- chr3_50212509_CCT_C: indel/non-SNV skipped
- chr3_50212623_TG_T: indel/non-SNV skipped
- chr3_112326110_GA_G: indel/non-SNV skipped
- chr3_121001117_CT_C: indel/non-SNV skipped
- chr3_170857379_CAGAA_C: indel/non-SNV skipped
- chr3_170857387_AAG_A: indel/non-SNV skipped
- chr4_17964571_AT_A: indel/non-SNV skipped
- chr4_78870915_CT_C: indel/non-SNV skipped
- chr4_78871027_A_AT: indel/non-SNV skipped
- chr5_132097548_ACCT_A: indel/non-SNV skipped
- chr6_18244880_ATTCT_A: indel/non-SNV skipped
- chr6_44136666_TA_T: indel/non-SNV skipped
- chr6_44136667_AT_TT: indel/non-SNV skipped
- chr6_44136671_T_TA: indel/non-SNV skipped
- chr6_44136787_C_T: no delta_PSI row
- chr6_64289134_CTATT_ATATT: indel/non-SNV skipped
- chr6_89511389_AT_GT: indel/non-SNV skipped
- chr6_135509048_G_GT: indel/non-SNV skipped
- chr6_135509056_GT_G: indel/non-SNV skipped
- chr6_142704860_C_CT: indel/non-SNV skipped
- chr7_5972518_TAAA_T: indel/non-SNV skipped
- chr7_126341826_TGAA_T: indel/non-SNV skipped
- chr8_69442816_ATTG_A: indel/non-SNV skipped
- chr9_134369773_CT_C: indel/non-SNV skipped
- chr9_136274005_TG_T: indel/non-SNV skipped
- chr9_139749166_CG_C: indel/non-SNV skipped
- chr10_70145873_GCTGA_G: indel/non-SNV skipped
- chr11_32414340_GA_G: indel/non-SNV skipped
- chr11_65387770_GTC_G: indel/non-SNV skipped
- chr11_65387907_TC_T: indel/non-SNV skipped
- chr11_72611387_AT_A: indel/non-SNV skipped
- chr12_10015077_AAAATG_A: indel/non-SNV skipped
- chr12_56566844_TG_T: indel/non-SNV skipped
- chr12_64017928_GC_G: indel/non-SNV skipped
- chr12_64017943_TA_CA: indel/non-SNV skipped
- chr12_96063947_TGTTA_T: indel/non-SNV skipped
- chr12_96063973_GA_G: indel/non-SNV skipped
- chr13_49775314_CAT_C: indel/non-SNV skipped
- chr14_62546072_TAAAAG_T: indel/non-SNV skipped
- chr14_92477350_ACTTCT_A: indel/non-SNV skipped
- chr15_66735593_AC_A: indel/non-SNV skipped
- chr15_66735597_GTC_G: indel/non-SNV skipped
- chr15_66735631_TG_T: indel/non-SNV skipped
- chr15_66735704_GT_CT: indel/non-SNV skipped
- chr16_160511_CACCT_C: indel/non-SNV skipped
- chr16_160652_TC_T: indel/non-SNV skipped
- chr16_1515237_TG_T: indel/non-SNV skipped
- chr16_1515255_ACCC_A: indel/non-SNV skipped
- chr16_1515359_CATG_C: indel/non-SNV skipped
- chr16_67690681_CCT_C: indel/non-SNV skipped
- chr16_89291216_TGTG_T: indel/non-SNV skipped
- chr17_19449762_TG_T: indel/non-SNV skipped
- chr17_29634960_CAG_C: indel/non-SNV skipped
- chr17_48541139_T_TC: indel/non-SNV skipped
- chr17_48541165_CT_C: indel/non-SNV skipped
- chr18_20596743_TCTC_T: indel/non-SNV skipped
- chr18_20596783_TC_T: indel/non-SNV skipped
- chr18_20596839_AGAG_A: indel/non-SNV skipped
- chr18_20596845_GAGA_G: indel/non-SNV skipped
- chr18_20596855_CTGCT_C: indel/non-SNV skipped
- chr18_23615786_TATA_T: indel/non-SNV skipped
- chr18_66367726_TAAA_T: indel/non-SNV skipped
- chr18_66367761_AAC_A: indel/non-SNV skipped
- chr18_66367773_AT_A: indel/non-SNV skipped
- chr19_6822380_CG_AG: indel/non-SNV skipped
- chr19_19746486_CAG_C: indel/non-SNV skipped
- chr19_37961230_CAA_C: indel/non-SNV skipped
- chr21_15538666_A_AG: indel/non-SNV skipped
- chr21_15538707_CA_C: indel/non-SNV skipped
- chr21_15538797_CACA_C: indel/non-SNV skipped
- chr21_15538815_AG_GG: indel/non-SNV skipped
- chr21_15538818_TG_T: indel/non-SNV skipped
- chrX_44910937_CTT_CTTT: indel/non-SNV skipped
- chrX_44911051_T_A: no delta_PSI row
