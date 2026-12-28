# Cycle 114 · When early success selects the surviving episodes

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Two apparent enrichments diminish under more demanding controls. Other transcript sets show similar overlap in the mosaic screen. Selecting awakenings that already lasted a minute raises apparent persistence. The molecular and sleep comparisons ask different questions and share no biological samples.

## 1 · Does the potassium overlap single out HCN2?

**Substitution.** [Analysis note](specificity_plan.md), [results](specificity.tsv) and [code](specificity.py). Same guide-labelled [preprint screen](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), PMID 42039528. In 278 profiles holding subclass and depth fifth fixed, the joint Adrb1/Hcn2 and Gabbr1/Gabbr2/Kcnj3/Kcnj6 count exceeded expectation by 8.27. Substitute Hcn4 and the excess is 7.49. Substitute Kcna1/Kcna6 for the inward rectifiers and it is 7.17. Substitute Adra1b for Adrb1 and it falls to 1.32. Margins differ and the markers are correlated. Withdraw any claim of selective HCN2 or GIRK coupling from these data.

**Source.** Adding mouse to subclass and depth reduces the excess to 2.33 profiles, versus 2.50 with Hcn4. This adjustment leaves only 40 profiles in strata where both blocks vary and 115 singletons for the original contrast. Of the 92 overlaps, 82 are forced by the margins and at most 97 are possible. Sparse stratification limits resolution. A source contribution remains plausible. An absence of association is unproven.

## 2 · An alternative to increased enzyme activity

**Scaffold.** All 109 guide profiles with both receptor subunits, Adrb1 and Hcn2 also have Kctd16. Expected overlap with the GABA-B and Kctd16 block is 107.73. With Kctd12 the comparison is 53 vs 53.23. Co-detection justifies asking where the proteins are. It offers little evidence for selective assembly.

**Opposite mechanisms.** In [mouse ventral tegmental dopamine neurons, abstract](https://pubmed.ncbi.nlm.nih.gov/39914775/), PMID 39914775, KCTD16 links HCN2/3-containing channels to GABA-B receptors. Hyperpolarization recruits a current opposing late inhibition. [Hippocampal KCTD12/16 complexes, Fig. 9 and abstract](https://pmc.ncbi.nlm.nih.gov/articles/PMC6596860/), PMID 28003345, can instead prolong slow inhibitory currents. [Thalamic spindle recordings, Fig. 4 and abstract](https://pubmed.ncbi.nlm.nih.gov/29106983/), PMID 29106983, link KCTD16 to both strength and frequency without identifying the relevant HCN complex. The earlier beta interaction survived potassium-current suppression. Compare cAMP-dependent facilitation at fixed voltage with voltage recruitment during an intact inhibitory potential. A pathway-selective result in one population cannot determine the sign in another.

## 3 · Recalculate persistence with a different starting line

**Wake survival.** Derived from [Sleep-EDF Database Expanded v1.0.0, B. Kemp and colleagues, PhysioNet](https://doi.org/10.13026/C2X676), SC hypnograms, [ODC Attribution 1.0](https://physionet.org/content/sleep-edfx/view-license/1.0.0/). Public adults, 153 recordings in 78 people. Each run of scored wake bounded by sleep before and after counts once. Merge adjacent identical stages, retain gaps as unknown. Movement and unknown boundaries are excluded. Results average within person over available nights and weight people equally. [Aggregate counts](wake.tsv) and [paired results](wake_pairs.tsv).

| Already awake | Target | Eligible runs | Retained | Pooled | Equal person |
| --- | --- | ---: | ---: | ---: | ---: |
| 30 s | 120 s | 3,371 | 1,061 | 31.47% | 31.63% |
| 60 s | 120 s | 1,955 | 1,061 | 54.27% | 52.11% |
| 60 s | 150 s | 1,955 | 879 | 44.96% | 42.99% |

**Selection.** The same numerator survives the first two definitions. Even over equal additional 90-second windows, the difference is 11.36 percentage points. This can arise from changing hazard or a mixture of short and long episodes. Including all sleep-to-wake entries regardless of what follows raises the first estimate to 35.83%, mixing final awakenings with other boundaries. No evidence that excluding early failures improves any participant. Compare [adult survival analysis, Figs. 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3469724/), PMID 22727943, where minimum duration influenced the age contrast.

**Repeatability.** Among 75 people with both nights, survival from 30 to 120 seconds averaged 32.89% then 32.25%. Person rank correlation was only 0.269. The stage contrast (REM minus stage 2) reversed from +4.06 points in 56 paired people on night one to −4.35 in 63 on night two. The eligible sets change. Use a common subset and preceding history before interpreting stage. No directional stage claim. Adult scoring at 30 s cannot resolve a brief movement, task response or seizure mechanism.

## 4 · Why physiological improvement can mislead

**Function.** [Tiagabine crossover, Fig. 1C](https://pmc.ncbi.nlm.nih.gov/articles/PMC3738040/), PMID 23997364. In 12 adults, increased slow-wave sleep coexisted with smaller overnight gains on a trained sequence (2.50 versus 5.03 correct sequences per 30 s). Training, motor execution and sleep physiology require different endpoints. This is a reason for a performance control on ganaxolone plus tiagabine. There was no combination or WWOX test. Retain the hold and check trained and untrained responses separately.

**Replay.** In this folder run `python3 specificity.py CACHE OUTPUT` after cycle 113. Separately run `python3 get_hypnograms.py SLEEP` and `python3 wake.py SLEEP OUTPUT` with Python 3.11+ and NumPy. [Acquisition](get_hypnograms.py) checks all source hashes before dropping EDF headers. [Analysis](wake.py) exports aggregates only. Night zero denotes both visits pooled within person. The second landmark and target determine the second comparison column. No participant-level files are included.

**Next four questions.** Does Hcn3 provide support for the proposed complex? Can presynaptic effects mimic a postsynaptic mechanism? Does the stage comparison hold in exactly the same people when prior history is defined over five minutes? Which available pair has direct evidence for preserved timing under repeated demand?
