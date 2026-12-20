# Does adding a redox compound to riboflavin improve the result?

20 December 2026. **Of five pairings, only one exceeded both single agents by more than 15 µm in both lines.** That pairing used N-acetylcysteine amide (NACA). It improved a morphology measure in a transporter disorder. This contrast was identified after inspecting the panels. Whether it aids conversion of B2 or physiological activity in WWOX is an open question.

Two related studies used motor neurons derived from induced pluripotent stem cells with SLC52A2 deficiency. The line labels and variant pairs agree in their Methods. Treat the two reports as overlapping biological material. Comparisons are within each panel. Do not rank partners across experiments, which differ in exposure windows, baseline lengths and treatment schedules.

## Increment over both single agents

Each pair of numbers below is the approximate change in mean neurite length (µm) for the first and second lines, respectively. All values are LEGEND estimates from bar heights. The authors did not provide these contrasts or their uncertainty.

| Partner | Pair minus B2 | Pair minus partner | Pair minus better single agent |
|---|---:|---:|---:|
| NACA, study 1 | +22 / +16 | +17 / +16 | +17 / +16 |
| Ascorbate, study 2 | −26 / −9 | +6 / −4 | −26 / −9 |
| CoQ10, study 2 | −26 / −11 | +2 / +2 | −26 / −11 |
| Idebenone, study 2 | −84 / −13 | −40 / −4 | −84 / −13 |
| EPI-743, study 2 | +8 / +5 | +2 / −14 | +2 / −14 |

**Study 1.** Niceforo et al., [PMID 33468503, Fig. 6C–D and treatment Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC7927654/), use the abbreviation NAC. The specific reagent is [A0737, N-acetylcysteine amide](https://www.sigmaaldrich.com/CA/en/product/sigma/a0737). The single-agent Methods specify the amide and shorten the name for the combination. Colasuonno et al. explicitly identify A0737 in the combined arm of their [companion study, PMID 33317017](https://pmc.ncbi.nlm.nih.gov/articles/PMC7763948/). No separate ordinary acetylcysteine comparison was identified in these experiments.

The combination differs from simple addition of the two length increments by about −9 and −2 µm. If each agent instead closes a constant fraction of the distance still remaining to the untreated control, the deviations are both below 1 µm in absolute value. These models give different descriptive answers for the same bars. They provide no test of synergy. In panel D the corresponding additive contrasts for the relative βIII-tubulin/ACTB transcript measure are positive (about +0.28 and +0.14 on the plotted scale). A stronger marker response need not imply a proportionately stronger structural response. The morphology assay used that marker to visualize neurites, selecting fully visible cells. The two readouts may depend on the same staining or differentiation state. Figure 7B used ionomycin. Activity-evoked transmission remains unmeasured by that test.

**Study 2.** Marioli et al., [PMID 33036493, Fig. 3, §§2.3–2.4 and 4.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7582490/). EPI-743 (vatiquinone) illustrates why the second comparator matters. Both combinations look favorable against B2 in isolation, but in the second line the pair is below EPI-743 alone. The first-line drop for idebenone plus riboflavin agrees in direction with the text. The CoQ10 reagent is ubiquinone. It cannot resolve the response to reduced ubiquinol. Differences in solvent, schedule and viability are alternative explanations. The plotted significance markers compare with control or untreated cells and do not test the interaction. The second study's calcium traces in Fig. 4B do not include a combination.

## What would justify another compound

The practical comparison in WWOX would retain adequate background nutrition and ask whether adding either agent helps more than the other alone. If a redox partner improves function while labelled FMN and FAD formation remain unchanged, keep a separate redox explanation. Preserve evoked output, viability, glutamate balance and recovery in addition to morphology. Document whether the defect involves reduced glutathione synthesis, FAD-dependent recycling or NADPH supply. A net change in GSH alone cannot resolve these. The [existing WWOX comparisons](../redox_balance_20261216/README.md) disagree across preparations at the transcript level. Include ordinary NAC separately if that is the compound of interest. Interchanging the amide and the parent would lose the pharmacological question.

## Analysis audit

[Script](paired_arms.py) and [analysis output](paired_arms.tsv). The original figures are CC BY 4.0, credited above. Inputs are the [Fig. 6 JPEG](https://pmc-oa-opendata.s3.amazonaws.com/PMC7927654.1/dmm-14-046391-g6.jpg) and [full PDF, p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC7582490.1/PMC7582490.1.pdf). Use the exact files with their basenames in one directory and PyMuPDF 1.28.2. The script checks the hashes and reuses the [earlier Fig. 6C digitization](../continuous_compounds/riboflavin/neurites.tsv), verifying the bar heights against the source before reading panels 6D and 3.

```sh
python3 -B paired_arms.py INPUT_FOLDER | cmp - paired_arms.tsv
```

The four group means are U (untreated), B (B2), P (partner), C (combination). H denotes the untreated control. The additive residual is C − B − P + U. The second residual is C − H + (H − B)(H − P)/(H − U), interpretable only if H is an appropriate reference. One-pixel changes in all four bars can shift the additive residual by up to 4.57 µm and 1.51 µm in the respective figures. This illustrative sensitivity addresses neither biological uncertainty nor all image error. Small differences should not guide a decision. Figure 6C reports three experiments and Fig. 3 reports four. Without joint experimental means we cannot estimate an interaction interval. Neurites, pixels and repeated panels do not create independent biological replicates.
