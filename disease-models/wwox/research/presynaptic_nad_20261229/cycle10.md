# 10 · A hidden compartment and two incompatible versions of the compound screen

**Decision.** Separate the axonal pharmacology question from the chemical screen. Genetic Sarm1 removal changes the sign of a local precursor response in a relevant adjacent model. The same benefit has yet to be demonstrated with an inhibitor in WWOX-null boutons. A published cross-file discrepancy removes apparent support for adding nicotinamide to compound 39. The previous conclusion about 55 survives, with corrected provenance.

## 10.1 The most informative positive and adverse pair

[PMID 39352636, Figs. 4–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC11790816/). Cultured mouse sympathetic ganglia with low residual Nmnat2, day seven. The published assay uses separate dissection, acid and heat processing and protein normalization. Approximate values read from [the original Fig. 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC11790816.1/12035_2024_4480_Fig5_HTML.jpg) in nmol/mg protein.

| Sarm1 | Compartment | Vehicle | NR | NR / vehicle | Reading sensitivity | Reported n |
|---|---|---:|---:|---:|---:|---:|
| Intact | Whole culture | 2.35 | 2.35 | 1.00 | 0.83–1.21 | 5 |
| Intact | Ganglion | 1.37 | 4.03 | 2.95 | 2.48–3.65 | 4 |
| Intact | Neurites | 1.59 | 0.73 | 0.46 | 0.15–0.77 | 4 |
| Null | Whole culture | 4.21 | 9.14 | 2.17 | 1.98–2.41 | 4 |
| Null | Ganglion | 2.28 | 5.40 | 2.37 | 2.13–2.68 | 3 |
| Null | Neurites | 5.20 | 8.94 | 1.72 | 1.53–1.96 | 3 |

The figure marks both low-Nmnat2 neurite changes as resolved by paired comparisons with Holm–Šídák correction. No re-test of a treatment by genotype interaction. The difference between the two graphical NR effects in neurites is about 4.6 nmol/mg, with a large starting-pool difference. These are endpoint values. Neither a synthesis rate nor direct NMN measurement was supplied by this comparison.

**Mixture check.** With fixed protein fractions, the illustrative combined change is w × 2.67 − (1 − w) × 0.85. It cancels near 24% ganglionic protein, ranging from about 10% to 37% when bar heights and axis limits vary by two pixels. The mixture was not measured. In fact, the separately measured whole-culture vehicle value exceeds both dissected concentrations. These independent sample sets cannot be inverted to infer the true composition. A whole-cell null result cannot protect against the adverse distal sign.

**Transfer check.** Figure 4C–F compares WT sympathetic with sensory cultures (n = 3), with lower NMNAT2 relative to NAMPT in sympathetic cultures. By contrast, WWOX loss/control ratios of the two transcripts are 1.015 in matched excitatory and 1.415 in matched inhibitory nuclei in [one pool per group](context_pairs.tsv). In [bulk libraries](library_context.tsv) the ratio is 0.787 in engineered human organoids with an omission range of 0.511–1.111 leaving one library out on each side, 0.946 in conditional hippocampus and 0.929 in conditional cortex. No consistent local protein calibration. NR is a revealing challenge. The Sarm1-null result cannot guarantee the safety of partial pharmacological inhibition.

## 10.2 Correction to the interpretation of compound 55

