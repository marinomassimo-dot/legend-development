# Cycle 102 · Pore editing, calcium entry and the risk of losing timely inhibition

**Question.** Does a relative shift in auxiliary subunits point to a calcium-permeable receptor in WWOX deficiency? Follow-up to [cycle 101](aux.md). We compared two explanations for an excessive calcium load. One is missing Q/R editing of Gria2. A second is failure to incorporate edited GluA2 in a channel. Neither is needed to explain a slow recovery if the defect is in local extrusion. Targeted results and legends only.

## 1 · Subpopulation and sparse detection

**Cell context.** In the P17 S hippocampal excitatory pool, matched Cacng8 nuclear RNA in mutant versus control was 0.714, 0.723 and 0.717 with five, ten and twenty depth bins respectively. At ten bins, the ratio decomposes into a 0.802 relative detection frequency and 0.902 relative mean abundance among detections under the same weighting. Cacng8 gave 0.510 in Prox1-detected nuclei versus 0.872 with neither Prox1 nor Wfs1 detected (overlap weights 258 and 494). Across the three bin counts the ranges were 0.478–0.521 and 0.846–0.915. The effect remained near 0.72 with or without detection of Dcx or Sox11. An area-specific difference is worth testing. Absence of marker detection does not define anatomy or remove maturity effects. These are sensitivity analyses of one pool per genotype.

## 2 · The discrepancy is not unique to γ8

**Reference check.** Relative to Gria1, estimates in matched excitatory nuclei versus bulk hippocampus were 0.585 versus 0.988 for Cacng8, 0.631 versus 0.919 for Dlg4, 0.698 versus 1.523 for Adarb1 and 0.965 versus 1.041 for Gria2. The change in the editase transcript even reverses direction across assays. Within the nuclear calculation Gria1 itself rose to 1.237 of control. This comparison mixes coding TPM in tissue with all captured nuclear counts, in [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684). No selectivity, editing rate or calcium permeability can be assigned from the ratio. [All estimates](sub_profiles.tsv).

## 3 · A direct check at two positions

**Q/R.** Across 120 million read-one sequences from ten animals we found 137/137 control and 186/186 P47T G among A or G signatures at the pore site. There was also one mutant T outside that denominator. No A was detected in either technical set. A widespread failure of editing at this position is disfavored in this specimen type. This is not a claim of complete editing in every neuron.

**R/G.** The combined, sex-balanced R/G fraction changed from 75.76% to 75.05% (−0.71 percentage points). Splitting by the adjacent cassette instead yielded +6.02 points on the flip path and −7.64 on flop. A post hoc within-animal flip-minus-flop contrast widened from 9.51 to 23.17 points. Removing any one animal left a difference of +9.95 to +17.37 points and 4/100 sex-preserving reassignments were at least as extreme. The first technical set alone gave +4.04 (61/100), the second +19.18 (6/100). This is a lead to challenge, with large technical sensitivity and multiple uncorrected contrasts. It could reflect cell mixtures rather than altered processing within a neuron.

**Limits.** [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) is adult P47T cortex. No equivalent nucleotide-level conclusion follows for neonatal null animals, human WOREE, hippocampal cells or PV interneurons. Each animal contributes two technical read sets. Reads are not independent animals. Counts measure exact central bases with 17 matching nucleotides per side, both orientations. No read quality filter, deduplication, allele phasing, genome-wide alignment or matched genomic DNA. The Q/R signature does not cross the following splice junction. It can include precursor RNA. R/G signatures span distinct following exons, without linking either to the Q/R call. Report A versus G separately from C and T. A rare abnormal population could be missed.

