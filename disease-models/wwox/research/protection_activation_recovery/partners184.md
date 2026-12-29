# Which interneurons have access to reserve and which sustain inhibition?

Cycle 184 · Public research only · Strategy Lead, Keplero, SCI_CODEX and Galeno. First read and Explore First challenge. Targeted results and legends. No full-text reading credit. Atlas did not resolve par-es183 at 2cd4d2b26b09cb9f088e54b18d0bb6d360a273fe. Direct starting point [cycle 183](timing183.md), local revision 03d07f005.

**Decision.** Test the difference between recruiting an inhibitory cell and sustaining its output. The new data also suggest a contrast between cytosolic and mitochondrial creatine kinase. Its apparent exaggeration in the perturbed dataset depends heavily on the group with the least clear change in Wwox itself.

## 1 · Does the GluN1 insert identify a receptor partner?

**Reference support.** In [GSE115746](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE115746), 20,749 of the previous 22,625 labelled QC-passing neurons match exon columns by exact sample name. Exclude the other 1,876 from this analysis. They are missing here, never counted as zero. Within each area compare the same gene across Pvalb and Sst, dividing equally weighted donor means of exonic counts per million after pooling cells within each donor and subclass. At least five cells of each type per animal gives 32 paired donors in visual cortex and 17 in anterior lateral motor cortex. The [full grid](pairs184.tsv) includes minimum one and ten, plus comparisons with glutamatergic cells. [All available cells](classes184.tsv) show detection as well as mean expression. This is one background study across regions.

**Partner contrast.** Despite high Pvalb N1 inclusion, Pvalb/Sst RNA ratios are 0.72/0.70 for Grin1, 0.45/0.62 for Grin2a, 0.95/0.99 for Grin2b and 0.83/0.97 for Grin2d (visual/motor). In motor cortex Grin2d is higher in 8 and lower in 9 paired animals. An insert proportion is conditional on the gene being expressed. It does not specify the number or identity of surface channels. Expression across genes is not directly comparable without effective length and assay controls.

