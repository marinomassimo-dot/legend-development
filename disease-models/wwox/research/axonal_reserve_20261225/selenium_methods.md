# WOREE | Interpreting a selective GPX1 signal

26 December 2026 · Reviews 45–54 · Public research · No clinical use

## Why the comparison changed

The initial interpretation was a possible selenium-sensitive bottleneck in cortical PV cells. The independent reading with Explore First 3.5 asked what would be seen if the same marker fell after an unrelated perturbation, if fewer membrane targets masked damage, or if antioxidant recovery competed with energy available to a receiving synapse. Keplero examined the selenium genetics and functional counterexamples. SCI_CODEX separated receptor maintenance from chloride transport and Galeno audited formulation, absorption and joint exposure. Targeted results, captions and abstracts are marked in each review. These were selective checks, without a claim of exhaustive full-paper review.

The public Atlas lookup for selenium at 2d92fae70 led to the [sodium selenite dossier](../drug_repurposing/continuous_compounds/sodium_selenite/README.md). Its warning about starting media and precursor lipid abundance motivated the ratio checks. The local starting point was 6a36dfabf, [review 39](recovery39.md) and [review 44](recovery44.md). Existing bulk and guide observations recur in these reviews. They count once. Map edges relate questions and findings, including contradictory observations.

## Samples and calculations

Use the [public cache guide](reserve_methods.md) and [previous matching notes](bridge_methods.md). The [public mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb) is one postnatal perturbation screen, [preprint](https://pubmed.ncbi.nlm.nih.gov/42039528/). Guide assignment does not verify protein loss. PV is the predicted 052 Pvalb Gaba subclass of isocortical inhibitory nuclei. OtherI excludes PV. E is predicted isocortical glutamatergic. Survival, stage and marker-dependent classification could affect group assignment. Wwox RNA relative to non-target was 0.763 in PV, 0.852 in otherI and 0.965 in E. Perturbation strength can mimic specificity.

- [Class table](selenium_classes.tsv). For each guide, require observations in all three arms within mouse, batch, predicted group, subclass and five RNA-depth bands. Match to the smallest count in each stratum. Ratios divide mean UMI per million by the corresponding non-target and safe-target means. Raw guide molecules precede weighting within common support. Omit ratios with any nonpositive arm. Guide UMI and mitochondrial fraction variants add one matching factor at a time. For Wwox PV the original 45 mice in eight litters give weight 98 per arm. Weight is a sum of within-stratum minima.
- [Litter sensitivity](selenium_litters.tsv). Average the two control means first. Omit one litter at a time with the original bands and weights held fixed. Detection columns sum the weights of positive nuclei. WX sums Selenow and Selenoh. Insert sums Pstk, Sepsecs, Secisbp2, Eefsec and Sephs2. PRX sums Prdx1, Prdx2, Prdx3, Prdx5 and Prdx6. GCL sums Gclc and Gclm. None is a validated functional score. Direct Gpx4 was unavailable by exact symbol in this feature index.
- [Four-arm check](selenium_common.tsv). Rematch Wwox against each named guide and the same two controls simultaneously. One, three and five pooled depth bands test the trade-off between support and depth balance. Within a row both folds share the arithmetic mean of the same two control estimates. The last two columns instead compare Wwox directly to the rival guide after each supported litter omission. Report the own-target readout again after restriction. Different rivals retain different nuclei. These post hoc comparisons share controls, so they cannot establish causal order or independent replication.
- [Bulk ratios](selenium_bulk.tsv) and [allocations](selenium_assignments.tsv). GSE158681 P17 Syn1 hippocampus 3 versus 2, GSE158682 Syn1 cortex 3 versus 4, GSE156243 single-line human organoids 4 versus 2. Mouse coding transcript TPM summed by symbol and human Salmon gene CPM. Ratio of geometric means after within-library division by the named reference. Four neuronal markers are SYN1, SNAP25, SYT1 and MAP2. Other mouse genotypes are sensitivity rows. Missing or nonpositive inputs yield NA. Release-specific annotation can remove symbols. The allocation counts use absolute log differences at fixed group sizes. They ignore family and batch dependencies and give descriptive resolution only. No multiplicity-adjusted test, cell composition correction or independent confirmatory cohort is claimed.

## Replay

Python 3 and NumPy. Prepare the public inputs in the earlier guides including the animal metadata and reference manifests. Set D to this directory, M to the mosaic cache and OUT to an existing empty directory. Run from the GEO cache containing files/. Additional public features are pinned in [the manifest](selenium.sha256). The second command reuses those inputs. Two local executions gave identical TSV bytes for all five tables.

```sh
python3 -B "$D/selenium.py" "$M" "$OUT"
python3 -B "$D/selenium_common.py" "$M" "$OUT"
python3 -B "$D/selenium_tissue.py" "$OUT"
```

[Decision history](selenium_decisions.tsv) is editorial. A stronger reason to run a discriminating comparison can coexist with uncertainty about its outcome. Neither ranking estimates therapeutic efficacy. Each edition recalculates both orders, keeping holds outside the ranked set.
