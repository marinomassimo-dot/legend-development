# Preserving energy during activity and recovering after activity

20 December 2026. LEGEND secondary analyses. Each experiment below concerns neural tissue outside WWOX. None measured new FMN or FAD. They help decide whether a putative riboflavin adjunct merits a conversion test in [WWOX models](organoid.md).

## Terminal ATP reporter under limited glucose

**Preservation accounts for 15.00 of 20.42 percentage points** of the late difference between terazosin and control. A smaller additional rise after stimulation is plausible. This comparison cannot determine whether the compound changed a recovery rate at equal work.

We reconciled all 39 traces from Kokotos et al., [PMID 39167658, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11338267/) with the [authors' Fig. 2B–D data](https://doi.org/10.5281/zenodo.11122117). Each selected hippocampal neuron came from a separate coverslip. All received 600 commanded stimuli at 10 Hz. The sensor is ratiometric. Percentages use each recording's baseline. Values in the last two columns are gains over the recording's own end value, in points.

| Arm | Recordings | Rest ratio | End (%) | 50 s later (%) | Gain at 50 s | Mean gain over 50 frames |
|---|---:|---:|---:|---:|---:|---:|
| Control | 12 | 1.63 | 70.68 | 77.08 | 6.40 | 3.16 |
| Terazosin | 17 | 2.51 | 85.67 | 97.50 | 11.83 | 8.07 |
| PGK1 overexpression | 10 | 1.62 | 88.09 | 107.55 | 19.46 | 14.86 |

The new trace analysis gives a mean gain advantage of 3.63 points in the first half and 6.20 in the second. For all 50 frames together the difference is 4.91 points, ranging from 3.14 to 7.63 after deleting one recording per arm. The 50 s increment difference is 5.43 points. The earlier [coverslip bootstrap interval](../continuous_compounds/terazosin/README.md) for this last difference spans −3.20 to +13.64. A deletion range assesses single-record leverage and says little about precision across cultures.

Only 7/17 treated recordings fall within the control rest-ratio range, and 5/17 within the control end range. The 50 s gain difference remains positive in these separate subsets (+7.27 and +6.98). Both variables were observed after exposure. Restriction can select responders and cannot emulate randomization. Cells without a detectable activity response were filtered. The separate vesicle assay does not establish equivalent work in each ATP recording. PGK1 overexpression shares controls. Exposure and target specificity remain additional questions.

## Axon function and ATP can diverge

**Electrical output can conceal a lower ATP reporter signal.** In Trevisiol et al., [PMID 28414271](https://elifesciences.org/articles/24241), intact mouse optic nerve conduction and an axonal ATP reporter were recorded together. At 100 Hz with lactate replacing glucose, the average compound action potential (CAP) area was 2.26 points higher while the ATP reporter was 12.63 points lower. These are endpoint averages over the final 15 seconds of stimulation. They say nothing directly about adding lactate to glucose or to riboflavin.

| Substrate | Nerves | 16 Hz CAP / ATP (%) | 100 Hz CAP / ATP (%) |
|---|---:|---:|---:|
| Glucose | 5 | 94.95 / 91.63 | 66.41 / 68.92 |
| Lactate | 3 | 95.51 / 92.68 | 68.67 / 56.29 |
| Pyruvate | 3 | 89.26 / 81.97 | 58.76 / 47.37 |

For lactate versus glucose at 100 Hz, omitting one nerve from each group gives CAP +0.11 to +5.12 and ATP −18.26 to −8.36 points. Neither comparable group means nor non-significant differences establish equivalence. The second series with lower glucose and blocked monocarboxylate handling also shows disproportionate ATP changes. With AR-C155858, ATP changes by −34.93 points and CAP by −6.72 using all available measurements or −9.31 using only arithmetically compatible rows. Endogenous lactate support and replacement by an external substrate ask different questions.

**Recovery onset also separates the measures.** In a different experiment from the same paper, after glucose deprivation and reperfusion, CAP recovery was detected at 3.13 minutes on average and ATP recovery at 12.62 (four nerves, mean delay 9.49 minutes). All four CAP onsets precede every ATP onset. The corresponding mean delays were 0.60 and 0.28 minutes after mitochondrial blockade alone or combined blockade and deprivation. The authors used baseline-dependent detection thresholds. Optical sampling covers a surface field while CAP represents the whole nerve. This limits any claim about temporal order in a single axon.

## Cell class and substrate

**The fuel comparison depends on which response is measured.** Bredvik et al., [preprint PMID 38895313](https://pmc.ncbi.nlm.nih.gov/articles/PMC11185772/), Fig. 2D–E, reports 30 s recovery of an ATP reporter after 600 commanded stimuli. In inhibitory neurons the means were 6.949% with lactate plus pyruvate (6 cells) and 1.463% with β-hydroxybutyrate (9). In excitatory neurons they were 1.736% (6) and 2.554% (12). The two within-class tests cannot establish an interaction. The example averages in Fig. 2C and the endpoint panels use different counts. In Fig. 3C, a separate repeated-use assay with glycolysis inhibited, the median for inhibitory cells to reach the vesicle retrieval threshold was 11.5 trains under racemic β-hydroxybutyrate and was unreached through 16 with lactate plus pyruvate. The mixture cannot identify a single active ingredient. These results do not test dietary interventions, isolated D-isomer efficacy or a WWOX-specific treatment.

## Reproduction

Use an input folder containing the two Kokotos CSVs from [Zenodo 11122117](https://doi.org/10.5281/zenodo.11122117), CC BY 4.0, and Trevisiol's original [Fig. 3](https://cdn.elifesciences.org/articles/24241/elife-24241-fig3-data1-v2.xlsx) and [Fig. 5](https://cdn.elifesciences.org/articles/24241/elife-24241-fig5-data1-v2.xlsx) workbooks. The scripts verify SHA-256 values before analysis. Attribution remains with the original investigators. LEGEND calculated the additional contrasts. The preprint was checked at the indicated panels only.

```sh
python3 -B terminals.py INPUT_FOLDER | cmp - terminals.tsv
python3 -B axons.py INPUT_FOLDER | cmp - axons.tsv
```

[Terminal analysis](terminals.py) · [Results](terminals.tsv) · [Nerve analysis](axons.py) · [Results](axons.tsv)

Trace coordinates are one-based. Frames 1–10 average to 1. Windows 72–76 and 123–127 reproduce both deposited endpoints within 0.00000001 for all records. Frames 77–126 quantify the intervening shape and overlap the final endpoint. Repeated frames, omissions and frequencies are dependent. In Fig. 5A,B, all 33 ATP/CAP pairs agree with Fig5S1-B to rounding. In Fig. 5C,D, six CAP rows accompany five ATP rows per inhibitor. Matching all three ratios to Fig. 5F at once selects CAP worksheet rows 6,7,9,10,11 for D-lactate and 7–11 for AR-C155858. This arithmetic check cannot recover specimen identifiers. The marginal analyses retain every available endpoint.