**Channel check.** In mouse prefrontal PV cells [PMID 37004850, Fig. 1C](https://pmc.ncbi.nlm.nih.gov/articles/PMC10524289/), DQP1105 reduced evoked current amplitude by about 40% without a resolved decay effect. In juvenile rat CA1 [PMID 34326063, Figs. 2D and 3D](https://pmc.ncbi.nlm.nih.gov/articles/PMC8362681/), GluN2A loss prolonged PV and SST decay, roughly 90 to 158 and 85 to 159 ms. These are different circuits and preparations. None measures N1 and partner occupancy on the same receptor. Compare current amplitude, tail and successful inhibitory recruitment separately.

## 2 · Two routes to meeting demand

**Reserve architecture.** In the same donor contrast Slc6a8 is 1.72/2.13, Ckb 1.79/2.07 and Ckmt1 0.75/0.71. Pvalb enrichment of the transporter and cytosolic enzyme does not extend to the mitochondrial enzyme. Ldhb is 2.08/2.31 and Ldha 0.56/0.51. Relative substrate preference cannot be assigned from reversible enzyme transcripts. The corresponding ratios in the matched mosaic control groups are 1.40, 2.05, 0.89, 2.60 and 0.54. These are independent reference contexts with different RNA capture and age.

**Channel availability.** Kcnj11 ratios are 2.08/1.72 but Abcc8 1.44/1.00. In the mosaic controls both are above one, 1.26 and 1.58. Kir6.2 and SUR1 RNA are insufficient to establish assembled KATP, ATP sensitivity, open probability or synaptic location. The high Cox6a2 contrast and low Elfn1 contrast are useful checks of class identity. Neither validates a fuel-by-channel interaction.

## 3 · Does the Wwox perturbation change the contrast?

**Target check.** [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · [public postnatal mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb). In isocortex, match the three single-guide groups within source mouse, batch, predicted group, subclass and depth fifth. Weight each stratum by its smallest group and average within mouse, then equally across 22 mice from eight litters with support for both subclasses. There are 48 Wwox-labelled PV and 28 SST profiles versus 2,767/1,174 and 492/222 non-target/safe-target controls. Wwox RNA relative to the mean of control arms is 0.736 in PV and 1.017 in SST. This includes just 54 and 30 target-arm Wwox UMIs. Neither status nor edit efficacy can be read from an individual RNA observation. The contrast is not a comparison of equally depleted cells.

**Opposing enzymes.** In the [matched table](paired184.tsv), each cell-class fold is divided by its counterpart to give a descriptive interaction. Ckb gives 1.021/0.745 = 1.371 and Ckmt1 0.922/1.284 = 0.718. Dropping one litter at a time gives 1.109–1.649 and 0.688–0.754. The apparent double contrast is about 1.91. Much of it comes from SST, where Wwox reduction is unresolved. The 68-gene panel, five matching choices and shared sources preclude treating robust directions as independent confirmations.

**Gating alternative.** Kcnj11 and Abcc8 interactions are 0.756 and 0.753. Both PV ratios are near one while the SST ratios are 1.348 and 1.281. Mpc1 gives 0.98 for the interaction, Mpc2 0.66 and Sirt3 0.78. Slc16a7 changes direction under matching alternatives with nine Wwox-group SST UMIs. The convergent channel pair warrants a background check alongside the opposing enzymes. A shared denominator, unequal perturbation or subtype mixture may account for both patterns.

## 4 · Which comparison would change the decision?

**Inhibitory efficacy.** [PMID 29311610, Results around Supplementary Fig. 13](https://www.nature.com/articles/s41467-017-02642-6) shows declining postsynaptic inhibitory amplitude during direct PV stimulation despite stable firing. Decline was similar in two 30-pulse sets five minutes apart. SST responses showed no such decline. This is compatible with release changes or postsynaptic desensitization, including in otherwise unperturbed tissue. A normal short-term depression curve must not become a disease endpoint.

**Supply test.** [PMID 32668809, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7407890/) supports a terminal GABA signal after glutamine in depolarized control tissue with dependence on Slc38a1. In gliotic CA1 [PMID 20418874, Figs. 3e and 5c](https://pmc.ncbi.nlm.nih.gov/articles/PMC3225960/) post-train amplitude reached 88.6% versus 57.5% of baseline without a comparable during-train rescue. In disinhibited cortex glutamine also restored epileptiform activity after blockade of glial synthesis [PMID 20107056, Fig. 4B](https://pmc.ncbi.nlm.nih.gov/articles/PMC2821093/). No late selective advantage or human brain co-exposure can be inferred.

**Compound decision.** Keep glutamine plus pyruvate as a conditional probe when spikes arrive but transmitter output fades. Compare with creatine plus pyruvate only if local reserve falls first. Separate first threshold, within-train inhibitory charge per verified spike, charge per command including recruitment failures, and next-train function against vehicle and both singles at matched excitatory demand. If extra GABA no longer suppresses firing, check native chloride before interpreting a metabolic effect. Keep the Kv3 comparison on hold. The receptor and firing evidence [PMID 29311610](https://pubmed.ncbi.nlm.nih.gov/29311610/) supplies a falsifier, not evidence that any pair works in WOREE.

## Replay

[Exon code](exon184.py) · [paired mosaic code](paired184.py) · [feature hashes](pool184.sha256). Python 3.11+, NumPy and xlrd. Use the same metadata as [cell183](cell183.py) and [GEO exon matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115746/suppl/GSE115746_cells_exon_counts.csv.gz). The compressed digest is checked by the script. Use [statecell](statecell.py), [guide metadata](guidemeta.sha256) and the [UCSC feature loader](public_features.py) for the public perturbation cache. No individual human records. Report aggregate quantities only.

```sh
python3 exon184.py "$EXON_CACHE" "$OUT"
python3 paired184.py "$MOSAIC_CACHE" "$OUT"
```

## Next questions

1. How unusual is the split between Ckb and Ckmt1 across unrelated perturbations of comparable size?
2. Do both channel partners still move together after allowing for the same sources and sparse counts?
3. Is either apparent interaction separable from subtype sampling or lack of a Wwox RNA shift in SST?
4. Which functional creatine or substrate result would favor a change in delivery over a change in demand?
