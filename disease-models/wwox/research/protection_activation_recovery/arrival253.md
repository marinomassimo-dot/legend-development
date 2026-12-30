# Cycle 253 · A slower successful spike and a failed spike need different denominators

**Decision.** Add arrival time and failure probability separately to any second-train comparison. A somatic spike can miss its terminal or arrive late. In the public PV data the timing effect is consistent across the plotted distal recordings while lost transmission is concentrated in a minority. The two observations do not establish which individual axons lost transmission. No compound has gained a WWOX-specific efficacy claim.

## 1. Paired physiology

[Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7206118/) and [source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC7206118.1/41467_2020_15791_MOESM4_ESM.xlsx). Dentate parvalbumin basket cells in slices from male rats aged 17–23 days, HCN blockade with ZD7288. [Paired summaries](arrival253.tsv), [pattern summaries](train253.tsv) and [identity sensitivity](identity253.tsv). All comparisons are analytical extensions of the same experiments as [250](search250.md).

**Arrival.** Across seven distal soma-to-axon recordings (Fig. 3e, source rows 6–12) block increased the mean AP1 latency by 0.085 ms and AP93 by 0.214 ms. The within-recording difference between these effects is +0.129 ms, positive in seven of seven, leave-one mean +0.117 to +0.140 ms. The alternative 20 Hz train in Fig. S3e gives +0.123 ms for AP300 relative to AP1, seven of seven. In Fig. S2d the corresponding increase in AP-to-IPSC latency at AP93 relative to AP1 is +0.482 ms across six paired recordings. Subtracting these panels cannot estimate release delay in the same neuron. Fig. 3f duplicates the distal AP93 rows in Fig. 3e. The 178 fitted speeds per condition in Fig. 3g describe one stimulus pattern. Every fitted speed is lower with blockade. The 178 pulses never count as 178 independent biological experiments.

**Failures.** The source Fig. 4d reports a distal-to-somatic spike ratio below one in seven of 12 records under block and none at baseline. Across records, mean loss is 19.02 percentage points and median loss 1.965 points. Four records account for 95.82% of the sum of record-wise deficits. This is not a pooled lost-spike count. The methods explicitly exclude failures from latency analysis and exclude five dendrite-origin axons from the speed analysis. We cannot infer that latency changed before the first failure. A faster mean among the surviving events could be compatible with worse total delivery.

## 2. Mechanism and its strongest limitation

**Voltage.** In Fig. 5c peak axonal hyperpolarization increases in 12 of 12, from 7.57 to 18.45 mV on average, defined relative to the immediate pre-train baseline. The blocked values match those in Fig. 5e, where the somatic mean is 8.52 mV. In Fig. 5g, the six within-record comparisons give 5.94, 17.06 and −0.48 mV for control, HCN block, and combined HCN and pump blockade. The signed final mean is retained. A reduction in the voltage signal does not demonstrate that spike delivery or metabolic integrity recovered. In Fig. S6e imposed hyperpolarization delays propagation by 0.052 ms on average, and the Results report no failures under that manipulation. A shift in resting potential alone is insufficient to reproduce the full response.

**Identity limit.** Twelve generic record numbers in each of two tables are insufficient evidence of neuron identity. If the Fig. 4d and 5c sets were identical but the row mapping were unknown, every possible correlation of transmission deficit with the additional hyperpolarization is bounded by −0.772 and +0.851 (oppositely and similarly ordered arrays). Even the sign is not identified. If records differ there is no within-record correlation to calculate. No raw-data pairing, full animal hierarchy or causal mediation is assumed.

**Input resistance.** Supplementary Table 1 also shows that block increases axonal input resistance in 20/20 recordings and somatic input resistance in 25/25, while shifting mean axonal resting potential by −2.87 mV in 13 recordings. Baseline voltage, current-to-voltage gain and propagated spike reliability can move in different directions. Their cohorts need not coincide. In a separate preparation measure absolute peak, stimulus-linked voltage change, actual axonal arrivals and delayed failures rather than assigning a single excitation label.

## 3. Potassium and norepinephrine

**Spatial contrast.** Recalculate [awake mouse double-probe data](https://doi.org/10.6084/m9.figshare.24077322.v1) for [Fig. 2N–S, collection methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10556678/). Orient both tables by the perfusate labels high (5 mM) minus low (2.5 mM). With the source exclusions applied, local K differences average +1.859 and +2.242 mM (seven pairs each). Norepinephrine differences average +100.78 and +92.92 percentage points of normalized baseline (five and seven pairs). The figures swap the side receiving high potassium. The file names within the workbook do not align transparently with the stated high side. Use the paired concentration contrast without inferring lateralization. Probe exposure is local and collected at 20-minute resolution. Neither transient axonal compensation nor the cause of an individual episode can be inferred.

**Sensitivity.** The [recalculation](dual253.tsv) reproduces the four reported paired t contrasts to printed precision. For the five-pair NE contrast, all five shifts are positive, paired t p = 0.0378 but the two-sided sign-flip tail is 2/32 = 0.0625. In the other table six of seven are positive. Counting all numerically complete rows, including three flagged NE pairs, changes that mean contrast from +92.92 to +85.15 points. The analogous K comparison drops from +2.242 to +1.265 mM including four flagged pairs. These are robustness checks, not a basis for overturning source exclusions. The reason for every exclusion was not recovered. The two orientations must not be added as independent animals. Simultaneous high vs low probes cannot prove the distant site was unchanged relative to its own baseline.

## 4. Consequence for research prioritization

**Pair control.** The immediate priority is to identify where output is lost. For AUT00206 plus pyruvate count actual commands, somatic spikes, distal arrivals and inhibitory postsynaptic charge within a declared time window. A rescue per successful event can coexist with lower total inhibition per command. Use matched spike load to study metabolic recovery separately. For creatine plus pyruvate record terminal ATP, phosphocreatine if resolved, local pH and latency after recovery. Keep exposure-adjusted ranks unchanged. No WWOX intervention, target exposure, pH-mediated HCN deficit, therapeutic sequence or pediatric benefit was demonstrated by the public comparisons.

## Reproduction and limits

[Questions](plan253.md) were fixed after learning the published direction and before reading individual workbook values. Targeted results, captions, methods and selected original numerical tables. The figures lack the identifiers required for a clustered animal-level inference across assays. Calculations are descriptive. No raw workbook is redistributed. Python with NumPy and standard library, from this directory. Use the published source workbook above and Figshare file 42241947. Both programs verify hashes. All aggregate exports were reproduced in a second directory and matched byte for byte.

```sh
python3 arrival253.py "$SOURCE_XLSX" "$OUT"
python3 dual253.py "$DOUBLE_PROBE_PRISM" "$OUT"
```

## Next four

1. Reconstruct the time and concentration response of norepinephrine, dopamine and serotonin against contemporaneous potassium and control conditions.
2. Ask whether potassium changes state itself, locomotor opportunity or precision at equal work.
3. Identify the direction of the feedback from noradrenaline to astrocyte pH, potassium uptake and extracellular volume.
4. Distinguish buffering from excess suppression when pairing an energy substrate with a recruitment-sensitive mechanism.
