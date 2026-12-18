# Gene Compass 2.0 public validation

18 December 2026. Research software. This run tests retrieval, calibration and reproducibility. It supplies no treated WWOX arm. No compound earned a therapeutic designation here.

## What was locked

The [directions](screening.json) and [original cortical plan](../../../../disease-models/wwox/research/drug_repurposing/gene_compass_screen_20261215/plan.md) came from prior work. Development included diagnostic runs, prior knowledge of individual compounds and a counterexample in which all early-response genes fell. The final score requires the desired core direction and relative selectivity. This is a retrospective software validation. Prospective biological validation remains open.

The [replay guide](screening.md) describes the source files, filtering and commands. Python 3.12.3, NumPy 2.5.3 and h5py 3.16.0 were used. A second computation from the frozen input tables produced identical files. Use the same input basenames and versions for byte comparison. The following SHA-256 values identify the reference run.

| Artifact | SHA-256 |
|---|---|
| Direction plan | `74dfcf3e5e04ecaf7435304731ea5aa3d040243cdfc7584211ae74373387453c` |
| Plan, code and input lock | `c08fa1f7076e4177df37de122b7d8592a2648031878d1d7b187cad09406af856` |
| Output receipt | `e572e22e48a98eb2a8b6e0ac8e612be4edfc9d09800ccc890aeba28b67c689fa` |

## Coverage

| Source | Population | What could be ranked |
|---|---|---|
| [Mouse cortical RNA](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110256) | 218 exposure libraries and 9 controls | All three directions. One library per compound. |
| [LINCS phase I](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE92742) | 7,813 signatures, 3,530 perturbation IDs | Within NEU and NPC, axonal and partial plasticity projections. |
| [LINCS phase II](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE70138) | 2,165 signatures, 194 perturbation IDs | Same marker constraints. Repeated conditions carry one median vote. |
| [ReFRAME continuous](https://github.com/MaayanLab/PerturbSeqr/blob/1ce1c0b68bf63f624d62ba79355a52e444af3391/libraries/ginkgo-reframe/source-verification.json) | 12,377 chemical IDs in THP-1 | Complete inhibition core for 347, axonal for 91, complete plasticity plus all nine comparators for 4,985. No inference to neurons. |
| ReFRAME membership | 11,158 paired labels, 484 unpaired directions | Audit only. Same study, name collisions, missing directions and thresholds. |

The two LINCS sources yielded all 9,978 selected signatures. Of 184 genes, 16 are landmarks, 138 inferred and 30 unavailable or excluded. Only EGR1 is directly measured among the ten target genes. SLC32A1 is absent and inhibition is unscorable. NPAS4 is missing from the nine plasticity comparators. An axonal projection from inferred genes in NEU or NPC is particularly weak evidence about oligodendrocytes. In ReFRAME the reader uses the signed logFC layer. The main matrix contains adjusted probabilities. Missing expression and contrasts do not imply zero effect.

## Challenges

**Original assay.** Count headers and series metadata have a different order. Exact description and title matching reconstructed 227 identifiers. All 23,326 deposited shifts matched within rounding. The [published funnel](../../../../disease-models/wwox/research/drug_repurposing/gene_compass_screen_20261215/funnel.tsv) and the plasticity replay give 41 of 218 above the joint ARC/EGR1 magnitude threshold, 13 after selectivity, six after support, one after guards and zero robust hits. The lone primary pass survived three of nine single-vehicle omissions and failed both the alternative normalization and local reference. Omissions share samples. The sequencing prefix is a proxy. Matched-panel frequencies refer to the original core, not the new ordering. No clinical rank changes.

**Masked measurements.** In the same cortical study we used 882 detectable landmark symbols and hid all target and comparator symbols except EGR1 and FOS. We compared ridge reconstruction to 25 panels matched on abundance with the same two visible genes. Contiguous five-fold prediction recovered nine of the ten strongest raw minima and only three of ten selectivity margins. The control medians were nine and three. Holding out sequencing prefixes gave four margin overlaps versus a median of three, with nine of 25 controls equal or better. The vehicles are shared. This challenges the added value of reconstruction and does not validate the Broad inference model.

**Ordinary activity.** In [GSE102827](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE102827) we compared one hour of light to darkness in four bulk libraries per arm with matched inhibitor treatment. The untreated dark-only group was excluded. Arc and Egr1 increased by 2.436 and 3.544 in mean log2(1 + normalized CPM). Their minimum fell short of the nine-gene mean by 0.482. The margin stayed negative across all 16 one-library-per-arm omissions. Egr3 was recovered from the count files, with the conversion checked against 12,457 exact overlapping rows per library. This is a specificity example with unresolved animal linkage. It does not show generalization to every stimulus, lineage, developmental window or drug.

**Concordance.** The two LINCS sources had no literal dose overlap after identity and context checks. A separate sensitivity treated 10.0 um and 10 µM as the same nominal dose. It used the full InChIKey, same context, 24 h, program and coverage. Within each common roster we compared the median per condition. Dependencies between sources remain possible.

| Context and program | Shared structures | Spearman correlation | Common top ten | Opposite signs |
|---|---:|---:|---:|---:|
| NEU axonal | 49 | 0.034 | 2 | 26 |
| NEU plasticity | 49 | 0.085 | 4 | 16 |
| NPC axonal | 55 | 0.336 | 4 | 23 |
| NPC plasticity | 55 | −0.044 | 1 | 22 |

The weak ordering agreement argues for inspecting disagreements before pooling scores. A chemical present once in two contexts is still one chemical. The denominator here is the shared roster, distinct from either whole-library top ten.

## Decision and unresolved checks

Require independent functional evidence before assigning a direction to a candidate. For inhibition ask whether actual output per impulse improves. For axonal support distinguish myelin abundance from conduction and recovery under demand. For plasticity distinguish evoked information and recovery from nonspecific activation. Treat matched expression and deficit controls separately from composition changes. Cell type, stage, isoforms and reserve under repeated activity remain unresolved here. The GSH recovery and fast inhibitory transfer questions remain unscored. No article was newly certified as read in this software validation.

The principal failure caught in development was a relative score that could reward simultaneous suppression of both intended targets. Its regression fixture now requires absolute movement as well. A second failure was relying on the deposited target-only shift table for comparator genes. The raw replay now checks identities and every published target shift first. Future decisions should require a held-out response with both disease and reference arms, exposure metadata, a late readout, measured functional output and independent units.
