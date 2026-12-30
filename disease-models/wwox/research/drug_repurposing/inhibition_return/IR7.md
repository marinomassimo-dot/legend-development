# IR7 · A normal response to diffuse GABA can miss a postsynaptic problem

**Decision.** Add synaptic receptor location to the competing explanations. A small synaptic response with a retained response to diffuse GABA cannot identify a shortage of transmitter. The RNA comparison does not justify naming LHFPL4 deficiency as the WWOX mechanism.

[Question before analysis](receptor_design.md) · [bulk](receptor_bulk.tsv) · [pooled nuclei](receptor_pools.tsv) · [postnatal mosaic](receptor_mosaic.tsv) · [co-detection](receptor_joint.tsv) · [analysis](receptors.py)

## 1. Localization versus availability

In a different mouse model, [Yamasaki et al., Fig. 8B–J](https://pmc.ncbi.nlm.nih.gov/articles/PMC5347473/) examined hippocampal CA1 following perturbation of Lhfpl4. The two guides reduced evoked inhibitory currents by about 40% and 60% (control 7 neurons from 4 animals, guides 12/5 and 13/5). The paired-pulse ratio at 50 ms did not show a resolved change. Miniature event frequency fell by about 90% without a resolved amplitude decrease (5/3, 5/3, 6/4). Bath GABA responses did not show a resolved difference (4/4, 6/3, 7/4). Reduced receptor puncta and these functional contrasts can coexist. The readouts came from different samples and a small bath-current comparison cannot establish equivalence.

[Davenport et al., Figs. 3E–F, 6B and 7A–C](https://pmc.ncbi.nlm.nih.gov/articles/PMC5640807/) provide an independent perturbation. Cultured neurons retained detectable surface delivery while clustering was disrupted. Fast miniature current amplitude in CA1 pyramidal cells was 141.9 versus 22.3 pA (18/14 cells), frequency 2.86 versus 0.10 Hz (18/18 cells), with tonic current preserved or slightly increased. These experiments show why a global agonist response and event frequency fail to localize a defect. They do not identify a WWOX lesion. The extreme miniature loss also differs from the more modest spontaneous frequency difference in Wwox mutants.

[Mouse hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) and [human cerebral organoid](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) ratios below are means of within-library normalized amounts in loss versus reference. Coding proxies use the same release 92 annotation as IR1. Human observations are gene-level bulk counts scaled by library sum. The neural denominator is Map2, Tubb3 and Rbfox3. The receptor denominator is Gabra1, Gabrb2 and Gabrg2. The complex is Lhfpl4, Nlgn2 and Gabrg2. The alternative is Gabra2, Arhgef9 and Gphn. Sums give more weight to abundant transcripts, and shared genes prevent independent replication.

| Material | Libraries loss/control | Lhfpl4 | Relative to neural markers | Relative to receptors (omit one library) | Complex | Alternative |
|---|---:|---:|---:|---:|---:|---:|
| P17 neuronal loss, hippocampus | 3/2 | 0.535 | 0.622 | 0.861 (0.699–1.055) | 0.680 | 0.747 |
| P17 neuronal loss, cortex | 3/4 | 0.883 | 0.877 | 0.865 (0.780–1.140) | 0.800 | 0.899 |
| Organoids | 4/2 | 0.855 | 1.035 | 1.389 (1.193–1.662) | 0.961 | 0.806 |

The hippocampal receptor sum is itself 0.600. In organoids the receptor sum is 0.611, driven in part by GABRB2. The native GABRA2 control counts are both zero and the four loss estimates are 1.998, 7.139, 0 and 0. No individual GABRA2 ratio is estimable. [Adult P47T hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) is 0.964 for Lhfpl4. Changing cell composition, genotype and stage limit transport.

## 2. An attempted falsification in excitatory cells

In [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), the strict subtype match retains 221 control and 150 loss excitatory-enriched hippocampal nuclei with effective common weight 123 per group. Lhfpl4 has 74 and 48 unweighted UMIs in 61 and 40 nuclei. The weighted depth-normalized ratio is 0.769, relative to neural transcripts 0.756 and relative to receptors 0.800. Relaxing the non-neural marker exclusions gives 0.917 by depth. Joint detection of Lhfpl4, Nlgn2 and Gabrg2 occurs in just 7 and 5 nuclei in the strict match. One pool per genotype means no animal-level test. Nuclear co-detection cannot establish complex assembly.

In the [independent postnatal mosaic screen](https://cells.ucsc.edu/?ds=whole-brain-perturb), use the same source, batch, group, subclass and five depth strata as [IR2](IR2.md). Columns compare guide-assigned cells with non-targeting and safe-targeting controls respectively. Alternative depth strata and single-litter omissions are related sensitivity checks.

| Excitatory population | Assigned retained / mice / litters | Wwox | Lhfpl4 | Lhfpl4 omission range, both controls | Complex | Alternative |
|---|---:|---:|---:|---:|---:|---:|
| Cortex | 407/67/8 | 0.965 / 0.983 | 1.043 / 1.071 | 1.017–1.081 | 0.996 / 0.996 | 0.987 / 0.972 |
| Hippocampus | 101/40/8 | 0.794 / 0.727 | 0.935 / 0.995 | 0.894–1.091 | 0.960 / 1.008 | 1.047 / 1.085 |

The proposed cross-model threshold fails. Cortical Wwox RNA barely differs, so the apparent rise is weak counterevidence against a complete loss. Hippocampus is more informative with 44 Wwox and 111 Lhfpl4 counts in targeted cells, yet Lhfpl4 is above 1 against both controls without depth stratification. The cell assignment, survivor bias and intact surroundings remain substantial limits. Focus on the function present at the inhibitory contact rather than a specific transcript.

## 3. Could the detector turn gain loss into fewer events?

[Design](censor_design.md) · [code](censor.py) · [curve estimates](censor_curve.tsv) · [bounds](censor_bounds.tsv) · [threshold model](censor_model.tsv)

[Bretón et al., Fig. 4G–H, Results and detection methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/) report 57.3 ± 31.0 versus 27.5 ± 19.4 pA and 10.3 ± 11.5 versus 8.4 ± 10.0 Hz. Superficial pyramidal neurons, control 14 cells/7 animals and neuronal Wwox loss 9/5, see the subgroup caveat in [IR1](IR1.md). The authors used KCl internally at −70 mV, filtering, a criterion of four filtered standard deviations and visual matching. A single absolute threshold in pA is unknown. The reported frequency distribution need not equal total events divided by recording time. The difference in frequency cannot be equated with an 18.4% loss of vesicles.

**A quantitative challenge to pure censoring.** Suppose every event is scaled by the same factor and a fixed fraction r of the largest original events remains detectable. If the reported dispersions are event-level SDs on comparable data, the full control variance must be at least r times the variance of its retained subset. Its retained mean is at least the overall mean. Scaling preserves coefficients of variation. Consequently CV(control) ≥ √r × CV(loss). At r = 8.4/10.3 the lower bound is 0.637, yet the reported ratio is 0.541. Using these summaries as exact moments would require r ≤ 0.588. This rejects the conjunction of assumptions in that illustration. Per-cell pooling, variable gain, unequal noise, event overlap and ambiguity in the frequency statistic can all break it.

**Adversarial check on the graph.** Read the [public Fig. 4 raster](https://pmc-oa-opendata.s3.amazonaws.com/PMC8609180.1/gr4.jpg) at its published resolution. The negative amplitude axis in h1 places large events at low cumulative probability. At each of 17 fractions p from 0.10 to 0.90 compare loss magnitude with g times the control magnitude at r p. Without censoring, a common g of 0.488 gives an RMS residual of 1.73 pA. At r = 0.816, g = 0.437 gives 2.20 pA. Allowing one pixel in either dimension nominally separates the explanations at the plotted origin. Moving that origin by just one pixel, using the middle 60% or allowing two pixels makes both compatible. These are geometric comparisons of one figure, with no independent sampling unit per point. Small omitted tails can dominate SD. There is no reliable classification from these curves alone.

For a lognormal distribution fitted to the two conditional means and control SD, an illustrative common cutoff of 10 pA retains 95.4% at unchanged underlying rate. At 15 pA the same calculation retains 72.1%. Scaling the cutoff with amplitude gives 100%. Forcing a match to the frequency ratio at 10 pA produces SDs of 45.6 and 19.1 pA. None of these hypothetical cutoffs was measured. The critical missing data are per-cell observation time, detected and rejected events, background and threshold, and the linkage from cells to animals.

## 4. What would change the comparison?

Hold local input, native reversal, membrane state and timing in view. Intact terminal arrival with less GABA per arrival and preserved response at the contacted patch would support a transmitter comparison. Preserved GABA at the contact with a smaller local response, retained diffuse current and unchanged reversal favors a receptor availability or positioning question. Local uptake, synaptic geometry and desensitization remain rivals. A changing reversal despite matched local response conductance favors the ionic branch. Compare suppression of unwanted responses and preservation of timed useful output in each case.

This qualifies the proposed comparison of a synaptic response with global agonist response. Without the local check, that comparison can prioritize glutamine for the wrong reason. It also cannot promote ganaxolone from a tonic response alone. A loss of responsive synaptic receptors could limit one route while leaving another available. No tested correction of these specific defects in WWOX was identified.

## Conclusion and next questions

Keep the loss of inhibitory amplitude as a measured clue. Neither simple censoring nor a lower transmitter release rate is identified by the frequency ratio. The strategic change is to separate synaptic positioning and local occupancy from global sensitivity. A fresh perspective stressed the same-event reversal and time-window problem. Prior discussion was visible. Retain the single and paired orders.

1. Does a public WWOX functional measurement already resolve local reversal versus conductance, including after a pulse?
2. Which external observation discriminates postsynaptic shifts from reduced terminal output under native ion conditions?
3. Can increasing GABA-mediated current prolong recovery or degrade informative responses despite early gain?
4. Which existing pharmacological comparator has the closest measured link to the missing functional endpoint?
