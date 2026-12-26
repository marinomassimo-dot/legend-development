# WOREE | Can composition or delayed maturation imitate a mitochondrial bottleneck?

26 December 2026 · Research review 11 · [NNT versus NADK2](nnt.md) · [Carrier comparison](decisions.md) · [Ranking](../resilience_combinations/README.md)

**Decision.** Reduce confidence that the organoid contrast identifies a mitochondrial NAD⁺ transport defect. Retain the nicotinamide–pyruvate comparison for measured slow recovery. Separate NAD entry, formation of mitochondrial NADP, recycling to NADPH and use of pyruvate by PDH. A result at any one step cannot confirm all four.

## The simplest alternatives

**Observed target.** In [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), PMID 34268881, four KO versus two retained WT libraries in one background, bulk geometric CPM folds are NNT 1.163, NADK2 0.694, PGD 0.873, SLC2A1 2.633 and SLC25A51 0.973. A four-gene neuronal reference is 0.695. Thus NADK2 by itself follows that reference closely. [Component results](pooltransfer_organoid.tsv)

**Fixed-stage mixture.** In [GSE99951](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE99951), PMID 28817799, the within-line ratio NNT/NADK2 in HepaCAM-enriched relative to Thy1-enriched samples was 0.174, 0.262 and 0.326 in three approximate windows. A uniform shift toward these glial profiles at any one stage lowers the ratio, whereas the organoid contrast is 1.675. These summaries divide gene medians. One group in each comparison has just one library. [NCBI Gene 133686](https://www.ncbi.nlm.nih.gov/gene/133686) identifies the older NADKD1 symbol. MCART1 denotes SLC25A51. [Reference](pooltransfer_reference.tsv) · [Grid](pooltransfer_mix.tsv)

**Age alternative.** In four H9 libraries from [GSE118697](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE118697), PMID 36202854, one month versus five months, identity and depth matched, NNT/NADK2 increased 4.215 in GAD-enriched and 2.666 in VGLUT-enriched cells. The direction is compatible with younger cells. However, NNT itself was lower (0.751 and 0.589) and PGD higher (1.773 and 1.849), both opposite the WWOX organoid comparison. SLC2A1 was higher in both. The ratio rose largely because of low early NADK2, with a minimum detection weight of only 1.71 in the VGLUT comparison. After excluding more glial and precursor signals, GAD NNT switches to 1.643 and the minimum early NADK2 detection weight drops below one. Stringent VGLUT matching even moves PGD to 0.933 with only 16 shared units. Age, library and capture remain linked. These are comparison profiles from a different model. [Age](pooltransfer_age.tsv) · [Sensitivity](pooltransfer_check.tsv) · [Details](pooltransfer_detail.tsv)

## Challenge the mixture model before attributing a mechanism

**Bound.** For positive denominator abundance, the ratio in a mixture is a weighted mean of reference ratios with weights proportional to denominator contribution. The maximum possible fold between any two mixtures is the highest reference ratio divided by the lowest. SLC2A1/NADK2 was 3.792 in WWOX organoids (single omissions 3.397–4.094). Across the six stage and fraction medians, the maximum was 2.344. Across the 15 individual reference libraries in that same line, it rose to 9.451. A strong-looking exclusion therefore depends on summarising the reference. [Bounds](pooltransfer_bound.tsv) · [Stage grid](pooltransfer_broad.tsv)

**Joint fit.** We then allowed a different mixture of every available profile in each arm. The target panel was NNT, NADK2, PGD, SLC2A1, SYN1, SNAP25, SYT1 and MAP2. Each target fold must lie within a chosen multiplicative factor in either direction. The comparison uses the same gene across mixtures, so constant gene-specific length factors cancel. Cell state, library normalization and protocol effects need not cancel.

| Reference for both mixtures | Factor 1.10 | Factor 1.20 | Factor 1.30 |
|---|---|---|---|
| Six median profiles within one line | Excluded | Excluded | Excluded |
| Fifteen profiles within that line | Excluded | Excluded | Possible |
| All 22 profiles with the same line shares in both arms | Excluded | Excluded | Possible |
| All 22 profiles with unrestricted line shares | Possible | Possible | Possible |

These are feasibility checks at fixed total reference weight. The bounds are illustrative tolerances, without sampling inference. The two-gene NNT and NADK2 fit alone is possible even at 1.10 in every reference set. The unrestricted eight-gene example assigns one two-profile line about 62% of KO and 2% of control weight. This cannot literally reconstruct a single-line experiment. The wider reference tests how readily a different cell state might imitate its signature. The matched-line model still allows different profiles and ages within lines. [Joint results with free-scale sensitivity](pooltransfer_hull.tsv) · [Example](pooltransfer_witness.tsv) · [Line weights](pooltransfer_shares.tsv)

**Out-of-panel check.** The same unrestricted example predicts CKB 3.257 and PYCR1 3.483 against 0.780 and 0.662 observed. Refitting including both excluded a 1.10 fit, even with a free overall scale. A 1.20 fit exists. These genes were selected after inspecting residuals. This is a stress test, with no prospective validation. No fit establishes composition as the cause. An exclusion only holds for these references, which lack many relevant cell states. [Additional genes](pooltransfer_additional.tsv) · [Refit](pooltransfer_refit.tsv)

## Does perturbing the mitochondrial NAD carrier recreate the contrast?

**Carrier intervention.** In [GSE343456](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE343456), PMID 42575457, baseline SLC25A51 knockdown in SH-SY5Y cells lowered both NNT and NADK2 to about 0.61 of their respective controls. The ratio of mean within-library NNT/NADK2 ratios was 0.994. Overexpression gave 1.053. Under MPP⁺ the ratios diverged to 1.205 and 0.644. The two corresponding control arms alone differed by 1.253 under stress. SLC2A1 after knockdown was 1.096 at baseline and 1.342 under stress. Three libraries per arm, transformed cells, distinct constructs and the [annotation caveat](decisions.md) all restrict transfer. This weakens simple carrier attribution while leaving a stress interaction open. No evidence here of a drug effect. [Carrier](pooltransfer_carrier.tsv)

**Biochemical separation.** In non-neural cells, NNT depletion reduced mitochondrial NADPH without reproducing the lipoylation defect of NADK2 depletion. Mitochondria-targeted NAD kinase restored lipoylation in the latter context. NAC, glutathione ethyl ester, Trolox and exogenous lipoic acid did not ([PMID 40258949](https://pmc.ncbi.nlm.nih.gov/articles/PMC12331256/), Figs. 2e, 3a–k and Extended Data Fig. 3). Proline could restore proliferation despite impaired NADP synthesis and failed to restore the oxidant readout ([PMID 33833463](https://pmc.ncbi.nlm.nih.gov/articles/PMC9210447/), Extended Data Figs. 1i and 5d–g). In a separate human neuron model, an increase in NADK2 was coupled to proline and collagen responses under tau exposure ([PMID 42304136](https://pmc.ncbi.nlm.nih.gov/articles/PMC13272107/), Figs. 1–2). No directional claim about WOREE follows from these models.

**Neural limit.** Even profound Nadk2 disruption in mice produced selective progressive cerebellar Purkinje loss. The authors did not observe widespread hippocampal or cortical degeneration on their limited survey ([PMID 35796562](https://pmc.ncbi.nlm.nih.gov/articles/PMC9703942/), Fig. 3E–H and adjacent Results). This does not exclude biochemical or functional impairment.

**Decision test.** Resolve maturity and local cell composition in independent WWOX backgrounds. If NAD loading restores the matrix NAD pool yet NADP(H) remains small, check NADK2 activity. If matrix NADP(H) recovers but pyruvate oxidation remains low, distinguish matrix entry, inhibitory PDH phosphorylation and lipoylated DLAT relative to total DLAT. A second-train benefit must survive matched firing and substrate delivery. NAC plus pyruvate remains a comparator for separate thiol and fuel deficits. If verified lipoylation loss is dominant, do not suppose that either partner bypasses it.

## Reproduction

Use the [public spheroid and H9 cache](nrfwindow.md) and [external carrier matrices](decisions.md) from the [public replay root](pgd.md). D points to this directory. OUT should be empty. The carrier reader extends perturb.py with HGNC identifiers. Source passages and panels were queried selectively. Atlas topic NADK2, revision 511cebaf, was used for navigation.

```sh
python3 -B "$D/pooltransfer.py" "$CACHE" age external "$OUT"
python3 -B "$D/pooltransfer_check.py" age "$OUT"
python3 -B "$D/pooltransfer_bound.py" "$CACHE" "$OUT"
python3 -B "$D/pooltransfer_hull.py" "$CACHE" "$OUT"
```

[Main analysis](pooltransfer.py) · [Exclusions](pooltransfer_check.py) · [Ratio bound](pooltransfer_bound.py) · [Feasibility](pooltransfer_hull.py). The last script tests linear inequalities on nonnegative RNA mixtures. A feasible result is checked against the actual folds. A positive separating margin excludes every mixture by a nonnegative combination of the inequalities. Iteration limits are reported as undetermined. All comparisons reuse their original experiment families.