**Biological control.** In [mouse Adar2 deficiency, Table 1](https://huguenardlab.stanford.edu/205/brusa_and_higuchi.pdf#page=5), precursor and mature transcripts had different Q/R fractions. In [normal cortical PV neurons, Extended Data Figs. 1–3 and 7](https://www.nature.com/articles/s41586-024-08027-2), Q/R editing exceeded 95% across cell classes even though PV neurons contained less GluA2 protein. The [R/G site](https://pmc.ncbi.nlm.nih.gov/articles/PMC3553983/) is a separate activity-sensitive readout with regional coupling to splicing. Activity can therefore precede an RNA change.

## 4 · Protecting cells while preserving inhibition

**Counterexample.** [NASPM blockade, Figs. 1 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC2753516/) left 41% of fast-spiking interneuron EPSCs and 103% of principal cell EPSCs but only 11% of feedforward inhibition in a thalamocortical circuit. It blocked receptor current. It did not isolate the cost of calcium alone. In contrast, [sustained GluA2 expression, Extended Data Fig. 10](https://www.nature.com/articles/s41586-024-08027-2) increased PV firing in response to injected current. These experiments interrogate different parts of the circuit. Preserving a somatic spike does not guarantee timely afferent recruitment.

**Metabolic comparison.** [Rat spinal AMPA injury, Figs. 3–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3950966/) supports comparing creatine with pyruvate separately. Either preserved much of the motor performance with incomplete tissue protection. The local exposures began before injury. Adding a glutathione ester did not clearly improve on pyruvate. This is a challenge to automatic antioxidant complementarity. It did not test NAC or the creatine pair. [Related respiratory work](https://pubmed.ncbi.nlm.nih.gov/27090876/) is part of the same model family. Keep the two pairs conditional. No change of delivery tier. At matched initial current and spikes compare subsequent calcium clearance, ATP/ADP, PCr and inhibitory output. A creatine increment should require a residual reserve deficit. A NAC increment should require persistent redox injury and preservation of useful responses.

## Replay

From repository root, set P to this directory. Use the public input cache and GEO sources in [cycle 97](ig1.md) and [cycle 101](aux.md). The reference transcripts are ENSMUST00000075316.9 and ENSMUST00000107745.7. Zero-based cDNA offsets 2270 and 2740 correspond to the variable bases of codons 607 and 764. These paths encode N775 and S775 respectively ([flop and flip marker](https://pmc.ncbi.nlm.nih.gov/articles/PMC6421545/)). The first six million read-one sequences per run were rechecked against the saved SHA256 digests. [Technical set 1](editing_reads.tsv), [set 2](editing_second.tsv), [site counts](sub_bases.tsv), [summary](sub_editing.tsv). Equal-weight sex strata for the percentage differences. Leave out one animal at a time. Tails count equally or more extreme absolute effects among 100 assignments preserving sex margins under exchangeability. Exploratory and unadjusted.

```sh
P=disease-models/wwox/research/protection_activation_recovery
python3 -B "$P/sub.py" "$CACHE" "$P" "$OUT"
# Optional independent retrieval from public ENA, using a fresh read directory.
python3 -B "$P/editing.py" "$CACHE" "$READS" --verify --fetch
python3 -B "$P/editing.py" "$CACHE" "$READS" --second --fetch
python3 -B "$P/sub.py" "$CACHE" "$READS" "$OUT"
```

## Next four questions

1. Does the post hoc R/G difference survive animal-level reweighting, sex strata and held-out reads, and can it coexist with normal surface delivery?
2. Which combinations of splice and editing products change recovery from desensitization, and how do these differ from receptor trafficking?
3. Does reduced calcium entry have a different consequence in recruitment of inhibitory cells versus principal cell injury?
4. Is the next informative partner aimed at limiting entry, restoring extrusion or reducing the oxidative cost left over after recovery?

### Primary source locators

[PMID 39358515](https://pubmed.ncbi.nlm.nih.gov/39358515/) · [PMID 10894545](https://pubmed.ncbi.nlm.nih.gov/10894545/) · [PMID 23172290](https://pubmed.ncbi.nlm.nih.gov/23172290/) · [PMID 19605650](https://pubmed.ncbi.nlm.nih.gov/19605650/) · [PMID 24524836](https://pubmed.ncbi.nlm.nih.gov/24524836/) · [PMID 27090876](https://pubmed.ncbi.nlm.nih.gov/27090876/)
