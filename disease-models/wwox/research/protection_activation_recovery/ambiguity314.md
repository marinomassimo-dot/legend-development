# Cycle 314 · What can survive uncertainty in the reference?

The cortical ratio has the stronger separation in an idealized sequence model. A loose composition model already accommodates the cerebellar result. The most useful positive transfer comes from a distinct experiment showing reduced inhibitory charge after matching the first response. It justifies a repeated-response measurement, with no established molecular rescue in WOREE.

## 1 · How much allocation error would erase the contrast?

**Window support.** [Code](windows314.py) and [ideal windows](windows314.tsv). Reproduce the four Nptn window counts in [97](ig1_windows.tsv) and the four target folds in [313](map313.tsv). At 75 bases, 471 of 1,316 windows on Nptn-212 distinguish the transcript within its gene. Only **9 of 1,187** distinguish Bsg-205. The within-gene linear maps have full column rank, 13 and 6 respectively. Scarce unique windows do not prove that the mixture is unresolvable. Combinations of shared windows carry information too.

**Adversarial sensitivity.** For each library separately, start from the published TPM and weight by the number of possible forward windows. Group identical transcript membership vectors with multiplicity. For each gene hold total window mass fixed, allow nonnegative redistribution across its transcripts and bound total variation (half the sum of absolute changes in class frequencies). Minimize and maximize effective abundance of the selected transcript. Combine opposing extremes in both arms with geometric library averages. [Bounds](envelope314.tsv) have no sampling or probability interpretation.

| Neuronal loss versus control | Nptn-212 / Bsg-205 | At 0.1% variation | At 1% variation | First inclusion of unity |
|---|---:|---:|---:|---:|
| [P17 hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) | 1.058 | 0.942–1.187 | 0.340–3.711 | 0.046–0.049% |
| [P17 cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) | 0.558 | 0.528–0.588 | 0.329–0.904 | 1.206–1.209% |

The tolerance applies to the **distribution within each gene and library**. It is not the fraction of misassigned reads in the tissue. The model generates ideal uniform windows from estimated abundances. No measurement of bias, read errors, coverage or ambiguity across other genes is implied. The structure supports seeking direct cortical junction evidence before a relative hippocampal claim.

## 2 · Allow cell mixtures to change before asserting compensation

**Composition challenge.** [Code](feasible314.py), [input folds and reference](reference314.tsv), [minimum factors](residual314.tsv). Use [GSE52564](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE52564) expression in seven cortical cell populations as a deliberately imperfect reference. For each gene, a ratio of two nonnegative mixtures predicts a mutant/control fold. Require control weights to sum to one, allow an overall scale in the other arm, and floor individual weights at 0.0001. Minimize the largest multiplicative discrepancy between predicted and observed folds by linear feasibility and bisection. The printed value is the feasible upper endpoint. No neuronal fraction is estimated. A factor of 1.11 permits both a 1.11-fold increase and its reciprocal relative to the prediction.

Use two markers per population to define the initial fit. Withhold two others per population and both targets, then refit with different additions. The targets never select the initial markers. Compare mean profiles, separate replicates and a reversed marker split. Sex contrasts for P47T use equal weights as before. Eight gene-ratio baselines checked against [312](transfer312.tsv).

| Tissue, mean profile | Initial 14 | Plus Nptn and Bsg | Plus 14 held markers | All 30 |
|---|---:|---:|---:|---:|
| [P47T](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) cerebellum | 1.109 | 1.109 | 1.197 | 1.197 |
| P47T cortex | 1.074 | 1.074 | 1.283 | 1.283 |
| P17 hippocampus, coding | 1.269 | 1.269 | 1.438 | 1.444 |
| P17 cortex, coding | 1.252 | 1.252 | 1.696 | 1.696 |

**Transfer limit.** Cerebellar basigin in the second reference replicate slightly raises the initial factor (1.138 to 1.141). In P17 hippocampus, reversing the marker split makes the target cost visible (1.218 to 1.324). A flexible fit can hide a target difference behind larger errors elsewhere. The approach tests compatibility after refitting, not prediction in new tissue. A cortical reference lacks key cerebellar classes. Marker expression may change within cells. Keep both composition and genuine regulation open, with no independent evidence of functional compensation here.

