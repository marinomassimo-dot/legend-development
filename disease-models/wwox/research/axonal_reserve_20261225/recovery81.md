# WOREE | Which interneurons carry the apparent reductase shift?

2026-12-27T05:54:44Z · Research cycle 81 · Public evidence · No clinical use

Compare the two sides of the bulk TXNRD1 to GSR signal under common support in the cortical Wwox mosaic. Distinguish cell identity, compensatory regulation and availability of a selenium-dependent enzyme.

Lead examined the same public mosaic using two guide controls. Keplero evaluated precursor versus neuronal dependence, SCI_CODEX checked functional compensation and Galeno evaluated selenium handling and the direct combination literature. Findings are exploratory. Each gene screen contributes one family of observations.

## A · Decompose the fraction by cell class

**An apparent reductase shift can be driven by Gsr.** Within predicted cortical Pvalb subclass 052 and five depth strata, Wwox guides versus the mean of two separately balanced controls gave Txnrd1 1.040 and Gsr 1.148. Their relative shift of 0.906 therefore does not require less Txnrd1. Gpx1 was 0.530 on only 23 guide molecules. 98 matched guide profiles and eight litters. This class excludes the separate chandelier label. Neither catalytic activity nor protein supply was measured. [Abundance and sensitivity](cycle81_supply.tsv) and [ratio of contrasts](cycle81_contrast.tsv). [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**The other inhibitory profiles show a different pattern.** Outside 052 in the GABA class, Txnrd1 was 0.644 on 55 guide molecules and Gsr 0.803. Txnrd1 was lower in each of eight litters, 0.693 versus non-target and 0.602 versus safe-target. Gpx1 was 1.049 on 28 molecules. Glutamatergic Txnrd1 was 1.064. The split is post hoc. Separate contrasts are not a formal interaction. Other GABA profiles mix cell types. There are insufficient astrocyte counts for a comparable conclusion. [Direction within each sampling level](cycle81_units.tsv). The 3, 5 and 10 depth-band estimates for other GABA Txnrd1 are 0.648, 0.644 and 0.653. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## B · Can activity increase the denominator?

**Activity itself can increase the glutathione recycling response.** Synaptic activity induced neuronal Gsr expression and glutathione reductase activity. Figure 3. This establishes an alternative explanation for higher Gsr. A WWOX-specific compensatory response or adequate substrate supply remains unverified.  [PMID 25854456](https://pubmed.ncbi.nlm.nih.gov/25854456/) · queried not full read.

**Protection can coexist with impaired evoked secretion.** Chronic Txnrd1 loss in mouse pancreatic beta cells increased Slc7a11 and Gclc expression and the glutathione pool. Oxidant sensitivity differed from acute inhibition while stimulus-evoked insulin secretion was impaired. Figures 2, 3 and 5–7. This non-neural counterexample separates redox compensation from secretory function. It cannot assign the direction of a synaptic effect.  [PMID 35873655](https://pubmed.ncbi.nlm.nih.gov/35873655/) · queried not full read.

## C · Is a selenium deficit required?

**Deletion timing and lineage change the apparent dependence.** Deleting Txnrd1 in neural and glial precursors disrupted cerebellar development. The postnatal neuron-specific deletion retained gross cerebellar size and foliation despite lower measured reductase activity. Figures 3–6. Timing and cell types change together. Gross structure does not measure inhibitory performance.  [PMID 18350150](https://pubmed.ncbi.nlm.nih.gov/18350150/) · queried not full read.

**Selenoprotein transcripts can miss a functional deficit.** A Secisbp2 perturbation impaired cytosolic GPx activity by about 43 percent and moderately reduced thioredoxin reductase activity despite preserved Txnrd1 RNA. Protein effects depended on sex. Figure 2 and expression results. A defect of selenocysteine incorporation is distinct from low dietary supply. No measurement of selenium deficiency in WOREE follows.  [PMID 24844465](https://pubmed.ncbi.nlm.nih.gov/24844465/) · queried not full read.

## D · When would induction and substrate provision be complementary?

**Sulforaphane and selenite jointly increase reductase activity in a liver cell line.** In HepG2 cells, selenite alone gave 2.1-fold protein and 4.8-fold activity. With sulforaphane the reported values were 5.5-fold and 13-fold. Inhibition of GSH synthesis reduced transcriptional induction. The assay concerns a tumour line. The ratio of activities does not establish pharmacological synergy in neurons or added recovery benefit. No neural delivery margin.  [PMID 12663510](https://pubmed.ncbi.nlm.nih.gov/12663510/) · abstract only.

**A selective reductase test requires residual GSH and NADPH.** A joint advantage would require an increase in active reductase over both components, reduced thioredoxin recovery, sufficient NADPH and a preserved second inhibitory response. Interneuron RNA alone cannot establish co-limitation. Improvement confined to a depletion model would restrict the claim to that starting state.  [PMID 12663510](https://pubmed.ncbi.nlm.nih.gov/12663510/) · abstract only.

## Reproducibility and next questions

[Code](cycle81.py) takes the cycle 72 public mosaic cache with the additional [features](cycle81.sha256) and an output path. Weights use the smaller stratum across the three arms within source mouse, batch, predicted group, subclass and depth. Omission checks remove litter contributions without redefining strata. Gpx4 was unavailable in this index. Next challenge the split in shared animals and across other guide targets before localizing a treatment hypothesis.

## Decision and delivery review

Add sulforaphane plus sodium selenite as a held mechanistic test. The subgroup contrast changes the experiment. It does not support a universal selenium limitation.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| Sodium selenite (trace element source, experimental comparison) + N-acetylcysteine (NAC) (medicine and supplement) | Stable | Hold → Hold | Hold → Hold (H) | No new evidence of an exposure deficit or of functional selenium incorporation in WWOX neurons. |
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Stable | 1 → 1 | 3 → 3 (B) | The new data do not establish joint exposure. Evaluate separately in neurons and glia. |
| Sulforaphane (supplement) + Sodium selenite (trace element source, experimental comparison) | New | New → Hold | New → Hold (H) | Hold. Human selenate data cannot substitute for joint sulforaphane and selenite exposure in the target cells. |

[Decisions](cycle81_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.81.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.81.json)
