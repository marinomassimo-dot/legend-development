# WOREE | Can GABA mobilize creatine where it is made?

2026-12-27T04:19:05Z · Research cycle 73 · Public evidence · No clinical use

Separate a glial shuttle from neuronal release and ionic retention. Check if the cells most relevant for inhibition share a more direct constraint on glutathione synthesis.

Lead tested stage composition in a separate hippocampal model and compared cortical redox classes. Keplero looked for alternative sources, SCI_CODEX checked the anatomical and time scales and Galeno tested whether systemic exposure reaches the cell. The strongest simple alternative is that release and uptake change with firing independently of glial donation.

## A · Does the export signal survive maturation matching?

**The glial export contrast loses its direction when maturation enters the match.** In P17 hippocampal nuclei assigned to the oligodendroglial lineage, pooled Slc22a15 CPM loss to control was 1.627. Matching ten depth bands gave 1.495. Adding lineage markers and state flags gave 0.925 with only 3 control and 8 loss molecules on support. One pool per genotype. Marker selection can itself change support. The apparent elevation cannot identify increased export. [Raw](cycle73_classes.tsv) and [matched](cycle73_support.tsv) estimates. The corresponding Gatm and Gamt state ratios were 1.646 and 0.584. Test the stages independently before inferring accumulation of a precursor. [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/) · dataset only.

**Cortical and hippocampal transporter signals cannot be substituted.** Matched excitatory hippocampal nuclei gave Slc6a8 1.373 and Slc22a15 0.621. The inhibitory Slc6a8 ratio was 0.448 from 15 versus 4 molecules. P17 neuronal deletion differs from postnatal mosaic cortex in perturbation, region and sampling. The sparse inhibitory result warrants a separate uptake measurement. It does not overturn the cortical observation.  [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/) · dataset only.

## B · Can the putative donor receive the right signal?

**Early fast-spiking interneurons contact glial precursors.** In developing cortex the probability of connection to NG2 cells was 0.43 for fast-spiking versus 0.21 for other interneurons. Figures 1 and 2. A synaptic contact on a precursor does not measure GABA at the exchange surface of a mature cell.  [PMID 25902404](https://pubmed.ncbi.nlm.nih.gov/25902404/) · queried not full read.

**Creatine synthesis capacity and early contacts may peak in different cells.** At P14 in corpus callosum the Gamt reporter labelled about 4 percent of precursors, 17 percent of early myelinating cells and 95 percent of mature oligodendrocytes. Figure 2j–m. Different tissue from the cortical connectivity study. Reporter prevalence does not establish enzyme activity or exclude extrasynaptic communication.  [PMID 36732069](https://pubmed.ncbi.nlm.nih.gov/36732069/) · queried not full read.

**An extracellular transient gives no estimate of exchange at the donor membrane.** Representative local depolarization traces in rat motor cortex and striatum showed about 80 micromolar and 6 micromolar or no change respectively. The larger value is one tenth of the heterologous half-maximal concentration measured with prolonged exposure. Figure 5 and PMID 39792585 Figure 5. Peak concentration divided by EC50 is neither fractional transport nor an upper bound on a synaptic peak. The locations and times differ.  [PMID 31600528](https://pubmed.ncbi.nlm.nih.gov/31600528/) · queried not full read.

## C · Challenge both the source and the destination

**Evoked release already has a competing source.** In the same release workbook, the stimulated minus basal creatine increment averaged 0.086 in controls and 0.018 nmol/min in transporter loss preparations. An activity-linked extracellular signal could arise from the nerve terminal itself. Figure 5D. Reuse of the cycle 71 data, no additional replication. No demonstration of glial origin. [Calculations](cycle71_release.tsv). Require donor-specific carbon in recipient creatine and phosphocreatine. Distinguish transfer of a precursor and buffer-induced export. [PMID 38126335](https://pubmed.ncbi.nlm.nih.gov/38126335/) · dataset only.

**Systemic exposure can rise sharply while the missing transporter remains limiting.** After prolonged exposure in transporter-deficient mice plasma creatine rose 9.07-fold in knockouts, without demonstrable restoration of brain creatine. Figures 2C–D and 3A–B. Whole-body deficiency cannot locate a barrier versus cellular block. There is no established corresponding lesion in WOREE.  [PMID 42934368](https://pubmed.ncbi.nlm.nih.gov/42934368/) · queried not full read.

## D · Does synthesis of glutathione give a more direct clue?

**A lower synthesis to uptake transcript contrast is clearest in predicted Pvalb cells.** At five bands, the geometric mean of Gclc, Gclm and Gss guide folds divided by Slc1a1 fold was 0.755 for Pvalb, 0.847 for pooled GABA and 0.989 for glutamatergic profiles. Pvalb Gsr was 1.148 and Slc1a1 was 1.045. The same screen contributed to class selection. A synthesis versus recycling contrast in RNA motivates a flux comparison only. [Components](cycle72_supply.tsv) and [uncertainty](cycle73_redox.tsv). Pvalb coverage comprised 98 guide profiles from 45 mice and eight litters. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**The Pvalb estimate depends on abundance among expressing cells.** For Pvalb, omission of individual litters gave 0.702–0.787. The central 95 percent of fixed-support litter resamples was 0.606–0.849. Using detection instead gave 0.891 with a range of 0.682–1.006. Post hoc, eight litters, no family-wise correction. Sst showed 1.271 with a wide range. Test a shared animal contrast and other guide targets before favouring a particular class.  [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## Reproducibility and next questions

[P17 code](cycle73.py) takes an output directory from the project root and the same public inputs as cycle 62. [Cortical comparison](cycle73_redox.py) takes the cycle 72 cache and destination. Resample litters with replacement 20000 times with fixed matching, seed 20261227. Next test marker selection bias in glia, alternate methylation and guanidinoacetate mechanisms, specificity of the Pvalb signal and whether selective induction can add to a precursor.

## Decision and delivery review

Lower the priority of GABA-driven glial creatine release. Strengthen the question of synthesis versus recycling in Pvalb cells while retaining existing ranks.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + Creatine (supplement) | Stable | 13 → 13 | 3 → 3 (B) | High plasma exposure in a different transporter disorder did not restore brain levels. Check the recipient compartment without assuming that defect in WOREE. |
| Creatine (supplement) + Pyruvate (metabolic substrate) | Stable | 3 → 3 | 9 → 9 (C) | No evidence that a pyruvate partner restores brain entry if transport fails. |
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Strengthened | 1 → 1 | 3 → 3 (B) | A cell-class clue adds no evidence of joint exposure. Retain the delivery filter and the order comparison. |

[Decisions](cycle73_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.73.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.73.json)
