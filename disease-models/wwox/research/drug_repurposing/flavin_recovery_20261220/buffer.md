# Creatine, evoked work and the ATP hypothesis for flavin formation

20 December 2026. **Creatine is a useful test of buffering if impaired recovery is documented.** An apparent preservation of ATP can accompany fewer evoked spikes. Conversely, preserving transmission through a metabolic insult need not improve the formation of FMN or FAD. The experiments below do not test a pairing with riboflavin in WWOX.

## A current command can be the same while spiking changes

**New analysis of Fig. 7.** [Bian et al., PMID 38126335](https://pmc.ncbi.nlm.nih.gov/articles/PMC10735228/), mouse somatosensory cortex, layers 4/5. The authors separate 16 responsive and 35 other pyramidal neurons. We recombined both groups to avoid selecting on the measured response. For each of 51 recordings we averaged evoked spike counts across the same 20 positive current levels before exposure, during creatine and after wash. The table shows means of these recording-level summaries, not independent trials at each current.

| Evoked spikes per half-second step | Before | During | Wash | During minus mean of flanks |
|---|---:|---:|---:|---:|
| All positive commands | 8.92 | 8.30 | 9.03 | −0.68 |
| Five highest commands | 15.86 | 15.03 | 15.80 | −0.80 |
| 50 pA above each cell's initial threshold | 5.80 | 4.78 | 6.04 | −1.14 |
| 50 pA above each condition's own threshold | 5.80 | 5.59 | 5.96 | −0.29 |

For positive commands, 32 recording means were below their own flanking average, 18 above and one equal. The pooled mean during exposure was lower than both flanks at each of the 20 current levels. The levels share cells. The mean exposure contrast (−0.675 spikes) exceeds the median contrast in magnitude (−0.175). The 16 selected responses explain most of the average shift. There is no estimate of the population prevalence of this response.

**Why the reference matters.** Threshold here is the first sampled current with any evoked spike. Recalculating the stimulus relative to the threshold during exposure moves the input in response to treatment. It attenuates the apparent deficit. Compare at the same input first. Separately map response against metabolic cost over a range with overlapping outputs. Restricting the primary analysis to cells that achieve the same response can remove the effect of interest.

**Source check.** Sheets F and G specify the cell columns within each group. Sheets H and I lack comparable identifiers. The first-positive estimate for group F differs from panel H during treatment (201.56 vs 195.31 pA). Aligning by position as a sensitivity check, 12/16 thresholds and 15/16 fixed-reference spike counts agree during exposure. All agree before and after. We retained the two summaries separately. Different sweeps or threshold definitions could explain discrepancies. The protocol includes ATP in the whole-cell pipette. The study does not demonstrate metabolic recovery, seizure control or a particular transmitter mechanism. The workbook supplies no animal grouping for these curves.

[Source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10735228.1/elife-89317-fig7-data1.xlsx) · [Reader](creatine.py) · [Aggregate contrasts](creatine.tsv)

```sh
python3 -B creatine.py elife-89317-fig7-data1.xlsx | cmp - creatine.tsv
```

## Energy reserve, recovery and pathological activity are separable

**Recovery after severe deprivation.** [Zur Nedden, thesis, pp. 165–173, Figs. 7.8–7.11](https://wrap.warwick.ac.uk/id/eprint/45926/) and the [later paper, PMID 23937448, abstract](https://pubmed.ncbi.nlm.nih.gov/23937448/) are treated as one evidence family. In rat hippocampal slices the thesis reports no significant baseline input–output difference in the tested groups. Time to half suppression of synaptic transmission was 128 seconds in controls, 106 with ribose plus adenine and 168 with creatine. The later paper reports more ATP and adenosine release in the precursor condition without improved transmission recovery. This is a useful counterexample to using higher ATP as the sole endpoint.

| Slice condition | Mean time to loss of presynaptic volley (min) | Evoked response after one hour (% of baseline) | Recovery group size |
|---|---:|---:|---:|
| Control | 7.2 | 21 | 5 |
| Ribose and adenine | 7.2 | 27 | 5 |
| Creatine | 11.5 | 92 | 4 |
| All three | 11.8 | 94 | 5 |

Deprivation stopped when the presynaptic volley disappeared. Duration therefore differed. The group sizes for the timing and recovery panels differ as well. The author describes epileptiform activity during deprivation in three of four creatine slices and four of four combined tests on p. 169, including a discussion of an excluded prolonged timing observation. There is no comparable control incidence here. This observation warrants separate monitoring of evoked transmission and pathological activity. It cannot establish a seizure risk. The two-point difference between the combined and creatine-only recovery means is near a ceiling and does not establish an additional benefit.

## What to measure in WWOX

**Buffer, pool and flux.** In [PMID 17185404, abstract](https://pubmed.ncbi.nlm.nih.gov/17185404/), an increase in the phosphocreatine/ATP ratio from 0.80 to 0.85 after creatine in healthy adults largely reflected lower ATP. In a separate visual activation study of nine adults ([PMID 28303591, Results for Fig. 5A and Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5706641/)), forward creatine kinase exchange flux rose by 18% with no detected change in phosphocreatine concentration. Exchange is distinct from net ATP synthesis. The [pediatric comparison](../continuous_compounds/creatine/mrs.md) also illustrates the limits of relative spectroscopy measures.

**WWOX bridge.** Our [RNA replay](handling.tsv) recovers the [existing LEGEND comparison](../continuous_compounds/creatine/README.md). CKB declines by 0.359 log2 units on the log2(1 + CPM) scale in the human organoids, but increases by 0.048 relative to the neuronal reference. SLC6A8 rises by 0.353 before adjustment. In contrast, the creatine transporter and kinase transcripts both decline in the two P17 neuronal deletion tissues. These data cannot establish low brain creatine, access to the relevant cells or a reversible buffering defect. Differentiation and cell composition remain credible alternatives.

Resolve guanidinoacetate, creatine, phosphocreatine and ATP/ADP dynamics, including recharging between successive bouts. If the second response deteriorates despite a smaller first ATP dip, distinguish temporary buffering from sustained recovery. A stronger case for B2 coupling requires improved new cofactor formation at comparable intracellular riboflavin, preserved or improved evoked information and no increase in pathological discharges. A response confined to energy or evoked function can be informative in its own right.
