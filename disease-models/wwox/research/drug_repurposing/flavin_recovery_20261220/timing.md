# Matching activity, energy and precursor availability

20 December 2026. **Two preparations can have the same mean ATP, ADP and riboflavin exposure yet differ in the predicted amount of new product.** Measurements need to overlap in time. Keep this constructed example separate from the electrical and optical recordings below.

## Same energy distribution in a different order

**Two-epoch example.** Use two equal periods, a high-energy state at ATP / ADP of 1,400 / 50 µM and one of the lower states below. Each trajectory spends one period in each state. Both have the same total precursor opportunity, with 80% in the first period. Under the low-tracer approximation, weight the [isolated RFK ATP term](competition.md) by that opportunity. Apparent biochemical constants come from [PMID 32649804, Table 1 and Fig. 2](https://doi.org/10.1096/fj.202000566R).

| Lower state, ATP / ADP in µM | Lower state first | Higher state first | Ratio |
|---|---:|---:|---:|
| 700 / 150 | 0.836 | 0.921 | 0.908 |
| 350 / 250 | 0.651 | 0.874 | 0.744 |

The entries are dimensionless model terms. Equal weighting gives 1.000 for both ratios. Placing 80% of precursor opportunity in the second period reverses each contrast. These deliberately chosen states are not measurements of WWOX neurons. They illustrate why averages can hide a difference. They establish no administration schedule.

## End-of-train protection and recovery

**Paired threshold check.** In the [original Kokotos study, PMID 39167658, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11338267/) and [source data](https://zenodo.org/records/11122117), we used 90% of each recording's baseline reporter signal as an illustrative cut point. We retained the end-of-train and later value from the same recording.

| Arm | At or above cut point at train end | At or above 50 s later | Crossed up | Crossed down | Net change |
|---|---:|---:|---:|---:|---:|
| Control | 0 / 12 | 2 / 12 | 2 | 0 | +2 |
| Terazosin | 8 / 17 | 10 / 17 | 3 | 1 | +2 |

The late difference is real in the selected recordings and much of it was already present at train end. At 85%, the net change is +4 controls and +2 exposed. At 100%, it is +1 and +2. The cutoff is arbitrary and the groups have unequal denominators and starting signal. Neither the equal net counts at 90% nor different counts elsewhere estimate a causal rate of recovery. The [continuous analysis](energy.md) retains the full signal.

**Ketone comparison.** In a separate mouse dentate granule cell preparation [PMID 42574076, Figs. 4C–D and 6C–E](https://pmc.ncbi.nlm.nih.gov/articles/PMC13768888/), β-hydroxybutyrate reduced evoked spike output during ATP-sensitive potassium channel blockade (69.8 to 59.9 mean spikes). During GIRK blockade the authors detected no additional change (61.1 to 58.5). These are separate comparisons. A difference in significance does not establish an interaction. Whole-cell pipettes contained ATP. Fewer spikes under the same command could reduce demand, complicating interpretation of an ATP signal. The experiment measures neither flavin production nor a WWOX response.

## Consequence for an energy comparison

Measure the depth of the initial ATP drop, the remaining ATP and ADP disturbance just before the next stimulus and fidelity on that next response. Include phosphocreatine if testing a buffer. A smaller initial dip with a lower next response could reflect suppressed work or delayed restoration of reserve. Compare at common input first, retaining silent and failed preparations. Then examine overlap in achieved output as a sensitivity analysis. Restricting to surviving responders alone could bias the result. Compare viability, maturation and pH. A change in spontaneous bursts is a separate outcome.

[Reader](timing.py) · [Two-state sensitivity](synchrony.tsv) · [Threshold sensitivity](rebound.tsv). Use the same input directory as [energy](energy.md). All thresholds from 70% to 105% in steps of five are retained for all three arms. Repeated cut points and reuse of the same control recordings do not create independent tests.

```sh
python3 -B timing.py | cmp - synchrony.tsv
python3 -B timing.py INPUT_FOLDER | cmp - rebound.tsv
```
