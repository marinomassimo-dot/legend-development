# Replay and limitations

Targeted primary results, indexed discussion and abstracts, plus processed public GEO tables. No complete-paper certification. The study is descriptive. No null distribution of biological effects can be estimated from the nuclear pools. No adjustment for multiple tests or clinical inference.

## Reproduce

Use Python 3, NumPy and SciPy in this directory with adjacent astro_carbon, gsh_entry and nbc_buffer sources at the same revision. F contains public matrices in the [original layout](../astro_carbon/methods.md) with the [input hashes](../astro_carbon/inputs.tsv). Use a disposable copy.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for script in profiles bulk strata peers
do
  python3 -B "$script.py" "${F:?}"
done
python3 -B summarise.py
python3 -B budget.py
python3 -B checks.py
```

[profiles.py](profiles.py) reuses the [selection and overlap estimators](../astro_carbon/feedback.py). Main requires at least three of eight astrocyte markers, at most one other lineage flag, one non-Ttr plexus marker at most, and at least 500 UMIs excluding Ttr. Strict excludes these flags. Wider requires two astrocyte markers. Main results divide weighted UMIs by weighted depth. Omission bounds remove one nucleus without refitting. The largest share refers to the weighted Slc9a1 numerator. Overlap uses ridge logistic weighting and includes Ttr detection and abundance. Ttr imbalance can concentrate weight on a few cells.

[summarise.py](summarise.py) reports sensitivity across exact matching strata. Define bins of log2(depth/500) with 1, 2, 3 or 4 bins per doubling, eight offsets per width. The default has one bin and zero offset. Match on astrocyte marker number capped at five, thirds of the pooled difference in detected late vs early markers and detection of any reactivity marker. Use the smaller count of each retained stratum as its common mass. Compare with and without matching Ttr detection. Gate and bin variations change the retained population. No imputed zeros or added pseudocounts.

[strata.py](strata.py) examines the post hoc split across Gfap alone, the four other markers and their union. [peers.py](peers.py) recomputes weighted contrasts for the 150 archived [Slc9a1 peers](../nbc_buffer/peers.tsv) matched on pooled abundance and selected share. Interaction is the marker-positive fold divided by marker-negative fold, with zero or undefined denominators excluded. Technical comparisons use the same nuclei and partially overlapping reference data. Matching is approximate and does not address gene-specific dropout, cell size or conditioning on a downstream response. [bulk.py](bulk.py) uses the regional [loader](../astro_carbon/analysis.py). Juvenile TPM sums are coding transcript proxies from release 92 excluding incomplete CDS. P47T and organoid comparisons use library-scaled gene counts. The eight-marker denominator uses a geometric mean.

## Conditional sodium costs

[budget.py](budget.py) uses idealized [GLT-1 coupling](https://pubmed.ncbi.nlm.nih.gov/9822723/), [inward NBCe1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4560583/), [NHE1 exchange](https://doi.org/10.1152/physrev.00042.2016) and [pump stoichiometry](https://pmc.ncbi.nlm.nih.gov/articles/PMC10480117/). The latter two are secondary references for the accounting assumptions.

- For g glutamate removed per unit offered, 3g sodium and g protons enter via EAAT. Include a separate fixed acid load h. Each inward NBCe1 sodium supplies two bicarbonates, each NHE1 sodium removes one proton. For fraction f handled by NHE1, sodium per acid equivalent a = (1 + f)/2. Assume local CO₂ handling and fixed acid equivalents. This compares routes that could support the same pH, without computing pH.
- Sodium load = 3g + a(g+h). Cost to expel this sodium = load/3 ATP. Let P be sodium turnover capacity and T ATP available to pumping after other work, both per offered glutamate. Ceiling = clip((min(P,3T)−ah)/(3+a),0,1). At g = 1 report any unpaid sodium. Parameters are arbitrary, with no RNA scaling. This omits glutamine synthesis costs, basal leaks, potassium limitation, alternative extrusion and metabolic feedback.
- Independently, the relative inward EAAT equilibrium factor at 310 K is 10^Δ(pHi−pHo) divided by r³ k exp(2FΔV/RT), with r fold change in Naᵢ/Naₒ, k fold change in Kₒ/Kᵢ and depolarization in volts. Assume fixed glutamate gradient. Thus at fixed k and voltage the break-even r = 10^(ΔpH/3). A factor below one indicates weaker relative drive, without establishing reversal. No concentrations, fluxes or presynaptic effects were fitted.
