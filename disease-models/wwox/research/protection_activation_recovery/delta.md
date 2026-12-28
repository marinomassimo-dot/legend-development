# Cycle 106 · Can a normal tonic current conceal limited inhibitory reserve?

[Cycle 105](tonic.md) raised an apparent regional exception. We checked technical assignment, age and cell-state proxies, repeated sample labels and the functional cost of receptor redistribution. This is a post hoc exploration. All mouse RNA below reuses existing study families.

## 1 · What is actually falling?

**Assignment.** In [P17 hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), neuronal knockout/control Gabrd estimates after regional median scaling were 0.442 and 0.522. Gabrg2 was 0.889 and 0.981. The delta to gamma2 ratios were 0.497 and 0.532 with coding transcripts, 0.394 and 0.422 including other annotated transcripts, and 0.489 and 0.497 using effective length weighting of coding TPM as a fragment proxy. In the 68 reference family cDNAs examined, 1,638 of 1,847 exact 75-base windows of the annotated coding Gabrd transcript also occurred in another Gabrd form. None appeared in another family gene. Gene assignment is better supported than an isoform claim. This check covers exact family matches only. It cannot replace alignment or quantify bias. [Human organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) again ran opposite with scaled GABRD 1.453 and GABRG2 0.821.

**Subsets.** In [P17 hippocampal nuclei](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), matching within excitatory-enriched profiles and separating those with detectable Prox1 or C1ql2 gave Gabrd 0.313 inside and 0.305 outside. Requiring at least three rather than two lineage markers gave 0.354 and 0.339. At two markers Gabra4 was 0.765 and 0.756, Gabrg2 0.967 and 1.194. A selective change in the share of dentate-like profiles alone fits poorly. Do not assign a mature subtype. Within Calb1-detected dentate-like profiles lacking Dcx and Sox11 detections only one mutant Gabrd UMI remained, then none at the stricter gate. A missing transcript in a nucleus is not a negative protein assay.

## 2 · A regional difference without a motor verdict

**Within tags.** In [adult P47T mice](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), restrict all four regions to the same seven labels (four controls, three mutants). For each tag compare log cerebellar Gabrd/Gabrg2 with the average log ratio over hippocampus, parietal and prefrontal cortex. The mutant/control regional contrast was 1.848 (unstratified 1.709). Gabrd contributed 1.890 and Gabrg2 1.023. This is relative preservation against lower forebrain expression. The cerebellar ratio itself was 1.045. Matching uses repeated sample names. Physical pairing is assumed from metadata.

