# Can an RNA profile identify the missing mechanism?

**Result.** In the cortical mosaic, transcript patterns fail a simple test of their ability to identify the altered target. A contrast between interneurons and excitatory neurons is worth preserving for cell selection. It cannot nominate a chloride potentiator. The same nuclei were used in earlier LEGEND comparisons. This is a new endpoint and a calibration control, not a replication.

## Can we recognize known labels without reading the targeted genes?

[Whole brain perturbation](https://cells.ucsc.edu/?ds=whole-brain-perturb), [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/), public expression and metadata with mouse-to-litter mapping in media-3.xlsx. Primary evidence here consists of the processed dataset. [Questions and prospective controls](plan.md), [panel](inputs.py), [matching and scoring](footprints.py). Each cell has an assigned guide target. Cell identity uses the author's predicted subclass, not a paired functional connection. Guide delivery, transcript reduction and biallelic protein loss are different.

Select mouse isocortical intratelencephalic classes 004–007, Pvalb 052 and Sst 053. Match within mouse, batch, subclass, five depth bands and three guide-UMI bands, with depth and guide bands defined separately within subclass. Each matched stratum must also contain both non-targeting and safe-targeting controls. Weight by overlap with the smaller available group. The resulting Pvalb Nptn ratio of 0.9372 against non-targeting independently reproduces the [earlier calculation](../protection_activation_recovery/precision311.md) on 95 cells. Weighted mean CPM refers to means of per-cell counts per million. See [eligibility](support.tsv), [litter sums](by_litter.tsv), [ratios](folds.tsv).

In the excitatory group the nine guide labels contribute 139–234 matched cells each across eight litters. Wwox has 220/250 cells, weight 218, 55 mice. Its **own** RNA ratio is 1.011 and 1.016 against the two controls. The same comparison against non-targeting gives 0.538 for Atp2b2 with its own guide, 0.597 for Gabrg2, 0.827 for Slc12a5, 0.981 for Slc12a2 and 1.065 for Gphn. A weak RNA response need not mean absent protein editing. It does limit transcript-based attribution.

For every four-litter reference set use only the other four litters to score profiles. For each of nine labels use the matched panel vector (label − control)/(label + control) by gene, with zero when both are zero. Predict the nearest reference by cosine or absolute distance. No label tuning. [All 70 splits](splits.tsv) reuse the same eight litters in both roles. The 630 decisions per row are correlated. Uniform guessing suggests 70 correct as an arithmetic benchmark, not a sampling distribution or a test of statistical significance.

| Exposure to targeted genes | Non-targeting, cosine | Safe-targeting, cosine | Non-targeting, absolute | Safe-targeting, absolute |
|---|---:|---:|---:|---:|
| Only the nine directly targeted transcripts | 275 | 276 | 246 | 240 |
| Full 28 genes | 203 | 188 | 154 | 145 |
| Remove all nine targeted transcripts | 40 | 66 | 59 | 73 |

[Label detail](recognition.tsv). Masked Wwox recognition was 1/70 and 0/70 for cosine across controls. Even a close alternative varied. With Wwox removed from the reference list, Gabbr2 was nearest in 23/70 splits with non-targeting controls. With safe-targeting controls Gphn led at 16/70. Removing the guide-count matching changed the overall masked cosine counts to 51 and 65. Such a comparison cannot assign a receptor, calcium pump or transporter to WWOX. Nptn lacks a matching perturbation label in this screen. This selected panel tests recognition among specific perturbations, not the general performance of transcriptomic classification.

## A contrast with a different sign in the two populations

Exploratory after viewing the screen. Slc12a2 (NKCC1) and Slc12a5 (KCC2) were measured in both cell classes. Define R as the fold of the first RNA divided by the fold of the second, comparing Wwox-labelled cells with their stratum controls. In [all supported cells](components.tsv), R against non-targeting is 0.770 in Pvalb versus 1.259 in intratelencephalic cells. Decompose each weighted mean as detection fraction times positive-conditional mean. These factors give 0.808 × 0.952 and 1.123 × 1.121 respectively. Against safe-targeting, 0.861 × 0.989 and 1.084 × 1.099. The initial impression that the result primarily reflected transcript quantity among expressing cells was wrong in Pvalb. Slc12a2 had only 52 UMIs in 35 positive cells among 95 Pvalb cells. In the 220 excitatory cells there were 317 UMIs. [Counts by subtype](composition.tsv), [positive-cell comparison](markers.tsv).

Require both classes from each mouse and average within mouse before pooling. Restrict to mice with shared support in both classes. Compute the ratio of the two population R values from their aggregate means. Reproduced the previous Nptn/Bsg interaction 0.83233 as a calculation control. New result from [paired.py](paired.py) and [strata.py](strata.py), with [matched output](paired.tsv), [single mouse omissions](influence.tsv) and [additional restrictions](common.tsv).

| Comparison | Mice | Pvalb R | Excitatory R | Pvalb / excitatory | Omit one litter |
|---|---:|---:|---:|---:|---:|
| Main, non-targeting | 41 | 0.723 | 1.284 | 0.563 | 0.437–0.659 |
| Main, safe-targeting | 41 | 0.808 | 1.205 | 0.671 | 0.488–0.803 |
| Match marker counts, non-targeting | 37 | 0.785 | 1.192 | 0.659 | 0.538–0.795 |
| Match marker counts, safe-targeting | 37 | 0.811 | 1.161 | 0.698 | 0.557–0.844 |
| Finer depth and marker counts, non-targeting | 25 | 0.561 | 1.056 | 0.531 | 0.385–0.707 |
| Finer depth and marker counts, safe-targeting | 25 | 1.069 | 1.014 | 1.055 | 0.740–1.246 |

Base non-targeting fold in Pvalb has numerator 0.817 and denominator 1.130. In excitatory cells the corresponding values are 1.273 and 0.992. Dropping one mouse gave interaction 0.502–0.617 and 0.609–0.723 under the two controls. Of 1,870 other labels with at least 20 shared mice, 43 and 114 respectively gave as low or lower interactions. This comparison shares controls and includes biological perturbations. It is not a null distribution. Using detection instead of abundance gave 289 and 497 comparably low values.

The marker restriction adds strata for 0, 1 or ≥2 of Pecam1, Cldn5, Flt1, Aqp4, Slc1a2, Aldh1l1, Mog and Plp1. These are flags, not proof of contamination. Excluding every flag failed to yield comparable paired groups. Weighted detection of Slc1a2 in the excitatory group was 97.2% versus 96.9% in its matched controls. Adding ten depth bands to the marker restriction exposes control dependence on the same retained mice. Narrower coverage need not represent a purer population. The numerator may include RNA not produced by the recorded neuron. Neither NKCC1 activity nor KCC2 abundance at the membrane, phosphorylation, cellular chloride or efficacy of OV350 follows. Confirm that the compartment selected for a chloride question is the intended recipient. A second site of action within an inhibitory neuron may have a different sign.