## 3 · Why first and late responses need separate interpretation

**Matched first output.** [PMID 12097476](https://pmc.ncbi.nlm.nih.gov/articles/PMC6758224/), Fig. 2 and Results, mouse visual cortex. GAD65-null versus control first currents were matched by stimulation (198 vs 202 pA, 8 vs 11 cells). Train charge was 358 vs 493 pC, or 0.726 of control. Dividing by first-current means gives 0.741, a ratio of group means. Two reporting uncertainties matter. Results describe one second at 100 Hz and the Fig. 2A caption says 100 pulses at 1 Hz. Also, the reported P of 0.001 for charge cannot be reproduced by a simple independent-cell comparison of the printed means and SEMs (135 divided by the square root of 25 squared plus 58 squared gives 2.14). Raw data, animal nesting and test model remain unresolved. Keep the descriptive direction and the separate Fig. 2B–D frequency series. Do not copy a stimulation protocol or treat the reported significance as verified.

**Different modes.** [PMID 24663011](https://pmc.ncbi.nlm.nih.gov/articles/PMC4104340/), Fig. 1d–f, lateral amygdala. GAD65-null miniature frequency rose from 0.5 to 0.8 Hz with no detected amplitude change, whereas spontaneous frequency fell from 3.0 to 2.2 Hz and evoked currents were smaller. Miniature measurements involved 33 and 23 cells from four and three animals. This refutes a uniform loss of every type of release. Neither stable miniature size nor smaller evoked current alone identifies the probability of fusion. The [hippocampal evidence already counted in 305](convergence305.md) addressed post-train enhancement in a different preparation.

**Energy ambiguity.** [PMID 20664610](https://pmc.ncbi.nlm.nih.gov/articles/PMC3049505/), Figs. 3 and 5, mouse brain extracts, n=5 in the legends. Labelled GABA amount from acetate fell despite similar percentage enrichment. The cortical glucose-based TCA cycling estimate was 0.32 versus 0.48. Hippocampal results differed. These are simultaneous consequences of GAD65 loss. Reduced activity can lower metabolic turnover. No bouton ATP deficit, causal order or response to added pyruvate follows.

## 4 · Does more substrate move the limiting step?

**Resting counterexample.** [PMID 20492358](https://pmc.ncbi.nlm.nih.gov/articles/PMC2910168/), Fig. 6A–D. Added glutamine left mature hippocampal miniature amplitude near baseline (101%, n=5) even though a GAD inhibitor reduced amplitude from 36 to 30 pA (18 vs 5). Immature slices also showed sensitivity to inhibition of synthesis. This extends [the existing uptake analysis](../evoked_recovery_20261229/k7.md) with the downstream challenge. No second replication and no selective GAD65 attribution.

**Decision.** Weaken the inference that lower metabolic turnover plus a GABA marker calls for glutamine with pyruvate. Keep the conditional comparison at the same position if two deficits are independently verified. Require a release measurement per delivered spike, local energy at equal work and response to a direct terminal supply control. A tonic increase or fewer spontaneous discharges cannot substitute for stronger useful late output. No change in brain exposure for any combination. The question for AUT00206 with OV350 remains whether two distinct limits coexist in the same circuit.

Explore First shifted the objection from single markers to uncertainty in the denominator and from a single frequency to three forms of release. Galeno assessment keeps adult CSF and intraterminal delivery distinct. The targeted primary readings concern the indicated Results, legends and selected methods only. Computational stress tests use existing public estimates. Research use only.

## Next four

1. Can composition still fit cerebellum under explicit bounds on mixture shifts, and which marker family actually sets the bound?
2. Can a more relevant cerebellar cell reference separate endothelial basigin from granule-cell neuroplastin and the two partners from pump abundance?
3. Could local glutamate uptake support inhibitory terminals specifically during activity, with opposite implications for increasing clearance in nearby glia?
4. Which comparison separates a presynaptic supply benefit from extra excitation, especially if perisomatic and dendritic terminals behave differently?
