# Replay and limitations

Public processed data and model outputs only. Targeted legends, indexed passages and abstracts were checked. No full-text certification. No matched WWOX NBCe1 activity perturbation was found in the material reviewed.

## Reproduce

Use Python 3, NumPy, SciPy, xlrd and openpyxl in this directory with the adjacent astro_carbon and gsh_entry directories at the same revision. F is the root with the five regional inputs and the four feature and count files in the [original manifest](../astro_carbon/inputs.tsv). Follow the [directory layout](../astro_carbon/methods.md). Use a disposable copy.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B pools.py "${F:?}"
python3 -B bulk.py "${F:?}"
python3 -B redraw.py "${F:?}"
python3 -B challenge.py "${E:?}"
python3 -B mixture.py "${F:?}"
python3 -B cycles.py
python3 -B checks.py
```

E contains the GSE272573 and GSE237321 processed files with hashes in [rival inputs](../astro_carbon/rival_inputs.tsv). Compare ratios within libraries before taking group means. Counts in the injury study use identical library scales within each ratio. Compare IP and input separately. These independent comparisons provide alternative explanations only.

## Transcript sensitivity

[pools.py](pools.py) uses the [prior selectors](../astro_carbon/feedback.py) and [balancing](../astro_carbon/balance.py). Select at least 3 of 8 astrocyte markers, at most one other lineage flag and one non-Ttr plexus marker, at least 500 UMIs excluding Ttr. Full weighting uses depth, stage, contamination, reactivity and Ttr. Clean excludes all other lineage and plexus flags. Wide requires two markers. Basic omits some adjustments. The test panel is held out of the stage lists. Vascular and oligodendroglial checks require at least two respective markers, at most one astrocyte marker, zero plexus flags and depth adjustment. No cell identity is certain. Efficiencies and fixed-weight single nucleus omissions are diagnostics. Data columns beginning rate are per million for genes and dimensionless for ratios.

[redraw.py](redraw.py) repeats equal-depth molecule thinning with reassignment and calculates ratios within the same technical draw. Compare unweighted means with full state and plexus adjustment after recall. The latter can concentrate weights in sparse cells. This reuses the [genome-wide loader](../astro_carbon/background.py) and the original pools, with new endpoints. A zero denominator gives an undefined result. The redraw counts describe sensitivity to processing only.

[bulk.py](bulk.py) executes the five-file loading section of the [regional analysis](../astro_carbon/analysis.py) with the new ion transport panel and checks those input hashes. Syn and global use mouse release 92 coding proxies excluding incomplete CDS. P47T and organoid values use library scaled gene counts. Divide each library by its own denominator then compare group means, with single-library omissions. The astro reference is the geometric mean of eight markers. Differences between TPM and counts, glial abundance and stage block quantitative pooling.

[Relative ranks](redraw.tsv) use pooled counts and the fraction in the eligible molecule pool of the original background script, with 50 or 150 nearest genes in log space. This does not exactly match cell specificity or transcript length. Exclude all new targets, marker lists and previous matched panel. Calculate the midrank of (loss − control)/(loss + control) among defined peers. Blank direction counts apply to percentile rows. Technical quantiles are descriptive. No animal-level inference, multiplicity test or probability of benefit.

## Additional tests

[mixture.py](mixture.py) uses the same five study inputs and GSE52564 spreadsheets in F/geo/GSE52564_raw. [Reference](reference.tsv) records hashes and the published second column for each fraction. Compare within each gene, accounting for differing cell ages. Human CA symbols correspond to mouse Car. Panels use geometric means across positive marker values. Astro uses the eight markers in the original code. Glia uses Aldh1l1, Aqp4 and Gja1. Mature uses Mbp, Mag, Mog and Plp1. Lineage uses Sox10, Olig1 and Olig2. Vas uses Cldn5, Flt1, Pecam1 and Kdr. Check each single marker and single library omission separately. These comparisons bracket alternative reference choices. No panel establishes stable counts.

[cycles.py](cycles.py) evaluates two independent, deliberately uncalibrated scenarios. Neither uses RNA as a kinetic parameter.

1. For 1 sodium and 2 bicarbonate ions entering, net charge is −1. Reversal voltage in volts equals RT/F × ln[(Naᵢ/Naₒ)(Bᵢ/Bₒ)²]. Bᵢ/Bₒ is the bicarbonate ratio approximated by (CO₂ᵢ/CO₂ₒ) × 10^(pHᵢ−pHₒ), assuming local equilibrium and identical apparent pK. At 310 K, voltage above reversal favors inward transfer. No channel current, enzyme rate or measured WWOX gradients enter this calculation.
2. For small displacements of one sign, a linear buffer of relative capacity b receives repeated equal acid pulses. Each causes a step of 1/b. Residual before the next pulse equals the preceding peak times exp(−gap × c/b), with relative clearance c and gap in reference time constants. The output is scaled to the reference first peak. Check 75 combinations over five pulses. The case c = 0.6 explores the magnitude of an external rate effect under a different, alkaline challenge. The model cannot infer that an acid load in WWOX has that response. It excludes saturation, feedback, sign changes and tissue geometry. Fast and slow components must be measured separately.
