# Cycle 312 · Shared pump support and selective synaptic loss

A low Nptn/Bsg expression ratio can occur when **both genes rise** against a neuronal reference. It is unsafe to call that pattern a deficiency of neuroplastin or a rescue by basigin. The useful question is which membrane function is lost under repeated input.

## 1 · Within-animal and regional comparisons

**Shared animals.** [Analysis](paired312.py), [pinned features](other312.sha256), [mouse comparisons](paired312.tsv) and [gene estimates](profile312.tsv) from the [postnatal mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb). First reproduce the primary Pvalb Nptn/Bsg result of [311](precision311.md). Within each subclass and guide label, use identical overlap weights for that perturbation and its non-targeting and safe-targeting controls. Then keep only mice supporting both classes, average weighted per-mouse expression equally, and form ratios. The interaction below is the Pvalb Nptn/Bsg fold divided by the comparator fold on the same animals. Controls are shown separately.

| Comparison | Shared mice / litters | Non-targeting | Safe-targeting |
|---|---:|---:|---:|
| Pvalb versus pooled glutamatergic | 44 / 8 | 0.849 | 0.820 |
| Pvalb versus intratelencephalic | 41 / 8 | 0.832 | 0.854 |
| Pvalb versus extratelencephalic | 32 / 8 | 0.737 | 0.708 |
| Pvalb versus corticothalamic | 17 / 6 | 1.236 | 1.049 |
| Pvalb versus SST | 20 / 8 | 0.918 | 1.040 |

Pvalb versus intratelencephalic ranges from 0.740 to 0.926 across litter omissions with non-targeting controls. Of 1,870 other guide labels represented in at least 20 shared animals, 168 give an equally low or lower comparison. These include real perturbations and reuse controls. Excluding profiles with at least two of eight possible glial or vascular markers retains 38 shared mice and gives 0.839. Excluding any detection eliminates all intratelencephalic support in the Wwox comparison. The panel includes Slc1a2 and is not exclusive to nonneuronal cells. This more restrictive analysis cannot establish a contamination correction. Cell-class specificity depends on the comparator.

**Transfer.** [Analysis](transfer312.py) and [geometric folds](transfer312.tsv) use the public [P17 hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), [P47T](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) and [single-line human organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243). No pseudocount. Average log contrasts across the two sexes equally for P47T, omitting invalid single omissions. Controls/loss are library counts. Interpret tissues from common animals as dependent.

| Contrast | Control / loss | Nptn/Bsg | Sensitivity |
|---|---:|---:|---|
| P17 neuronal deletion, hippocampus | 2 / 3 | 0.603 coding | 0.864 all transcripts |
| P17 neuronal deletion, cortex | 4 / 3 | 0.770 coding | 0.926 all transcripts |
| P17 whole knockout, hippocampus | 3 / 2 | 0.953 coding | 1.011 all transcripts |
| P47T cortex | 5 / 5 | 0.844 | 0.794–0.897 leave one out |
| P47T cerebellum | 4 / 3 | 0.803 | 0.762–0.845 over six valid omissions |
| Human organoids | 2 / 4 | 1.380 | 1.202–1.584 leave one out |

The cerebellar ratio occurs with Nptn 1.22 and Bsg 1.52 relative to the geometric mean of Sv2a and Syt1. The human comparison points in the opposite direction. These data cannot identify a common cell-intrinsic deficit. Bulk tissue does not isolate a particular neuronal class or splice variant.

## 2 · Two routes with different evidence

**Transport challenge.** [PMID 24260123](https://pmc.ncbi.nlm.nih.gov/articles/PMC3832594/), Fig. 3D and Results. In oocytes already expressing MCT2, addition of Np55 did not further increase lactate uptake. Knockdown of endogenous neuroplastin or basigin reduced uptake, with the combined depletion approaching background. This is the same study as [62](../axonal_reserve_20261225/recovery62.md). A protein can contribute to transport yet fail as a supplement to a saturated route. The neuronal uptake limit cannot be assigned from the coexpression result.

In the Pvalb screen the Slc16a7 estimate is 0.899 or 0.986 according to control arm (51 Wwox-labelled molecules), compared with Slc16a1 1.149 or 1.146 (113) and Emb 1.006 or 0.963 (111). Mpc1 gives 0.990 or 0.955. No measurement of membrane transporter number, direction of substrate flow, oxidation or energy recovery is supplied. Do not select pyruvate by assuming that Bsg elevation replaces a neuronal transporter.

**Isoform boundary.** [PMID 35100259](https://pmc.ncbi.nlm.nih.gov/articles/PMC8830789/), Fig. 8A–D. Mice lacking the Ig1-containing form retained Np55 and had auditory thresholds in the normal range at four weeks. This directly challenges a universal requirement for Np65. It does not show preserved cortical PMCA, MCT2 or inhibition in the same neuron. Together with [311](precision311.md), measure calcium recovery at matched entry and direct GABA response separately before extrapolating from retained hearing or pump abundance.

## 3 · A better release probability can coexist with a weaker event

**Release challenge.** [PMID 16914680](https://pmc.ncbi.nlm.nih.gov/articles/PMC2471868/), Fig. 7B1,B3 and Results. With neuronal System A transport inhibited in rat CA1, post-burst minimal evoked event occurrence increased by 30%, yet potency excluding failures fell to 55% of control (n=4). The response to perisomatic GABA uncaging was 105% of preburst with no detected change in Fig. 3B4 (n=4). The weak antagonist comparison in Fig. 5 supports lower cleft GABA. This extends an earlier read of the same preparation. Minimal stimulation and local uncaging sample different receptor populations, and neither measures GABA molecules per individual fusion. Potency and event occurrence cannot be multiplied across unrelated experiments.

**Resolution.** Record failures, released transmitter, direct target response at matched chloride, native reversal, and target spikes on comparable events. A weak response to release with a preserved direct response and reduced transmitter per event would move the question toward filling or clearance. If direct response is impaired with normal release, prioritize receptor availability. If both are preserved under controlled chloride but physiological inhibition decays, test native ionic driving force. If target events rise and weak responses vanish, do not credit functional recovery. The existing spontaneous current deficit under imposed chloride in [305](convergence305.md) alone cannot choose among the first two explanations.

## 4 · Implications for pairs

**Decision.** Glutamine plus pyruvate retains a conditional precursor rationale only where uptake is functional. The experiment above impaired transport, so extra precursor cannot be assumed to rescue it. Retain creatine plus pyruvate as an energy comparison only with verified substrate use. Normal calcium clearance would weaken a pump-specific explanation without ruling out receptor loss. Hold AUT00206 with OV350 until there are independently reversible recruitment and native chloride defects. A receptor-limited or release-limited target could fail despite correction of both upstream readouts. No coexposure evidence changed.

Explore First linked the same membrane partners to two different outcomes. Matching animals and changing the comparator prevented a universal Pvalb conclusion. The absorption review kept surface transport distinct from oral delivery. Run paired312.py with the UCSC cache and output path, and transfer312.py with the 308 inputs and output path. Three aggregate outputs replayed byte for byte. Papers were read selectively at the indicated results and legends. These are research comparisons only.

## Next four

1. Can the P47T cerebellar ratio be explained by changes in vascular, glial or synaptic composition rather than compensation in a neuron?
2. Which Nptn and Bsg coding paths and protein domains account for the difference between all-transcript and coding-only estimates?
3. Is there a measured neuronal separation between release probability, vesicle content and receptor availability, with a way to challenge the GAD65 interpretation?
4. Which comparison has the strongest evidence of target exposure and preserved output if presynaptic supply is limiting while direct responses are intact?