[PMID 39048544](https://doi.org/10.1038/s41467-024-50354-5). The [description](https://pmc-oa-opendata.s3.amazonaws.com/PMC11269627.1/41467_2024_50354_MOESM3_ESM.pdf) identifies Supplementary Data 1 as the table for Fig. S6. I compared [Data 1, Sheet2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11269627.1/41467_2024_50354_MOESM4_ESM.xlsx) with [Source Data, SuppFig6 and Fig7D](https://pmc-oa-opendata.s3.amazonaws.com/PMC11269627.1/41467_2024_50354_MOESM7_ESM.xlsx) and [Fig. S6, pp. 8–9](https://pmc-oa-opendata.s3.amazonaws.com/PMC11269627.1/41467_2024_50354_MOESM1_ESM.pdf#page=8). Two-hour dissociated murine cortical assay. L and H denote the two published levels. The target readout is total NAD assay signal relative to batch control, with four measurements per condition in the examples.

| Compound | Source | L alone → with NAM | H alone → with NAM |
|---|---|---:|---:|
| 55 | Summary row 59 | 1.640 → 1.510 | 1.530 → 1.550 |
| 55 | Recomputed from individual rows | 1.993 → 2.006 | 2.762 → 2.663 |
| 39 | Summary row 43 | 1.740 → 1.990 | 1.350 → 1.670 |
| 39 | Recomputed from individual rows | 1.960 → 1.947 | 2.710 → 2.701 |

**Provenance.** The summary contains identical rows 13 and 14 for number 9 and no number 24. SuppFig6 includes all 56 numbers. After collapsing the duplicated ID, 59 of 220 shared groups differ in mean beyond rounding (absolute tolerance 0.00501) or count. That affects 19 of 55 identifiers. All 253 numbered single-compound observations at L in Fig7D are found exactly, with multiplicity and compound ID, in SuppFig6. Do not count them twice. For number 55 include rows 1568–1569 in the paired arms. [Exact locators](analog_means.tsv) and [overlap](analog_overlap.tsv).

**Strongest alternative.** The methods describe selected repeated measurements after removal of extracellular compound to address assay interference. The legend also describes batch-specific controls. The files do not establish which run, protocol, batch or processing choice explains each disagreement. The signal cannot be declared false or assigned to one preferred run. The S6 legend describes NAM alone as unresolved while summary row 3 lists a small p-value. Without a defined common contrast and biological blocks this cannot support a test of interaction.

## 10.3 The decision changes under reanalysis

Before scanning all numbers, the screen required a single-agent mean above 1.2 in both conditions. For each, the combination must exceed both single means, their additive change from 1 and their product. The common NAM reference is 1.127553, from 166 pooled observations. This is a descriptive stress test of dependence on the source, not a synergy model. Some rows including 55 were known in advance.

| Data | Eligible | Above both singles at both levels | Also clears both arithmetic references |
|---|---:|---:|---:|
| Summary | 13/55 | 10 | 1, compound 39 |
| SuppFig6 | 17/56 | 9 | 0 |
| Four groups agree within tolerance and n | 3/36 | 3 | 0 |

For 39 and 55, none of 16 one-measurement omissions per arm pairing clears both arithmetic references at either level in SuppFig6. Lowering the single-agent bound to 1.1 leaves numbers 48 and 53 as source-consistent checks. Respectively, only 14/16 and 13/16 omissions preserve the comparison at their weaker condition. Neither passes a 0.05 margin at both levels. These may be useful for assay replication if batch provenance can be recovered. No evidence of SARM1 inhibition, terminal exposure or independent functional gain was supplied by these comparisons. [Counts](analog_counts.tsv) · [deltas](analog_deltas.tsv) · [omissions](analog_omission.tsv).

[PMID 41982735, Table 2 and Fig. S166](https://doi.org/10.1021/acsmedchemlett.6c00058). The same chemical reference 55 is designated 1 in the later series. Keep 3f versus 4f with 3d and the parent as chemistry controls. Neither preserved NAD(H) during FK866 nor a twofold ceiling proposed in the discussion establishes flux. A common ceiling cannot be assumed across assay versions. Require orthogonal oxidized NAD measurements, direct enzyme dependence, pre-addition pools and exposure in the terminal before assigning a dual action.

Run `python3 -B analogs.py FILE4 FILE7` using the linked workbooks in order, and `python3 -B switch.py CACHE` with an existing empty download folder. [Coordinates](switch.tsv) and pixel sensitivity do not recover individual data or statistical intervals.

Next check whether protection persists under submaximal target engagement, whether chemical inhibition can activate before protection, whether a second perturbation corrects residual work loss and which program records require a narrower claim.
