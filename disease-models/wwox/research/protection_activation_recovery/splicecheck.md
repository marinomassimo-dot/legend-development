# Cycle 109 · Channel splice paths, pacemaking and useful responses

[Cycle 108](rebound.md) raised an apparent shift in the balance of T-channel transcripts. Here we challenge the denominator, the local splice assignment and the assumption that fewer bursts mean better processing. The alternative is that modulation of HCN-dependent pacemaking changes input fidelity even if the T-channel population is unchanged. Public data and targeted primary evidence only.

## 1 · A gene ratio hides opposite local changes

**Annotation.** In Ensembl mouse release 92, three of four Cacna1i transcripts annotated as protein coding also lack annotated coding boundaries at both ends. Retaining only transcripts without either incomplete CDS flag drops the [P17 neuronal knockout hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) Cacna1g/Cacna1i fold from 3.855 to 2.530. [Cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) shifts from 1.526 to 1.466. Effective length weighting after filtering gives 2.496 and 1.468. This is a sensitivity analysis. Incomplete models can track real RNA, and a complete coding annotation need not yield an active protein.

**Local paths.** Use Cacna1g-202 as a coordinate reference irrespective of its estimated abundance. Three features correspond by position and length to the [published mouse splice map, Figs. 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2696442/). Compute the share of estimated coding TPM that contains each feature separately in every library, then subtract control from knockout means.

| Feature on the reference path | Hippocampus, percentage points | Cortex, percentage points |
|---|---:|---:|
| 69-base cassette at exon 14 | −26.33 | +7.24 |
| Long exon 25, 214 versus 193 bases | +17.12 | −22.08 |
| 54-base cassette at exon 26 | −12.40 | +15.73 |

**Robustness.** For the long exon 25 estimate, single-library omissions give +15.92 to +18.71 points and −25.03 to −19.33 points. Weighting by effective length gives +16.53 and −22.02. The absolute tails are 1/10 and 1/35 under label exchangeability. The features are exploratory, correlated and unadjusted. This is not a formal interaction of region and genotype. Hippocampus had two control and three knockout libraries. Cortex had four and three. These tissues belong to the same study.

**Attribution.** Cacna1g-204 contributes +18.06 points in hippocampus. It had positive estimates in only two of five libraries and none in cortex. Excluding that form and recomputing the shares leaves +5.75. In cortex Cacna1g-211 contributes −16.11 points to the long-form share. Removing the short-form Cacna1g-203 changes the cortical contrast from −22.08 to −9.32. These are arithmetic decompositions under the published abundance model. They do not reassign the reads. The same paths contribute to several features. Count one splice family, not three confirmations.

