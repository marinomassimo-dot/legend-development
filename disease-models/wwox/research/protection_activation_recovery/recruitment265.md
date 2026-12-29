# Cycle 265 · First-spike timing and current threshold can select different explanations

**Decision.** Kcnq5 deserves a narrower question about the timing of inhibitory recruitment. Its exonic counts improved predictions of latency near threshold in one preparation. The improvement failed two transfer checks. Do not select a Kv7 opener, a specific subunit, a redox pair or a sequence of interventions from this result. No WWOX cell here has both a functional recording and the perturbation measurement.

## Same-cell challenge in public motor cortex

**Design.** See [locked choices](plan265.md), extending the passive measurements in [262](excursion262.md). Use mouse M1 L2/3 and L5 Pvalb family cells in [PMID 33184512, Methods and Extended Data Figs 4 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC8113357/). At 25°C, 246 cells from 96 mice. At 34°C, only 10 from five additional mice, all L5, with fast glutamatergic and GABAergic transmission blocked. This is a joint change of conditions. All 256 recordings were matched to expression, metadata and extracted electrophysiology by cell identifier. The temperature contrast cannot isolate temperature. Secondary IT and Sst views are kept separate.

**Current.** Separately adding log input resistance to a model including resting voltage, age, layer, RNA type, type confidence, log exon reads and log number of detected genes reduces mean squared prediction error of rheobase by 53.0% in held-out room-temperature mice. Error falls from 56.70 to 38.88 pA on the root scale. Sag ratio alone gives a 1.49% reduction on this base. With log resistance and conductance already included, sag ratio adds −0.49%, Kcnq5 −1.22%. Higher expression can therefore coexist with little predictive benefit for *whether* the first spike occurs. These passive and active features came from the same recording session.

**Latency.** The authors define the second stimulus as 20 pA above the smallest current producing a spike. On log latency for this step, Kcnq5 exon signal gives a 5.25% mouse-weighted MSE reduction beyond passive controls, from 0.712 to 0.693 on the log root-error scale. A one-SD association of +0.108 log units suggests a longer delay. Only 50/96 held-out mice improved individually. Removing one evaluation mouse at a time leaves 4.38–5.66% gain without refitting. This is neither a confidence interval nor independent validation. On voltage threshold the gain is only 0.80%. On maximum spike number it is −0.86%. Neither proves a true zero effect.

**Waveform audit.** Re-extract positive 600 ms commands from the 256 original assets, 2,359,220,279 bytes. Every available prior negative-sweep file digest matched. With first upward crossing of −10 mV preceded by a rise of at least 20 mV/ms in 1.5 ms, 245/246 room-temperature and 10/10 follow-up fitted rheobases fall within the interval from the preceding 20 pA grid point to first success. The authors fit a regression to the initial firing curve. A detector using a voltage crossing is expected to trail an onset estimate. At +20 pA the median absolute discrepancy is 0.44 ms, 222 of 244 within 0.5 ms. Retain the two without a detected spike at this command for the count outcome. No assigned latency for failures.

**Load test.** On raw room-temperature features the Kcnq5 incremental gain is −1.07% for first successful current, +1.21%, +5.19% and +3.03% for log latency at first success, +20 and +100 pA respectively. Spike number gains at +20 and +100 are −0.61% and −0.97%. With stricter baseline and sweep QC, the +20 latency gain is 5.50%, 5.03% and 6.11% at the main, lower and higher detection settings. The absolute current can differ between cells. A one-step difference and uncontrolled overdrive within a grid interval could give apparent latency selectivity. Test that explanation before assigning a timing mechanism.

**Transfer failure.** Combining intronic and exonic counts reverses the incremental +20 latency gain to −1.11% in the main preparation. Applying the exon model without refitting to the warm sample raises error by 5.21%, with one of five mice improving. This does not isolate a particular RNA species or temperature effect. RNA extraction, detection, subtypes, recording conditions and calibration are plausible alternatives. The planned criterion for prioritization fails.

## A rival can be biologically important even when it predicts poorly

