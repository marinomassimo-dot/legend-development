# WOREE | Is the limiting process shared?

Public research · Reviews 35–44 · 26 December 2026 · Research comparisons only

## Question and interpretation

The first reading favoured pairing thiol support with creatine if oxidative damage limits the energy buffer. A second reading with Explore First 3.5 asked whether either population average could survive without the other in the same mouse, whether restoring the enzyme can leave the pump impaired and whether the recipient can still translate GABA release into inhibition. Keplero evaluated CK reversibility and assay chemistry, SCI_CODEX evaluated recipient chloride and Galeno evaluated route and formulation. The public Atlas topic **CKB** at 2d92fae70 led to the age-sensitive Ckb/Nadk2 contrast in specificity.md. A sparse denominator there motivated direct component checks. Local b8ec741d4, [review 27](recovery27.md) and [review 34](recovery34.md) provide the comparison under challenge. Literature checks cover specific results, methods or abstracts as marked. Graph links connect questions. None establish causation.

## Reused samples and new calculations

Follow [the input guide](reserve_methods.md) for the public postnatal mosaic [UCSC study](https://cells.ucsc.edu/?ds=whole-brain-perturb), preprint [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/). The 45 mice in eight litters contribute a matched weight of 98 per arm in the standard cortical PV analysis. The weight is neither an animal count nor an independent replicate count. The other inhibitory class excludes the selected 052 Pvalb Gaba subclass. E denotes predicted isocortical glutamatergic cells. Guide assignment cannot verify Wwox protein depletion. Raw molecule counts are guide-arm UMIs before weighting on common support. Ratios divide mean UMI per million in the guide arm by the corresponding non-targeting and safe-targeting means. Missing rows include zero denominators or zero guide values. GPX4 was unavailable under the requested mouse screen symbol, so the GPX1 result cannot be extended to GPX4.

- [Class estimates](bridge_classes.tsv) use mouse, batch, predicted group and subclass, and five depth strata. Match anew after adding guide UMI or mitochondrial read fraction bands. The optional mitochondrial reference is the sum of Vdac1, Tomm20, Ndufs1, Cox4i1 and Sdha. It checks scaling, without measuring mitochondrial mass. GCL is Gclc plus Gclm. Synthesis also includes Gss.
- [Co-occurrence](bridge_pairs.tsv) compares each weighted arm within each supported mouse or litter. Both denotes the arithmetic mean of the two control arms. The lower count is strictly below the comparator. Ties are reported. The independence benchmark is the product of the two lower counts divided by the unit count. Fixed-margin tails randomly align signs, ignoring shared lineage and unequal precision. They are descriptive. An observed overlap close to expectation offers little evidence of coupling. It cannot prove independence.
- [Detection](bridge_detection.tsv) uses weighted positive detection in the same nucleus. The expected overlap sums products of weighted margins divided by weight in each depth band, separately for each arm. RNA detection cannot diagnose two low protein activities. [Filters](bridge_filters.tsv) refit after requiring detected Pvalb or fewer than two or zero detections among Aldh1l1, Aqp4, Slc1a3, Mbp, Plp1, C1qa, Apoe and Hbb-bs. This challenge can select on genuine biology, cell quality and depth as well as ambient RNA. It is not a validated purity filter.
- [Between classes](bridge_diff.tsv) compares additive guide effects over common litters weighted by the smaller support. Negative means a lower PV effect. Flipping each litter independently gives descriptive two-sided counts including ties. These require sign symmetry and independent litter contributions for formal inference. Check Wwox itself for differences in targeting.
- [Individual features](bridge_specificity.tsv) and [joint profiles](bridge_joint.tsv) apply the review 27 support rule for each other perturbed target. Refit after omitting a litter. At five depth bands, 1,118 other targets have support within 25% of Wwox and at least seven litters. For every target count the others at least as low in every coordinate against both controls. The as_isolated column counts other targets whose own count is at most that of Wwox. The no_lower column counts other targets with zero such neighbours. This corrects the interpretation of a rare intersection, without correcting for post hoc choice of features. Comparators include active perturbations. No population probability follows.
- [Tissue](bridge_bulk.tsv) and [label allocations](bridge_assignments.tsv) reuse GSE158681 and GSE158682 P17 neuronal deletion, 3 versus 2 and 3 versus 4 libraries, and GSE156243 single-line human organoids, 4 versus 2. Marker-normalized values use the within-library geometric mean of SYN1, SNAP25, SYT1 and MAP2. These are denominator tests. Do not equate bulk tissue with a PV assay or brain MRS with bouton measurements.

## Reproduce the nine public tables

Use Python 3 and NumPy. Prepare M and the GEO cache as in the input guide. D is the directory containing these scripts. OUT must be an existing empty directory. Run from the GEO cache root containing files/. New feature ranges are fetched only if missing. The [first manifest](bridge.sha256) and [second manifest](bridge_sensitivity.sha256) pin them. Ignore printed digests for comparison and compare the TSV files byte for byte. Finish the first command before running the specificity calculation.

```sh
python3 -B "$D/bridge.py" "$M" "$OUT"
python3 -B "$D/bridge_sensitivity.py" "$M" "$OUT"
python3 -B "$D/bridge_specificity.py" "$M" "$OUT"
python3 -B "$D/bridge_tissue.py" "$OUT"
```

[Decision history](bridge_decisions.tsv) is editorial and kept separately. Priorities reflect the value of testing a comparison. The same delivery rule is applied to every combination in every edition. Separate CNS evidence never implies joint brain exposure, efficacy or safety in children with WOREE.