**Kinetic scope.** [Recombinant CaV3.1 variants](https://pmc.ncbi.nlm.nih.gov/articles/PMC1301319/) show linker-specific effects on gating. Mapping these effects onto whole tissues would require local junction support, linkage to the rest of the molecule and native currents. In particular, do not transfer the [CaV3.3 exon 33 result](https://pubmed.ncbi.nlm.nih.gov/12297319/) to CaV3.1. The [human CaV3.3 exon 9 and 33 context](https://pubmed.ncbi.nlm.nih.gov/15254077/) can alter the functional sign. One retained Cacna1i coding model cannot test that splice contrast.

## 2 · Pacemaking is an alternative mechanism

**Relative drive.** After removing incomplete models the Cacna1g/Hcn2 fold was 1.659 in hippocampus and 1.108 in cortex. Cacna1i/Hcn2 was 0.656 and 0.756. This comparison shares a denominator and does not measure conductance. In [HCN2 cAMP-insensitive mice, Figs. 7–8](https://pmc.ncbi.nlm.nih.gov/articles/PMC6538325/) loss of modulation caused generalized discharges. In [GAERS, Figs. 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6067077/), regional broad HCN blockade reduced time in seizure by 82% at the highest reported condition in six rats. It reduced tonic firing without a detected reduction in bursts. The perturbations differ in specificity, timescale and background state. Neither establishes the sign of modulating HCN2 in WWOX.

## 3 · Why fewer bursts can cost useful function

**Sensory readout.** [Rat whisker relay recordings, abstract](https://pubmed.ncbi.nlm.nih.gov/8064344/) separated early GABA-A-dependent inhibition within 40 ms from suppression at 80–140 ms. The two windows should not be pooled. [Mouse whisker discrimination, Fig. 6](https://www.nature.com/articles/s41467-026-76581-6) required a median 533 trials in controls versus 723 after thalamic CaV3.1 knockdown. This is a cost of reducing a burst-related mechanism in one learning task. It does not imply that pathological bursts should be preserved or that a homologous sensory deficit exists in WOREE.

## 4 · Fuel support should earn credit for fidelity

**Substrate check.** In [GLUT1-deficient mouse thalamic preparations, Fig. 6L](https://pmc.ncbi.nlm.nih.gov/articles/PMC10276203/), after a change to lower glucose plus beta-hydroxybutyrate, spontaneous inhibitory event frequency doubled from baseline in the mutant and fell by 54% in controls (seven cells per group). Glucose and substrate changed together. Spontaneous events do not establish recovered rebound control or evoked accuracy. In [guinea pig hippocampal slices](https://pubmed.ncbi.nlm.nih.gov/7698281/), energy pools and evoked output dissociated during substrate substitution. [Creatine in rat hippocampus](https://pubmed.ncbi.nlm.nih.gov/18541342/) could recruit extra spikes. None of these interventions tests a selected combination in WWOX.

**Decision.** At fixed glucose and initial recruitment, distinguish a missing second response from late extra spikes. Report the fraction of inputs followed by one correctly timed response, latency variability, responses during blank intervals, ATP recovery and pathological synchrony. Include spontaneous firing and behavioral discrimination as separate outcomes. Improvement with normal energy but altered subthreshold timing redirects the next comparison toward pacemaking. A rise in ATP or fewer bursts alone earns no upgrade. No inference about treatment sequence.

### Replay

Use Python and NumPy from this directory. Run `python3 splicecheck.py CACHE OUT` with the GTF and two P17 TPM tables pinned in [ig1.sha256](ig1.sha256). [Annotated paths](splicecheck_paths.tsv) · [input support](splicecheck_support.tsv) · [sensitivity](splicecheck_changes.tsv) · [arithmetic decomposition](splicecheck_contributions.tsv). The algorithm keys exon coordinates to the reference transcript, accounts for altered downstream numbering and makes no pseudocount substitution. A zero estimate does not demonstrate absence. No new junction reads, proteomics or independent animals were available in these tables.

## Next four questions

1. Does junction-level evidence support the 21-base donor shift independently of the transcript abundance fit?
2. Do early developmental states or sampling explain the regional reversal, particularly the rare hippocampal path?
3. Can HCN modulation preserve early sensory fidelity while limiting inappropriate late recruitment?
4. Which paired exposure genuinely improves stimulus discrimination and metabolic recovery together at matched workload?

### Primary source locators

[PMID 19480703](https://pubmed.ncbi.nlm.nih.gov/19480703/) · [PMID 11222288](https://pubmed.ncbi.nlm.nih.gov/11222288/) · [PMID 12297319](https://pubmed.ncbi.nlm.nih.gov/12297319/) · [PMID 15254077](https://pubmed.ncbi.nlm.nih.gov/15254077/) · [PMID 31045576](https://pubmed.ncbi.nlm.nih.gov/31045576/) · [PMID 29925625](https://pubmed.ncbi.nlm.nih.gov/29925625/) · [PMID 42581298](https://pubmed.ncbi.nlm.nih.gov/42581298/) · [PMID 8064344](https://pubmed.ncbi.nlm.nih.gov/8064344/) · [PMID 36197967](https://pubmed.ncbi.nlm.nih.gov/36197967/) · [PMID 7698281](https://pubmed.ncbi.nlm.nih.gov/7698281/) · [PMID 18541342](https://pubmed.ncbi.nlm.nih.gov/18541342/)
