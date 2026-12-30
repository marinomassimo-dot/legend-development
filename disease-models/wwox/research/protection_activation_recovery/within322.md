# Cycle 322 · Is residual Kv3.2 available to the cells that need Kv3.1?

**Hippocampal contrast.** In the [P17 neuronal deletion](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) lineage panel from [321](lineage321.md) the ratio of Kcnc1 to Kcnc2 is 0.585 times control with five depth bins and a minimum of 500 UMIs. Matching additionally on Sst detection gives 0.628. Adding the Dcx-or-Sox11 indicator gives 0.702 (52 controls, 33 deletion profiles on shared support, effective weight 28 per arm). The latter starts at 0.607 before restricting support, falls to 0.584 from selection and rises to 0.702 from reweighting. Neither Sst detection nor expression of two early markers fixes subtype identity. One pool per genotype, no population uncertainty estimate.

**Stress test.** Over three choices of depth bins and two minimum depths the Sst plus early-marker contrast ranges from 0.607 to 0.750. When Sst is undetected the five-bin contrast is 0.747. Among Sst hits alone it is 0.262 with shared weight just six and eight mutant Kcnc1 UMIs. In both of these separate subsets some specifications admit a reversal after dropping a single profile at fixed remaining relative weights. Consequently there is little support for selecting a preferentially affected subtype. The mixed population association survives the measured composition checks. Unobserved maturity, layer, network and selection effects remain.

**Transfer.** Compare a [different postnatal mosaic model](https://cells.ucsc.edu/?ds=whole-brain-perturb), isocortex only. With common support for Wwox guides and both comparison groups (non-target and safe-target), the [paired analysis](projected322.tsv) yields the following contrasts. The quotient is computed from group means, with equal weight per represented mouse in the last four columns and one litter omitted at a time for the range.

| Class and comparison | Guide profiles | Mice / litters | Kcnc1 | Kcnc2 | Kcnc1/Kcnc2 | Litter omissions |
|---|---:|---:|---:|---:|---:|---:|
| PV vs non-target | 95 | 44 / 8 | 1.006 | 1.040 | 0.967 | 0.898–0.999 |
| PV vs safe-target | 95 | 44 / 8 | 1.034 | 1.041 | 0.993 | 0.955–1.041 |
| SST vs non-target | 30 | 24 / 8 | 0.919 | 0.963 | 0.954 | 0.809–1.081 |
| SST vs safe-target | 30 | 24 / 8 | 0.881 | 1.066 | 0.827 | 0.713–0.943 |

In the last row equal weighting of litters gives 0.736, and excluding every detected glial or vascular flag moves the equal-mouse estimate to 0.928. The comparator matters. Both controls share the same Wwox profiles. Guide assignment cannot guarantee effective deletion, and the selected cell types may exclude the most perturbed states. Together these data weaken a general cell-autonomous PV transcript explanation for the P17 imbalance.

**Location.** [PMID 10531438](https://pmc.ncbi.nlm.nih.gov/articles/PMC6782929/) Table 1 and Fig. 7 show that Kv3.2 signal differs by cortical layer. In layers V–VI, 37 of 222 Kv3.2-positive cells were somatostatin-positive while 37 of 144 somatostatin-positive cells were Kv3.2-positive. At least four animals contributed to each labelling experiment. More Kcnc2 in a mixed population need not mean more compensatory current in the same PV axons.

**Directional limit.** [PMID 11124984](https://pmc.ncbi.nlm.nih.gov/articles/PMC6773003/) Table 1 and Figs. 6–7. In deep-layer fast-spiking cells Kv3.2 deletion decreased mean steady firing from 152.11 to 116.63 Hz and increased spike half-width from 0.74 to 0.94 ms (20 cells per group). In the superficial group, 134.47 vs 155.21 Hz and 0.78 vs 0.75 ms (10 per group) did not show a significant difference. No formal between-layer interaction is inferred. This tests the loss of Kv3.2 while Kv3.1 remains. The reciprocal rescue and modulation of residual subunits after Wwox deletion remain open.

**Decision.** A stable signal in surviving cortical PV cells and a lower Kcnc1/Kcnc2 ratio in mixed hippocampus can coexist. Measure spike width, initiation and late firing against layer- and subtype-matched controls. Distinguish an afferent input failure from loss of high-frequency capacity by direct recruitment, then compare terminal and target-cell responses per scheduled input. Verify the modulator increases late functional inhibition without reducing the first weak response or increasing principal-cell excitation. Keep AUT00206 and OV350 separate until there is also a residual, independently measured chloride problem.

[Code](within322.py) and [input manifest](residual322.sha256). From repository root run `python path/to/within322.py UCSC_CACHE OUT`. Use the prior [321](lineage321.md) inputs and the public [316](order316.md) cache, with the additional pinned Kcnc2 row from [311](precision311.md). [Within-panel table](within322.tsv) and [mosaic table](projected322.tsv) report restricted and reweighted contrasts and additional control definitions. Prior overlapping endpoints checked against the actual earlier rows. Ratios without denominators remain undefined. Targeted results, captions and primary tables, no full-paper claim.

## Next four

1. Does stronger Kv3 current carry a penalty for the first weak stimulus, axonal calcium or inhibition per successful spike?
2. Can the two roles be separated on publicly available healthy inhibitory pairs at near-threshold recruitment and across repeated inputs?
3. Is the apparent Kcnc1 versus Kcnc2 disparity seen in the other Wwox brain regions and in the milder missense model?
4. Which pharmacological comparison distinguishes a useful modulator from increased firing without improved control?
