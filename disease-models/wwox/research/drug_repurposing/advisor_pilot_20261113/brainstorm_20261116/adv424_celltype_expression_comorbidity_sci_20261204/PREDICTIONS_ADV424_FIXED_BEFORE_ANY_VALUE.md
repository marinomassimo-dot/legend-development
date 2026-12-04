# ADV-424 predictions, fixed before any WWOX/Wwox expression value was read (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class and public aggregates only; no dose, no individual detail.
Written after: the duplicate check by content (ADV-147, ADV-179, ADV-241, ADV-369, ADV-419 and
`analysis/wwox_subfield_celltype_expression_20260922.md`) and after a route probe that read only HTTP status and size, no gene value.

## What is already held (by content, 2026-12-04)
- ADV-147: human FETAL CORTEX lineage detection (UCSC cortex-dev, 4,261 cells): not retina, optic nerve, hypothalamus, brainstem.
- `wwox_subfield_celltype_expression_20260922.md`: hippocampal/cortical subfield and neuron-class statements, second-hand through a review of DropViz/Allen; HPA, Allen, Hipposeq, GTEx per-cell routes were egress-blocked in September 2026. Today (probe) HPA json, UCSC, CELLxGENE and GEO answer HTTP 200.
- ADV-419: no cell-type-resolved datum for the four tissues; oligodendrocyte lineage "not queried".
So the four-tissue cell-type table is not held; the window proceeds.

## Two explanations (what the table could separate)
- H-broad: Wwox/WWOX is a broadly expressed, moderate-level gene; every major cell class of each tissue shows detection within a factor of about 2 of the best class. A tissue-restricted knockout would then be uninformative about "where", and expression cannot name a cell type.
- H-restricted: expression is concentrated in a few classes (e.g. photoreceptors or ganglion cells in retina; oligodendrocyte lineage in optic nerve; specific neuron classes in hypothalamus). Then a restricted knockout should target those classes.
Predicted observable: H-broad gives a max/min detection ratio across classes below 3 inside a tissue; H-restricted gives a ratio of 3 or more with a biologically contiguous top class.
Counterexample to H-broad: one class below one third of the top class with adequate cells (n >= 100 per class).
Neither hypothesis tests function: detection is not necessity, and low detection is not absence of function.

## Predictions (probability; outcome filled in the result file)
- P1 (80%): at least one open route returns a per-cell-type table (detection or mean) for each of retina and hypothalamus, in at least one species. Brainstem/sleep nuclei and optic nerve: 50% each.
- P2 (70%): H-broad holds in retina, i.e. no class below one third of the top class (n >= 100).
- P3 (60%): in the oligodendrocyte lineage, precursor/newly-formed classes have detection at least equal to mature oligodendrocytes (consistent with a lineage-stage rather than mature-myelin role).
- P4 (65%): in retina, Muller glia and/or ganglion/amacrine classes are not the lowest classes; rod photoreceptors are at or below the median because of low-depth, high-abundance transcript dominance.
- P5 (60%): in hypothalamus, neuronal classes show higher detection than non-neuronal classes (depth confound acknowledged; not corrected unless stated).
- P6 (95%): no table here distinguishes a direct role from expression everywhere; it can only name candidate cell types.
- P7 (55%): mouse and human tables agree on the direction of the oligodendrocyte-lineage ordering where both exist.
Each figure in the result is labelled COMPUTED HERE or QUOTED, with sheet/figure/panel/row, replicate unit (cells, nuclei, samples, donors) and species beside it.
