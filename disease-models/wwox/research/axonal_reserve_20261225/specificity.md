# WOREE | Does the hippocampal signal identify the limiting step?

**Decision.** Preserve the question of an imbalance between energy buffering and mitochondrial cofactor supply. The initial result was unusually large in one screen. Its magnitude depends on the weighting and a sparse denominator. It cannot select creatine, identify SLC25A51 insufficiency or establish a period of vulnerability. An increase in the transcript ratio can result from entirely different biological changes.

## 1. Compare Wwox with other perturbations

**Empirical comparison.** [Shi et al., preprint, PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [public browser](https://cells.ucsc.edu/?ds=whole-brain-perturb). In hippocampal glutamatergic nuclei the Ckb/Nadk2 contrast with a Wwox guide is 1.609 against non-targeting controls and 1.792 against safe-targeting controls. Out of 1,946 other target labels, 1,855 had matched support across all eight litters. Among 840 with comparable weight (75–125 versus 100), 12 met or exceeded the first ratio, 11 the second and six both. Only one met the separate thresholds for higher Ckb and lower Nadk2 against each control. Widening the weight range to 50–150 gives 18 of 1,627 for both ratios. See [specificity](specificity.tsv).

**Do not read six out of 840 as a significance level.** We selected the genes, population and direction after inspecting Wwox results. Other perturbations have their own effects. They share control nuclei and do not have identical guide efficiency, anatomy or survival. Across 840 targets, 298 increased the ratio against both controls at any magnitude. Each target was matched to its own subset of controls. This comparison checks how unusual the observation is under one analysis, without estimating disease probability.

## 2. Try to make the explanation fail

**Dependence on weighting.** [Breakdown](decomposition.tsv). The original estimate weights expression per 10,000 nuclear UMIs. Pooling stratum-weighted raw counts gives more influence to larger libraries. Detection uses presence per nucleus regardless of positive count. The latter two retain the direction but substantially reduce the apparent separation.

| Measure | Wwox versus non-targeting | Wwox versus safe | Other targets equalling or exceeding both, out of 840 |
|---|---:|---:|---:|
| Ckb/Nadk2, per nucleus | 1.609 | 1.792 | 6 |
| Ckb/Nadk2, pooled counts | 1.283 | 1.542 | 34 |
| Ckb/Nadk2, detection | 1.309 | 1.438 | 23 |
| Nadk/Nadk2, per nucleus | 1.364 | 1.704 | 20 |
| Ckb/Nadk, per nucleus | 1.180 | 1.051 | 91 |
| Ckb/Nadk, pooled counts | 1.034 | 0.991 | 260 |

**A fragile attribution.** The Ckb contribution is small relative to cytosolic Nadk after pooling. Removing Ckb still leaves a Nadk/Nadk2 signal. For P17 state-matched excitatory nuclei the latter ratio is approximately 1.01, calculated from [the earlier values](transfer.tsv) 0.831/0.821. The P17 contrast is instead dominated by Ckb relative to both kinase transcripts. When the same litter is removed from every target, five to 35 peers reach both per-nucleus Ckb/Nadk2 thresholds. Only one does so in the full comparison and every omission. Leave-one checks retain the original matches.

**Age check.** Two implementations agree on the per-nucleus contrast. [P37 and P42](age.tsv) use separate litters, three versus five. Against non-targeting controls the ratio is 3.04 at P37 and 1.23 at P42. Pooled counts give 2.45 and 1.05. At P42 Ckb alone is 1.000 and 1.017 against the two controls. The P37 Wwox arm has only about seven weighted Nadk2 UMIs. Overall there are 37 unweighted guide-arm Nadk2 UMIs and approximately 36 after overlap weighting. Rounded age counts do not necessarily add to the rounded total. Age is confounded with litter and the comparison is cross-sectional. No developmental trajectory can be inferred.

## 3. Perturb the alternatives in the same data

**Rival explanations.** Before inspecting these other targets, we asked whether impairing the pyruvate and respiratory machinery would more consistently reproduce the signal than impairing ion handling. [All requested contrasts](probes.tsv) include measured RNA for the assigned target. The screen does not directly assign guides to Sarm1, Slc25a51, Nadk2 or Ckb. Neither group of alternative perturbations consistently recapitulates the Wwox pattern.

| Guide | Matched weight | Ckb/Nadk2 versus non-targeting and safe | Target RNA versus non-targeting and safe |
|---|---:|---:|---:|
| Wwox | 100 | 1.61 / 1.79 | 0.79 / 0.73 |
| Mecr | 84 | 0.98 / 1.16 | 0.96 / 0.87 |
| Dlat | 58 | 0.91 / 1.38 | 1.04 / 0.87 |
| Pdha1 | 77 | 0.79 / 0.70 | 0.86 / 0.85 |
| Mpc1 | 86 | 1.18 / 1.56 | 0.96 / 0.86 |
| Ndufs1 | 35 | 1.29 / 1.90 | 1.10 / 1.06 |
| Slc12a5 | 80 | 1.07 / 1.04 | 0.91 / 0.89 |
| Slc12a2 | 90 | 0.82 / 0.88 | 1.15 / 1.11 |
| Atp1a3 | 91 | 0.77 / 0.93 | 0.91 / 0.90 |

The strongest superficial resemblance against one control is Ndufs1, with only 35 units of overlap, 17 Nadk2 UMIs and no observed fall in its own transcript. Mpc1 reproduces the direction of the ratio despite lower Ckb. Slc12a5 increases Ckb but also Nadk2. Dlat and Ndufs1 fall outside the primary support range and are shown to avoid hiding low coverage. Genetic disruption need not lower nuclear RNA, and a guide assignment alone cannot verify functional loss. Absence of a similar pattern does not rule out a mechanism.

**Consequence for the compounds.** Keep [creatine and CK activity](translation.md) as separate questions. If loading increases starting PCr but leaves the second response poor at equal work, reduce confidence in a reserve-only explanation. If the pool starts normal, prioritize the [refill comparison](decisions.md). If replenishment fails despite restored mitochondrial NAD, measure mitochondrial NADP(H), pyruvate utilization and presynaptic versus postsynaptic function. Distinguish SARM1 activity from NAD synthesis and transport before combining mechanisms.

## Reproduction

Run after the [chloride check](translation.md) using the same verified inputs. No additional downloads. The script excludes unassigned and multiple labels, defines glutamatergic and hippocampal groups from deposited labels and matches separately by mouse, batch, predicted group, subregion, subclass and five pooled depth bands. Each stratum contributes the size of its smallest arm. Overlap weight is distinct from biological sample size. No offsets are added. Count ratios compare sums within the same matched support. The age script uses the published S3 mouse key and checks agreement with a second implementation.

```bash
for script in specificity decomposition age
do
    python3 -B "$D/$script.py" /tmp/wo-mosaic-cache "$OUT"
done
for file in probes.tsv specificity.tsv decomposition.tsv age.tsv
do
    cmp "$OUT/$file" "$D/$file"
done
```

All calculations reuse the earlier mouse experiment. The [external models](decisions.md) remain contradictory about transferability. No new animal, clinical or pharmacological observation is claimed.
