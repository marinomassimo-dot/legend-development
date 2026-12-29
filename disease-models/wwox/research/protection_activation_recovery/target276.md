# Cycle 276 · Recruiting the inhibitory neuron and delivering inhibition

[Plan](plan276.md) · [Starting questions](split275.md#next-four) · Atlas at 91f436593, finding:par-pre275. The important distinction is between a neuron that receives weak excitation and one that cannot respond to current. Evidence below spans separate preparations. There is no paired Wwox experiment establishing this sequence.

## 1. Transcript sensitivity

**Hippocampal reversal.** In [P17 neuronal deletion](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), retained-intron annotated Slc4a8 TPM contributes on average 39.5% in controls and 20.3% in deletion samples, whereas processed-transcript Slc4a10 contributes 43.7% and 50.8%. Summing the TPM estimates then comparing the within-library ratio gives 0.829 of control, against 1.261 for coding transcripts. Weighting each transcript by its deposited effective length instead gives 1.273 and 1.279. Leaving out the dominant coding Slc4a8 transcript ENSMUST00000023776 changes the coding ratio to 0.723. Effective length weighting approximates a fragment contribution. Neither that operation nor removing an annotated transcript measures splicing or reconstructs counts.

**Cortical persistence.** In [S-KO cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), the coding ratio is 0.516 by TPM or 0.500 with effective-length weighting. Slc4a10 processed transcripts account for 21.1% versus 41.7% of the total by mean within-library fractions. The direction survives all five estimable coding transcript omissions (0.240–0.557 by TPM). Dropping ENSMUST00000023776 leaves a zero in at least one library. This unresolved omission matters. The affected region with a stable sign has no matched nuclear analysis here.

## 2. Which cells?

**Excitatory nuclei.** In [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) hippocampal nuclei with overlapping depth, marker detection and cell-state indicators, Slc4a8 goes from 45.0 to 37.0 weighted UMI per million and Slc4a10 from 390.4 to 525.5. The ratio of their folds is 0.612 (1,300 control and 1,159 deletion nuclei on support, shared weight 868). Taking ratios of pooled weighted counts gives 0.574, detection fractions 0.825. Across five gate definitions and three depth grids the mean per-nucleus normalized ratio is 0.599–0.665. This argues against a broad neuron-versus-glia mixture as the sole arithmetic explanation for the nuclear result. Nuclear RNA can retain immature transcripts. The matched estimate cannot overrule the opposing coding contrast in whole tissue.

**Unresolved source.** With five depth bands and exact marker patterns, the inhibitory ratio is 0.435, yet only 16 versus 6 numerator UMIs remain. Under a strict gate one mutant UMI remains. Astrocyte-enriched nuclei give 1.724 with 14 versus 22 numerator UMIs. In oligodendroglial gates even the sign changes. No assignment to PV cells or opposite compensatory response in glia. There is one pooled matrix per genotype, within the same study family as the tissue. There are no independent animals for inference in this analysis.

## 3. What disappears on adjustment?

**Composition challenge.** For the ten repeated tags of [P47T forebrain](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), regress each tag's three-region average log2 ratio on genotype plus the log contrasts (SYN1, SNAP25, SYT1, MAP2)/(DCX, SOX11) and (SLC17A7, SLC17A6)/(GAD1, GAD2, SLC32A1), geometric means each side. The estimate moves from 0.702 to 0.972 with single-tag omissions of 0.793–1.353. But **the control and mutant convex hulls in these two marker dimensions do not intersect**. Even exact mixtures of the observed controls cannot reproduce a mixture of the mutants. The adjusted contrast depends on extrapolation.

Removing Slc17a6 alone restores overlap and yields 0.739 (0.666–0.805). Removing Slc32a1 alone leaves no overlap and gives 1.019. These sensitivity checks were chosen after seeing the initial fit. Seven tags across four regions are too fragile for a fuller model. With sex added to the primary markers, omitting one tag gives estimates of 0.425–7.685. A marker might track a mediating change in transmission, maturation or composition. RNA at the site of collection does not identify a distant presynaptic projection. Verify Slc17a6 itself before treating this as a change in afferent identity.

## 4. A higher second-to-first ratio can conceal weaker second excitation

**Connection-specific evidence.** In rat layer 4 barrel cortex [PMID 27522071, analysis methods, Tables 1–2 and Fig. 4](https://academic.oup.com/cercor/article/27/9/4411/3056421), inhibitory-cell rheobase was 338.9 versus 366.1 pA (n = 18, no significance annotation). Under adenosine the first excitatory response in interneurons went from 2.67 to 0.96 mV, failure rate from 1.4% to 15% (n = 18 for failures), yet the ratio of the second to first response rose from 0.94 to 1.13 (n = 19 connections). The reverse connection changed much less in amplitude (−2.35 to −2.10 mV). This is one family with [the earlier input comparison](preserved.md).

**Absolute bound.** For first amplitude X and ratio R within each connection, second amplitude is XR. Its sample average differs from mean(X) × mean(R) by the within-sample covariance. Its magnitude of deviation is bounded by SD(X) × SD(R), conservatively omitting the (n−1)/n factor for sample SD. Methods specify mean ± SD and a 10 Hz pair. Assume the amplitude and ratio rows use the same pairs and the same first PSP definition including handling of failures. Allow ±0.005 on each printed input, including quantities given at finer precision. No distribution or zero covariance assumption is needed.

| Connection | n | Baseline possible mean second magnitude, mV | Adenosine possible mean, mV | Largest change consistent with these summaries |
|---|---:|---:|---:|---:|
| Excitatory → inhibitory | 19 | 1.938–3.082 | 0.764–1.405 | −0.532 mV |
| Excitatory → excitatory | 28 | 1.106–1.433 | 0.499–1.046 | −0.060 mV |
| Inhibitory → excitatory | 19 | 1.679–2.269 | 1.500–1.860 | +0.180 mV |
| Inhibitory → inhibitory | 7 | 0.923–1.074 | 0.906–1.009 | +0.086 mV |

The first row has an upper ratio of 0.726 after rounding outward. The interval constrains the published sample under the stated assumptions. It is not a confidence interval. Under mismatched denominators, or if uncertainties were standard errors, this conclusion would not follow. Overlap in the last two rows leaves the direction open. The sign of inhibitory voltages has been inverted for this table. It cannot establish inhibition of a downstream spike.

**Projection challenge.** Mouse thalamocortical input to layer 4 showed 81 ± 4% and 78 ± 3% EPSC suppression in inhibitory and excitatory targets respectively (7 vs 3 cells, between-type p = 0.75) in [PMID 16343787, Fig. 3A](https://pmc.ncbi.nlm.nih.gov/articles/PMC3698575/). This small study cannot establish equivalence. With a lower challenge EPSC still fell 43% (n = 8) without a resolved resistance change. Fig. 5 shows pharmacological reversibility through A1. Different preparation, concentration and endpoint. Neither study identifies a PV-specific disease mechanism.

**Decision.** Match actual upstream volleys and directly driven firing. If both target types lose excitation, check common afferent drive before proposing a PV-specific intervention. If direct firing recovers and late restraint does not, measure absolute second input and inhibitory output per arriving spike. Include no-input events and excess delayed firing. Keep AUT00206 (experimental drug) with creatine or with pyruvate on hold pending this separation. An isolated increase in the paired-pulse ratio cannot advance a combination. No treatment inference.

## Replay

From repository root with the pinned inputs in [275](split275.md), run the four scripts with the output directory as their sole argument. NumPy, SciPy and xlrd are required. [Transcript classes](branch276.py) yield [contributions](parts276.tsv), [omissions](omit276.tsv) and [bounds](bound276.tsv). [Nuclei](nucleus276.py) uses the [existing marker definitions](../drug_repurposing/redox_lipid_recovery_20261225/replay.py), excludes mixed calls, requires at least 500 UMIs and two or three markers and weights each common stratum by its smaller arm. The state check adds Dcx-or-Sox11, Calb1, Prox1, Wfs1 and Grik4 detection. [Nuclear results](nucleus276.tsv). [Tag regression](markers276.py) checks convex overlap by linear programming. [All specifications](markers276.tsv). [Paired response calculation](pulse276.py) also includes sample-SD and contrary SEM conventions. [All bounds](pulse276.tsv). Targeted article passages and tabulated results, no new whole-paper reads.

## Next four

1. Does a previous positive input leave an afterpotential in Pvalb cells that differs from excitatory and Sst cells once actual work is matched?
2. Can the available recordings distinguish a genuine voltage recovery from a drifting baseline or a spike near the end of the command?
3. Is the apparent Slc17a6 dependence reproduced within neuronal data and distinct from other markers of cell state?
4. Which modulator or metabolic partner could restore useful recruitment if the target is common afferent drive rather than an intrinsic PV current?
