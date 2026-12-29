# Replay and limitations

Public processed data and model outputs only. Targeted legends, indexed passages and abstracts were checked. No full-text certification. No matched WWOX alpha2 activity perturbation was found in the material reviewed.

## Reproduce

Use Python 3, NumPy SciPy and openpyxl in this directory with the adjacent astro_carbon and gsh_entry directories at the same revision. F is the root with the five regional inputs and the four feature and count files in the [original manifest](../astro_carbon/inputs.tsv). Follow the [directory layout](../astro_carbon/methods.md). Use a disposable copy.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B pools.py "${F:?}"
python3 -B bulk.py "${F:?}"
python3 -B redraw.py "${F:?}"
python3 -B challenge.py "${E:?}"
python3 -B gradients.py
python3 -B checks.py
```

E contains the GSE272573 and GSE237321 processed files with hashes in [rival inputs](../astro_carbon/rival_inputs.tsv). Compare ratios within libraries before taking group means. Counts in the injury study use identical library scales within each ratio. Compare IP and input separately. These independent comparisons provide alternative explanations only.

## Transcript sensitivity

[pools.py](pools.py) uses the [prior selectors](../astro_carbon/feedback.py) and [balancing](../astro_carbon/balance.py). Select at least 3 of 8 astrocyte markers, at most one other lineage flag and one non-Ttr plexus marker, at least 500 UMIs excluding Ttr. Full weighting uses depth, stage, contamination, reactivity and Ttr. Clean excludes all other lineage and plexus flags. Wide requires two markers. Basic omits some adjustments. The test panel is held out of the stage lists. Vascular and oligodendroglial checks require at least two respective markers, at most one astrocyte marker, zero plexus flags and depth adjustment. No cell identity is certain. Efficiencies and fixed-weight single nucleus omissions are diagnostics. Data columns beginning rate are per million for genes and dimensionless for ratios.

[redraw.py](redraw.py) repeats equal-depth molecule thinning with reassignment and calculates ratios within the same technical draw. Compare unweighted means with full state and plexus adjustment after recall. The latter can concentrate weights in sparse cells. This reuses the [genome-wide loader](../astro_carbon/background.py) and the original pools, with new endpoints. A zero denominator gives an undefined result. The redraw counts describe sensitivity to processing only.

[bulk.py](bulk.py) executes the five-file loading section of the [regional analysis](../astro_carbon/analysis.py) with the new ion transport panel and checks those input hashes. Syn and global use mouse release 92 coding proxies excluding incomplete CDS. P47T and organoid values use library scaled gene counts. Divide each library by its own denominator then compare group means, with single-library omissions. The astro reference is the geometric mean of eight markers. Summing Slc38a3 and Slc38a5 is a descriptive RNA index, with no equivalence of cellular location, transport rates or substrates. Differences between TPM and counts, glial abundance and stage block quantitative pooling.

[Relative ranks](redraw.tsv) use pooled counts and the fraction in the eligible molecule pool of the original background script, with 50 or 150 nearest genes in log space. This does not exactly match cell specificity or transcript length. Exclude all new targets, marker lists and previous matched panel. Calculate the midrank of (loss − control)/(loss + control) among defined peers. Blank direction counts apply to percentile rows. Technical quantiles are descriptive. No animal-level inference, multiplicity test or probability of benefit.

## Thermodynamic sensitivity

[gradients.py](gradients.py) uses the coupled cycles only. Use r for the fold change in Naᵢ/Naₒ, h for the change in pHᵢ − pHₒ, k for fold change in Kₒ/Kᵢ, and q and g for respective changes in glutamine and glutamate inside/outside ratios. Positive ΔV means depolarization in volts. Assume ideal activities and 310 K.

- Outward SNAT3 transports one glutamine and one sodium out with one proton in. Its relative factor is r × q × 10^h.
- Inward GLT-1 transports three sodium, a proton and a glutamate anion in with one potassium out. Net charge is +2 inward. Its relative factor is 10^h / (r³ × k × g × exp(2FΔV/RT)).
- Set q = g = 1 for the table. Greater thermodynamic drive need not increase transport, especially near saturation. Voltage, gradients and work are coupled in vivo. No WWOX concentrations or rates were inferred.
- If alpha2 supplies fraction f of two pump contributions and loses fraction d, maintaining turnover requires alpha1 fold = 1 + fd/(1−f). This is a sensitivity check only.
