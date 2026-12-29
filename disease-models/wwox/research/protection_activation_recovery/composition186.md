# Which signal survives a change in interneuron composition?

Cycle 186 · Public evidence, targeted figures and methods. No complete reading credit. Keplero, SCI_CODEX and Galeno supplied independent challenges. Atlas par-co185 unresolved at 2cd4d2b26b09cb9f088e54b18d0bb6d360a273fe. Starting record [cycle 185](selection185.md) at 428e1fdfe.

**Decision.** Investigate creatine kinase balance before the channel pair. Lower confidence in lactate plus pyruvate as a way to overcome impaired mitochondrial calcium signaling. Retain its value as a mechanistic comparator. Neither a subtype-specific Wwox defect nor a benefit from supplementation follows.

## 1 · Composition and measurement

**Functional heterogeneity.** [PMID 37463742, Figs. 8–9 and Table 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC10414551/) gives approximate steady firing interquartile ranges of 85–115 Hz in X94 versus 40–70 in Chrna2 and 40–60 in Calb2 cells under sustained current. The differences include input resistance and adaptation. A common SST label cannot establish equal workload. Detection of one transcript in an immature nucleus cannot identify those physiological groups.

**Observed imbalance.** In [the public screen](https://cells.ucsc.edu/?ds=whole-brain-perturb) [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/), weighted Calb2 detection in SST is 31.8% with a Wwox label versus 19.2% and 18.0% in control arms. Calb1 shows the opposite, 50.0% versus 65.2% and 63.6%. Of 28 target profiles, 8 detect Calb2, 8 Hpse, none Chrna2 and 13 Pvalb. Do not equate undetected with absent. [Balance table](balance186.tsv).

**Robustness grid.** Recalculate all 232 combinations of zero to three of eleven binary axes at three depth resolutions. Axes cover guide counts, RNA complexity, class marker, Dcx or Sox11, Calb1, Npy, Calb2, opposite class marker, Hpse, Syt2 in PV or Elfn1 in SST, and Tac1 in PV or Hpse or Cbln4 in SST. This gives 696 analyses on Wwox and each of the 425 prior size-matched backgrounds, 296,496 in total. We rechecked all 696 Wwox scenarios against the unoptimized stratum routine. The 12-source threshold below is a descriptive loss-of-support check. It was not specified before the first observations. [Full results](size186.tsv).

**Surviving contrast.** In all 696 analyses the PV/SST interaction for Ckb divided by that for Ckmt1 remains above one (1.155–2.909) and the SST kinase fold ratio stays below one (0.381–0.815). At 12 or more shared mice, median interaction ratio is 1.914 across 614 settings. In those settings SST Wwox itself ranges from 0.496 to 1.842 with only 320 below one. This strengthens the descriptive kinase pattern and leaves the link to Wwox unresolved. Matching post-perturbation markers may also condition on the response.

**Adverse case.** Both channel interactions are below one in 606 of 614 settings with at least 12 sources. At depth tenths matched on complexity, Calb1 and opposite marker detection, 12 mice remain. Kcnj11 is 0.619 while Abcc8 reaches 1.193. The kinase split still reaches 2.397. Two of 161 eligible comparator perturbations meet the resulting joint condition. Repeated settings share observations and cannot be counted as replications.

## 2 · What does each measurement add?

**Conditional comparison.** Fit a linear predictor for each log2 interaction from the other three in the 425 backgrounds, holding Wwox out. Compare its absolute residual with the deleted residuals of the backgrounds. For Ckb and Ckmt1, 33 and 32 are at least as large. For Kcnj11 and Abcc8 the counts are 243 and 118. Within SST alone the corresponding counts are 18, 22, 151 and 122. The kinase deviations are more distinctive under this comparison, although residuals vary with matching. The [four grids](residual186.tsv) assess linear association only. Errors may share sources, cell states or nonlinear structure. No causal path or independent validation is implied.

## 3 · Why sustained output could mask an energy defect

**Terminal occupancy.** Revisit [PMID 34190042, Figs. 2 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC8294849/) from [cycle 177](profiles177.md). PV Miro1 deletion shifted terminal occupancy from about 74% to 51%, with no detected change in inhibitory currents or recovery across repeated 40 Hz trains. Direct optical activation and residual organelles leave recruitment and compensation open. This is one source, not a second replication.

**Opposing predictions.** [PMID 36274588, Figs. 1–3 and S4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10563808/) links reduced MCU to greater vesicle fusion despite a lower energy reporter in hippocampal cultures. [PMID 38758651, Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11221188/) finds faster cycling at terminals near mitochondria during high frequency activity. These excitatory results motivate a specific rival. Less mitochondrial buffering may transiently increase residual calcium and release while limiting subsequent energy production. Greater first release can then predict poorer recovery. Postsynaptic efficacy and delayed asynchronous release are separate.

## 4 · Which fuel comparison changes?

**Calcium dependence.** [PMID 31862210, Fig. 6 and methods pp. 8 and 14](https://www.med.upenn.edu/ngg/assets/user-content/documents/jc-2020-2021/ashrafi-neuron-2020.pdf#page=8) used 1.25 mM each of lactate and pyruvate in place of glucose. Following activity, normalized ATP change was about −0.04 in controls and −0.25 with reduced MICU3. The vesicle retrieval block rose from 0.16 to 0.41, with 0.27 under glucose in the latter condition. This is a separate perturbation within the same paper as the MCU result in [cycle 178](transfer178.md). Substitution does not test adding either substrate to a glucose background.

**Rank decision.** Weaken only the proposed use of lactate plus pyruvate to bypass a calcium-dependent failure of energy production. The pair retains research rank 23 and delivery rank 16, tier D. Keep glucose constant, separate single substrates, and compare equal delivered output and calcium load. If effective second-train inhibition improves despite unchanged local ATP recovery, prioritize release and calcium handling as explanations. Neither creatine pair advances on RNA or proximity alone.

## Replay and next comparisons

[Feature hashes](pool186.sha256) · [balance](comp186.py) · [exact matches](size186.py) · [conditional fits](residual186.py). Use the [cycle 185](selection185.md) cache and scratch output with the public UCSC files listed here. See [loader](public_features.py) for mapping. Quantiles and support comparisons are descriptive. No human data or clinical recommendations.

```sh
python3 comp186.py "$CACHE" "$OUT" "$SCRATCH"
python3 size186.py "$CACHE" "$OUT" "$SCRATCH"
python3 residual186.py "$CACHE" "$OUT" "$SCRATCH"
```

1. Is the kinase split a peculiarity of pairing on PV or also visible across the full cortical SST population?
2. Can read depth, target depletion or turnover distinguish a resting RNA change from compartment-specific reserve?
3. Which measurements distinguish a rise of asynchronous release from useful late inhibition?
4. Which published fuel and calcium results would justify prioritizing an alternative to the mixed substrates?
