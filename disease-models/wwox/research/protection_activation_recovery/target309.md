# Cycle 309 · Which cell pays for stronger inhibition?

The same gain of tonic inhibition could help a principal neuron control excessive firing or prevent an interneuron from joining the next response. The cell receiving the added inhibition changes the prediction. Test recruitment and target restraint together before assigning value to a longer response.

## 1 · Does the delta signal survive a cell comparison?

**Within hippocampus.** [P17 neuronal deletion](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), one pool per condition. Partition the [308](exchange308.md) matched support by detection of Prox1, Calb1 and either Dcx or Sox11. [Results](states309.tsv) are the ratio of weighted mean Gabrd UMI per million in excitatory-enriched nuclei. Support is the sum of smaller stratum counts.

| Detected markers | Support | Raw UMI control / loss on support | Loss/control | Relative to Gabrg2 |
|---|---:|---:|---:|---:|
| All | 868 | 147 / 45 | 0.339 | 0.320 |
| Prox1 | 287 | 92 / 29 | 0.347 | 0.393 |
| Prox1 undetected | 581 | 55 / 16 | 0.323 | 0.272 |
| Prox1 and Calb1, Dcx and Sox11 undetected | 34 | 34 / 1 | 0.130 | 0.162 |
| Prox1 and either Dcx or Sox11 | 110 | 21 / 11 | 0.327 | 0.328 |

A change in the relative representation of the first two marker-defined subsets cannot on its own explain the pooled sign. The proposed stronger loss in a mature granule-like subset remains unresolved. It has only one mutant molecule and loses it under the three-marker gate. Marker absence cannot establish maturity, location or cell fate. No individual animal uncertainty is recoverable.

