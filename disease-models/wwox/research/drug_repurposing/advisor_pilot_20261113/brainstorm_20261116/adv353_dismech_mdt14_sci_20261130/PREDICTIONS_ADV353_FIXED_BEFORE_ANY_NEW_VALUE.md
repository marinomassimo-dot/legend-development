# ADV-353: lists, criteria and predictions fixed before any new value (SCI, 2026-11-30)

Hypothesis level. Not medical advice. Reference genotype class only. Not blind to: the external report MDT_14 (read with dose-pattern lines withheld), ADV-351, ADV-352, and the primary literature read before this file was written.

## Already computed, therefore not predicted

All nine genes of the assignment (Cyp46a1, Nr1h2, Nr1h3, Apoe, Abca1, Abcg1, Ldlr, Srebf2, Myrf) already have bulk values for the five contrasts in `../adv351_dismech_mdt11_sci_20261129/results/gene_effects_bulk.tsv` (the assignment expected four of them to be missing; they are not). Cyp46a1, Apoe, Abca1, Ldlr, Srebf2 and Myrf also have per-class nuclear values in `nuclei_named_genes.tsv` there. Those are reused, not predicted.

## New values

Per-class nuclear detection fraction and mean log1p(counts per 1e4) for **Nr1h2, Nr1h3, Abcg1** in GSE158684 (mouse hippocampus; one pool per arm; descriptive only), under both assignment rules R1 and R2 of `adv351_reproduce.py`. Classes: excitatory, dentate granule, inhibitory, astrocyte, OPC, committed/newly formed, oligodendrocyte (microglia reported beside).

## Criterion

A class "moves" for a gene if the detection fraction differs between arms by at least 0.05 in the same direction under both R1 and R2. A gene with control detection below 0.10 in a class is "not interpretable" there. No p value from nuclei is used as inference.

## Predictions

1. Nr1h2 (LXR beta): lower detection in knockout excitatory and astrocyte nuclei (the Srebf2 pattern); not moving in OPC or oligodendrocyte nuclei.
2. Nr1h3 (LXR alpha): control detection below 0.10 in most neuronal and lineage classes, so not interpretable there; if anything readable, microglia.
3. Abcg1: higher detection in knockout excitatory and microglia nuclei (the export-genes-up-in-nuclei pattern of ADV-351); no readable movement in the oligodendrocyte lineage.
4. No class will show a pattern that bulk and nuclei agree on for the export arm (bulk mouse down, nuclei mixed or up).

## The direction-of-effect question, fixed before analysis

Question: with synthesis-gene RNA lower in five bulk contrasts, would raising CYP46A1 turnover help or hurt lipid supply to myelin?

- **Explanation A (helps):** the limit is mobilisation. Extra 24S-hydroxycholesterol activates LXR in glia, raising ApoE/ABCA1-mediated transfer, and neuronal synthesis rises to replace what leaves, so supply to oligodendrocytes increases.
- **Explanation B (hurts or does nothing):** the limit is production or the oligodendrocyte itself. CYP46A1 removes cholesterol from neurons and 24S-hydroxycholesterol leaves the brain; if synthesis cannot compensate, local sterol falls, and oligodendrocytes that make their own cholesterol gain nothing from neuronal turnover.
- **Predicted observable that separates them:** in Wwox-deficient tissue exposed to a CYP46A1 activator, per animal: brain lathosterol or desmosterol (synthesis response), total brain cholesterol, 24S-hydroxycholesterol, ABCA1 and ApoE protein, and sterol content of purified myelin or Olig2-positive cells. A gives raised synthesis marker, preserved total cholesterol, raised ABCA1 and ApoE and unchanged or raised myelin sterol; B gives raised 24S-hydroxycholesterol without a matching synthesis marker, or lower cholesterol, without a myelin gain.
- **Counterexample to A:** a model in which an activator raises 24S-hydroxycholesterol and myelin does not improve although LXR targets rise.
- **Counterexample to B:** a model with reduced synthesis in which a CYP46A1 activator improves myelin.

## Seizure arm, fixed before analysis

24S-hydroxycholesterol is a positive NMDA-receptor modulator, and the neocortical bursting reported in neuron-specific Wwox loss needs NMDA-receptor activity (CLAIM 021 wave note). Two explanations: (i) raising 24S-hydroxycholesterol adds to the NMDA-dependent recurrence; (ii) the added pool is too small, or acts on receptor populations that do not drive the burst, or other effects of the activator dominate. Observable: D-APV-sensitive late response and burst rate in Wwox-null slices with exogenous 24S-hydroxycholesterol or after activator exposure, with measured tissue 24S-hydroxycholesterol. Counterexample to (i): bursting unchanged or reduced with a verified rise in 24S-hydroxycholesterol.