**Sensitivity.** The female and male regional contrasts were 1.228 and 2.782. Only one mutant male was represented. Six valid single omissions yielded 1.625–2.102. Removing that male makes the balanced estimator undefined. Two of 18 sex-preserving reassignments were at least as extreme. Cerebellar Gabrd relative to Gabra6 was 1.091. Against the geometric mean of Gabra6, Grin2c and Cbln1 it was 1.176, but Gabrg2 also rose to 1.125. These markers need not remain stable. Published [P47T cerebellar pathology](https://pmc.ncbi.nlm.nih.gov/articles/PMC10835625/) prevents reading a near-unit ratio as preserved circuitry.

**Motor counterexample.** [Selective loss in cerebellar granule cells, Figs. 2 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7700496/) reduced tonic current from 74 to 21 pA (23 and 14 cells). Final rotarod times were 136 and 133 seconds (36 and 20 mice). The study detects no corresponding loss on that task. Other developmental or sensory functions could still be affected. A mouse regional RNA contrast cannot explain the difference between SCAR12 and WOREE motor outcomes on its own.

## 3 · Basal tone versus the ability to change it

**Reserve.** In [pilocarpine-treated mice, Figs. 2–3 and 7–8](https://pmc.ncbi.nlm.nih.gov/articles/PMC6672608/), with extracellular GABA supplied, dentate tonic currents were 29.5 versus 27.8 pA (20 vs 22 cells, p = 0.82). The enhancement by THDOC fell from 56.3% to 8.1% (10 cells each, between-group p = 0.005). Gamma2 labeling shifted toward the perisynaptic region and dendritic phasic responses weakened. Neither equivalence at rest nor receptor stoichiometry follows. [Genetic evidence, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6671570/) also distinguishes residual dentate current after delta deletion (6.59 pA) from combined delta and alpha5 loss (1.56 pA). Alpha5 is one alternate route. Its contribution in WWOX is unknown.

**Sign.** [Delta removal from GAD65-positive interneurons, Figs. 9–10](https://pmc.ncbi.nlm.nih.gov/articles/PMC3882765/) increased CA1 pyramidal tonic current from 8.7 to 26.5 pA. Direct principal-cell changes could instead lower it. The Baylor question now requires both the cell receiving tonic input and the cell supplying phasic inhibition. Separate excitatory recruitment of the interneuron, verified firing, inhibitory output and principal-cell gain.

## 4 · Can a probe distinguish these paths?

**Probe.** [DS2, native and recombinant preparations](https://pmc.ncbi.nlm.nih.gov/articles/PMC3594672/) is a delta-preferring ex vivo probe. A separate [mouse exposure estimate, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6828610/) suggested only 54–64 nM free compound under its studied conditions. That estimate uses an unpublished unbound fraction. [Ganaxolone, Figs. 1–2 and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5148695/) at 100 nM increased tonic current from 42.1 to 78.8 pA (six cells) and prolonged spontaneous IPSC decay. A persistent phasic effect after loss of delta sensitivity would be compatible with other receptor populations. Compare the probes separately at native and controlled ambient GABA. Do not infer pediatric target engagement.

**Decision.** If the tonic current is maintained only when GABA is supplied, examine ambient availability and affinity. If tonic gain is normal but late evoked charge is low, test receptor localization and chloride driving force before attributing failure to fuel shortage. A smaller drug response with normal initial current may indicate limited modulation. The converse, a larger current without restored circuit function, fails the recovery criterion. Existing combinations retain their positions. A [published ganaxolone and tiagabine comparison](https://pubmed.ncbi.nlm.nih.gov/31843812/) warrants a separate benefit and counterexample review before ranking.

### Reproduce

From this directory use Python and NumPy with [the pinned inputs](preservation.sha256). Run `python3 delta.py CACHE OUT` and `python3 dmap.py CACHE OUT`. From the repository root run `python3 -B disease-models/wwox/research/protection_activation_recovery/layer.py OUT` with the [nuclear reader](../drug_repurposing/redox_lipid_recovery_20261225/replay.py) inputs. [Regional](delta_regional.tsv) · [exclusions](delta_excluded.tsv) · [tag matched](delta_paired.tsv) · [scope](dmap_scope.tsv) · [windows](dmap_windows.tsv) · [nuclei](layer_means.tsv). Regional size factors use the median of ratios over shared positive features, fixed for omissions. Cross-gene ratios cancel these factors. Sex strata have equal weight where available. Tails assume exchangeability and have no multiplicity correction. Nuclear support follows cycle 105 with C1ql2 added and depth bins recalculated within each subset. Single pool per genotype. Only the regional GSE215425 contrasts use the seven-label pairing. Targeted results and legends only.

## Next four questions

1. Does a measured interaction between ganaxolone and tiagabine survive separate scrutiny of receptor, seizure and useful function endpoints?
2. Can reduced GAT1 activity narrow the remaining range for reuptake inhibition?
3. Which circuit could reverse the sign of a larger tonic conductance, and how should a comparison detect it?
4. Is there evidence for simultaneous free neural exposure without nonspecific suppression?

### Primary source locators

[PMID 36828035](https://pubmed.ncbi.nlm.nih.gov/36828035/) · [PMID 33147470](https://pubmed.ncbi.nlm.nih.gov/33147470/) · [PMID 17626213](https://pubmed.ncbi.nlm.nih.gov/17626213/) · [PMID 18256262](https://pubmed.ncbi.nlm.nih.gov/18256262/) · [PMID 24027099](https://pubmed.ncbi.nlm.nih.gov/24027099/) · [PMID 27743930](https://pubmed.ncbi.nlm.nih.gov/27743930/) · [PMID 23061935](https://pubmed.ncbi.nlm.nih.gov/23061935/) · [PMID 31736685](https://pubmed.ncbi.nlm.nih.gov/31736685/) · [PMID 31843812](https://pubmed.ncbi.nlm.nih.gov/31843812/)