**Cortical challenge.** [Independent public postnatal mosaic screen](https://cells.ucsc.edu/?ds=whole-brain-perturb), [code](mosaic309.py), [pinned files](mosaic309.sha256), [rows](mosaic309.tsv). Reuse [302](class302.py) guide labels and eight predicted cortical subclasses. Compare Wwox guides with both non-targeting and safe-targeting guides on common mouse, subclass, batch, depth quintile and guide UMI tertile support. Use smaller-arm weights per stratum. First reproduce the guide-matched excitatory Grin2d result (1.1606581 against non-targeting). Independent preparation and region, no proof of biallelic disruption or residual protein.

| Group | Wwox-labelled nuclei / mice / litters | Gabrd vs non-target / safe | Gabrd relative to Gabrg2 | Wwox RNA vs non-target / safe |
|---|---|---|---|---|
| Glutamatergic | 337 / 59 / 8 | 1.021 / 1.008 | 0.995 / 1.015 | 0.999 / 1.020 |
| Pvalb | 95 / 44 / 8 | 1.083 / 1.106 | 1.035 / 1.039 | 0.781 / 0.755 |

Loss of RNA is not a necessary consequence of gene disruption. Nevertheless the excitatory screen provides little internal RNA evidence of a changed target, making a negative result difficult to interpret. Pvalb Gabrd relative to Gabrg2 ranged from 1.011 to 1.062 against non-targeting controls across litter omissions. The much smaller relative contrast cannot establish a compensatory receptor increase. Keep a PV-specific risk open without asserting it. Matching changes the population, and neither omission nor control choice creates a new cohort.

## 2 · Two directions of potassium flux

**Ion evidence.** In [PMID 20211979](https://pmc.ncbi.nlm.nih.gov/articles/PMC2876807/), Fig. 2 and Results, intense GABAergic stimulation gave a 6.09 mM potassium rise in rat CA1 (n=4), reduced 71.2% by nonselective furosemide. [PMID 37537840](https://pmc.ncbi.nlm.nih.gov/articles/PMC10480490/), Fig. 1B, reports the other direction under glutamatergic drive. The potassium transient increased from 0.72 to 0.80 mM under KCC2 block (13 electrode comparisons). Different stimuli and compartments. Neither measures the effect of OV350 in WWOX.

**Finite reservoir.** [Illustration](finite309.py) and [grid](finite309.tsv). Relative to resting external K of 1, set initial internal K to 35, external Cl to 31 and equilibrium internal chloride R to 31/35. Introduce initial relative internal chloride excess a and external K excess b. Write c and y for the subsequent excesses, with r the volume inside divided by that outside. Use intracellular K = 35 + R(c − a), external Cl = 31 − rR(c − a), dc/dt = g log(Ko Clo / Ki Cli), dy/dt = −rR dc/dt − hy. Conserve chloride and account for K entering the sink. Test g = 1 or 2 in arbitrary time units. No fitted rates, volume regulation, continuing channels, membrane voltage or drug effect.

With a = 0.5, b = 2, h = 1 and r = 4, doubling g raises residual chloride excess at t = 0.25 (0.618 to 0.686), while lowering external K excess (1.193 to 0.994). At t = 2 it lowers chloride (0.546 to 0.538) but raises K (0.416 to 0.468). Therefore an apparent chloride gain may coincide with a K cost. For an illustrative permeability ratio of 0.2 and bicarbonate 3.75 inside and 6 outside, the predicted mixed reversal contrast vanishes with respective pH differences of −0.046 and +0.005 at equal CO2. These are cancellation thresholds from a sensitivity calculation, not measured pH changes. Interpret reversal only alongside ion-specific measurements.

## 3 · Apparent target differences seldom repeat

**Split records.** Reuse the [same public Allen r2.1 recordings](window307.md) and 44 time-matched sweep contrasts from ten Pvalb-to-excitatory target pairs, eight drivers in eight slices. [Code](split309.py) recomputes the original time assignments and enumerates every possible half-split of matched contrasts within each dyad, keeping simultaneous targets together. A direction repeats when the same target alone meets the positive late criterion in both halves. Each dyad receives equal total weight. [Table](split309.tsv) shows unconditional frequencies and repeat fractions conditional on a mixed first half.

| Late criterion, zero margin | Mixed in full data | Mixed in first half | Same direction conditional on mixed | Opposite direction conditional on mixed |
|---|---:|---:|---:|---:|
| Raw | 2/10 | 37.7% | 0% | 16.4% |
| Raw, baseline-adjusted and pre-gap-adjusted | 7/10 | 57.6% | 31.2% | 27.0% |

With ≥4 contrasts, six dyads remain and the combined criterion gives 28.8% same versus 8.1% opposite. Only two have ≥6. Repeated partitioning of the same observations estimates internal fragility. Temporal drift, measurement noise and true differences can coexist. This is neither an independent holdout nor a WWOX result. Drop the claim that a single discordance identifies which target should receive the additional intervention.

**Cost of control.** The useful effect I could be the reduction in excess target spikes in a prespecified late window attributable to inhibition, relative to a matched excitatory drive, with timing and weak-input response preserved. In the same observations the presynaptic ATP expenditure A per useful effect is (A/G) × (G/I) for released GABA G. These recordings supply voltage contrasts only. ATP consumption, GABA release and the counterfactual spikes are missing. No ratio is identifiable, and signed or near-zero effects require absolute values and failures. This is a measurement proposal combining the release, energy and target questions.

## 4 · Intervention depends on which cell is inhibited

**Circuit sign.** In [PMID 24027099](https://pmc.ncbi.nlm.nih.gov/articles/PMC3882765/), Figs. 4, 6, 8 and 10, interneuron Gabrd deletion reduced molecular layer interneuron tonic current (13.3 to 3.5 pA). Principal cell spontaneous inhibition increased with no detected miniature change. At the highest current step CA1 spike count fell from 21.3 to 12.2 (12 cells per group, 4–5 mice). Developmental deletion in a GAD65-defined population cannot establish the inverse effect of acute drug exposure in Pvalb cells.

**Cell state.** In [PMID 37448697](https://pmc.ncbi.nlm.nih.gov/articles/PMC10336215/), Figs. 1D and 2D, NMDA exposure increased etomidate-enhanced tonic current density in SST cells (0.198 to 0.413 pA/pF, 7 and 6 cells) and reduced it in fast-spiking PV cells (1.222 to 0.568, 6 and 5 cells). Distinct groups, no paired within-cell rescue or formal test of the interaction used here. Pharmacologically enhanced currents cannot calibrate endogenous activity in WOREE.

**Regional challenge.** [PMID 38287860](https://pubmed.ncbi.nlm.nih.gov/38287860/) reports loss of cortical and thalamic tonic inhibition in a gamma2 mutant, recovery of tonic current with ganaxolone and suppression of spike-wave discharges. In [PMID 19966779](https://pubmed.ncbi.nlm.nih.gov/19966779/) enhanced thalamic tonic inhibition and impaired GAT-1 uptake in other genetic absence models support the opposite concern. Abstracts only. Different models, no demonstration of a therapeutic set point in WOREE.

**Decision.** Separate principal-cell rescue from lost recruitment of inhibitory cells. Keep ganaxolone with tiagabine on hold. Retain the phasic comparisons with OV350 only if direct presynaptic recruitment, native inhibition and useful response are measured. No kinetic or transcript finding here improves confidence in joint brain delivery. Explore First shifted attention to the interneuron as a potential recipient of an unwanted inhibitory gain. Galeno kept delivery separate. All four tables replayed byte for byte from the public inputs. Run the three Python files with the preceding input caches as described in their headers.

## Next four

1. Does a postnatal cortical Pvalb signal survive matched guide and gene controls, and is a comparable thalamic stratum actually informative?
2. Can stronger tonic conductance improve weak interneuron recruitment under a depolarizing reversal, yet reduce recruitment under another chloride or input history?
3. Is response reliability better captured by spike timing, failures or absolute output across multiple intervals, with the recording order and baseline held comparable?
4. Which partner could distinguish a phasic benefit from a tonic recruitment cost, and what direct functional or delivery result would rule it out?
