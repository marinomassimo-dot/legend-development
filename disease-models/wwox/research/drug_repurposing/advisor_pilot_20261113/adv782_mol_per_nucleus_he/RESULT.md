# ADV-782 (HE) · is the held MOL class mature per nucleus, or only by label?

**Question.** Same two GSE158684 hippocampal pools as ADV-780, same assignment (class sizes asserted: MOL 119 control and 94 KO, excitatory
1,596 and 1,262). Per-nucleus Plp1, Mbp and Mobp in KO against control MOL nuclei. None of the three is a classifier marker, so the label does not
use them (checked in code). Rules were written in the script header before the first run; step B is post hoc and labelled.
**Perimeter kept.** Held material only, read-only, no retrieval, no portfolio or ranking edit.

## Answer
**The KO MOL nuclei carry about 6 to 8 times less Plp1, Mbp and Mobp per nucleus than control MOL nuclei, and the numbers are not too sparse to
say so.** By the brief's decision rule the block-at-the-transition reading loses the one observation it rested on ("the mature pool is held") and is
withdrawn on that ground. **But the data do not support "graded maturation defect" either**; they fit a third reading better, that **the KO MOL label
contains many nuclei that are not mature oligodendrocytes by independent genes** (§3). The pre-registered rule printed "graded maturation defect
favoured" because it had two outcomes only; I report it and do not endorse it.

## 1 · Per-nucleus distributions (MOL nuclei; depth the same, median 2,451 KO against 2,442 control UMI)
| gene | arm | nuclei with 0 UMI | fraction above 0 | total UMI | median UMI (IQR) | pooled CPM |
|---|---|---|---|---|---|---|
| Plp1 | control (119) | 36 | 0.698 | 1,252 | 10 (0–18) | 3,164 |
| Plp1 | KO (94) | **73** | 0.223 | 143 | **0** (0–0) | 454 |
| Mbp | control | 18 | 0.849 | 1,465 | 10 (1–20) | 3,702 |
| Mbp | KO | **64** | 0.319 | 195 | **0** (0–1) | 619 |
| Mobp | control | 44 | 0.630 | 685 | 4 (0–10) | 1,731 |
| Mobp | KO | **87** | 0.075 | 70 | **0** (0–0) | 222 |
| Cnp (my fourth, also outside the classifier) | control | 73 | 0.387 | 83 | 0 (0–1) | 210 |
| Cnp | KO | 82 | 0.128 | 15 | 0 (0–0) | 48 |

| gene | log2 pooled CPM, KO over control (95 % CI) | P(KO nucleus > control nucleus), ties half | depth-stratified log2 |
|---|---|---|---|
| Plp1 | **−2.80** (−4.56, −1.78) | 0.23 (0.17, 0.29) | −2.86 |
| Mbp | **−2.58** (−4.32, −1.55) | 0.16 (0.11, 0.22) | −2.49 |
| Mobp | **−2.96** (−5.54, −1.80) | 0.22 (0.17, 0.27) | −2.81 |
| Cnp | −2.14 (−3.41, −1.18) | 0.36 (0.31, 0.42) | −2.16 |

Every interval lies below the smallest effect of interest I fixed in advance (1.5-fold, log2 0.585). The intervals resample **nuclei of one pool per
genotype**, so they are a lower bound on uncertainty, not an animal-level interval.

## 2 · Is it ambient RNA or a pool-wide offset?
Excitatory nuclei of the same pools carry the same transcripts as ambient RNA: Plp1 −0.67, Mbp −1.47, Mobp −1.42 log2 (KO over control). So
**part of the contrast is a pool offset**, and the rest is MOL-specific: MOL minus that ambient offset is −2.14, −1.11 and −1.54. Step B shows
the offset is not uniform: NFOL, COP, OPC, astrocytes and inhibitory nuclei fall by 1.5 to 4.5 log2 on Mbp and Mobp, while **MFOL does not** (Plp1
−0.10, Mbp −0.00, Mobp −0.68; 49 KO against 186 control nuclei). A pool-wide ambient shift would move MFOL too. MOL falls by 2.6 to 3.0.

## 3 · Which reading the numbers favour
- **Block reading ("the mature pool is held"):** not supported. The class is not held by the genes outside the classifier.
- **Graded maturation defect (MOL nuclei are immature but still MOL):** the gene result is what it predicts, but its converse check fails. Immature
  markers are **lower, not higher**, in KO MOL: Bcas1 log2 −2.88 (16 against 148 UMI; 87 of 94 KO nuclei at zero), Enpp6 −3.48 (3 against 42 UMI),
  and the MFOL classifier genes Mal −1.73 and Mog −2.87. An immature oligodendrocyte should gain these.
- **Third reading, better fitting: the KO MOL label is partly something else.** 56 of 94 KO MOL nuclei (59.6 %) have zero UMI of all three
  genes, against 12 of 119 (10.1 %) in control. Their classifier composite is lower (median 0.539, IQR 0.503–0.618, against 0.919, IQR 0.532–1.113) and the
  best competing class is astrocyte in 29 of 94 KO MOL nuclei, against MFOL in 63 of 119 control ones. The MOL composite uses Apod, Pmp22 and other genes
  that other cell types also express. This is Science's concern in a stronger form: the label may be held by a different population, not by a less
  mature one.
- **I cannot separate the second and third readings with these pools.** Both predict low Plp1, Mbp and Mobp. They differ on whether the nuclei are
  oligodendrocyte-lineage at all, which would need an identity measure independent of both the classifier and the genes tested.

**Strength.** The direction (KO MOL lower on all three genes) is firm at nucleus level and survives depth stratification. The interpretation is open.
Nothing is established about animals: one pool per genotype.

**Consequence for ADV-780, stated as an inference, not run:** if KO MOL members carry fewer class genes per nucleus, an expected value built from control
class vectors overstates their contribution, which is the direction of the uniform −0.78 residual. I did not test this.

## 4 · One line for RP-079
ADV-782: KO MOL nuclei carry ~6–8× less Plp1, Mbp and Mobp per nucleus than control MOL (log2 −2.6 to −3.0, all CIs below 0; 56 of 94 KO MOL nuclei have zero UMI of all three against 12 of 119), so "the mature pool is held" is a label statement, not a cell statement; immature markers are lower too, so a graded maturation defect is not shown either; one pool per genotype.

## Files
`mol_per_nucleus.py` (rules in header) with `results.json`; `mol_per_nucleus_B.py` (post hoc) with `results_B.json`. Run as `python3 -I <script>
<files dir> <this folder>`; both reproduce byte-identically. Bootstrap seed 20261221, 10,000 resamples.