**Kv1 challenge.** An independent masked method reader predicted Kcna1 first, particularly for longer latency, with Kcnq2 as a rival. Kcna1 gives +1.50% incremental latency prediction in room-temperature mice with a negative coefficient, then −2.80% in the warm follow-up. Kcnq2 gives +2.08% and +2.04% with negative coefficient. Only two of five warm mice improved for Kcnq2. In [PMID 18466749, Fig 3, results and reference to S3 and S5](https://pmc.ncbi.nlm.nih.gov/articles/PMC2730466/), DTx-I lowered current threshold from 280.8 to 159.2 pA in seven fast-spiking cells, with little evidence for a resting resistance change and a much smaller effect on far suprathreshold firing. DTx-K supported a Kv1.1 component. A transcript association with the opposite sign cannot invalidate a direct perturbation. Residual maturation and channel assembly remain plausible.

**Redox check.** Adding the predeclared five-transcript panel costs 1.45% for rheobase and 1.52% for +20 latency in the main series. Gpx1 alone costs 1.16% and 0.93%. These results lower the value of using resting RNA alone to choose a weak-input rescue. Reserve, oxidation, inducibility and second-train output remain open.

**Perturbed cortex.** Reusing [the mouse whole-brain perturbation resource](https://cells.ucsc.edu/?ds=whole-brain-perturb), [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), match Wwox guides and both control classes by source mouse, batch, subclass and depth fifth. Pvalb common weight 98, 45 mice and eight litters. Kcnq5 normalized ratios 1.36/1.38 across references, 87 guide UMIs. Kcnq2 1.02/1.00, Kcna1 1.03/1.01, Kcnj11 0.96/0.96, Abcc8 1.03/0.99 and Hcn2 1.02/1.01. Gpx1 0.51/0.55 and Gsr 1.14/1.16 are not a uniform redox shift. These are matched averages, unlike the guide-specific sensitivity in [249](subunit249.md). The same animals generated the earlier signals. Do not project an exon-derived cortical delay onto nuclear RNA from another preparation.

**Research priority.** Distinguish prompt from delayed axonal arrival, preserved spike counts with timing jitter, and true recruitment loss. Require effective late inhibitory charge at matched excitatory drive. Keep retigabine plus beta-hydroxybutyrate on hold. [PV Kcnq2 loss, PMID 35691372, Figs 5C and 7D](https://pmc.ncbi.nlm.nih.gov/articles/PMC9899633/) substantially changes retigabine response. New evidence does not establish Kv7.5 selectivity or a direction beneficial for WWOX. A redox or energy intervention would need to preserve the ability to initiate and time responses while limiting pathological discharge.

## Reproduction and safeguards

Use the [authors' frozen data](https://github.com/berenslab/mini-atlas/tree/3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9/data) and public CC BY [DANDI 000008](https://doi.org/10.48324/dandi.000008/0.211014.0809) and [000035](https://doi.org/10.48324/dandi.000035/0.211014.0808) with the 262 cache. Positive summaries, count matrices and metadata stay local. Validate join265.sha256 against the listed input files. Use a fresh cache when changing counts or negative QC. NumPy and h5py, single BLAS thread. Run from here with OUT already created. Use a separate public mosaic cache for the final command.

```
python3 positive265.py CACHE 2 Pvalb
python3 join265.py CACHE OUT
python3 predict265.py CACHE OUT
python3 verify265.py CACHE OUT
python3 wtransfer265.py MOSAIC OUT
```

Ridge penalty 1 with unpenalized mean, train-only scaling of numerical inputs, centered layer and transcript type indicators, no penalty tuning. Single predictors added to a common base. Expression log(1 + counts per million), panel mean of five log abundances. Fit on all but one mouse in the main series, weight each mouse equally in scoring. Transfer the whole main model to the later series. Positive fractional MSE reduction is better. Only the errors within the same outcome, preparation, coverage and base can be compared. performance265.tsv includes exploratory alternatives, rawfit265.tsv and validation265.tsv audit threshold definitions, wtransfer265.tsv reports unpaired transcript contrasts. Targeted results and methods, no independent model validation. Analyses involve multiple hypotheses, shared cells, correlated responses and uncertainty in generalization.

## Next four

1. Does Kcnq5 still predict timing once distance above fitted threshold and the 20 pA command grid are addressed?
2. Can exon detection, intronic signal, cell size or an expression-matched negative panel explain the apparent association?
3. Is a corresponding latency effect present in independent physiological-temperature fast-spiking cells?
4. Which findings would discriminate altered axonal timing from a metabolic recruitment defect in WWOX?
