# Does the type contrast survive inside a cell class?

Cycle 189 · Public non-WWOX mouse research. Keplero checked the feature definitions, SCI_CODEX challenged the channel interpretation and Galeno checked exposure. Explore First revisited the alternative that the initial burst inflates a relative measure. Targeted results, metadata, figures and code only. Atlas par-sa188 unresolved at 2cd4d2b26b09cb9f088e54b18d0bb6d360a273fe. Direct fallback [cycle 188](predict188.md), eed7bc160.

**Decision.** Withdraw the inference that higher Cacna1g in an individual SST cell predicts stronger sustained slowing. A between-type association with a different endpoint remains informative for selecting control conditions. Reconstruct the timing of spikes directly before drawing a conclusion about energetic recovery.

## 1 · Does the CaV3.1 result survive a change of unit?

**Cohort.** [Scala et al., PMID 33184512, Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC8113357/), [data](https://github.com/berenslab/mini-atlas/tree/3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9/data). Inner join by cell with no marked exclusion gives 271 SST cells from 83 mice and 289 PV cells from 116 mice in the room-temperature data. One SST cell lacks the half-window ratio. Donor totals overlap across classes. [Meng et al., PMID 42894700](https://pmc.ncbi.nlm.nih.gov/articles/PMC13676982/) reanalyzed the same motor recordings. This alters the metric, sample filters and level of aggregation simultaneously.

**Within type.** The expected negative association of Cacna1g with later/earlier spike count did not survive. In SST the partial correlation was +0.015 using exon plus intron reads, −0.011 for exon only and +0.108 for intron only. Total counts detected Cacna1g in 220/270 cells. Exact centering inside mouse by type gives +0.009 in 102 cells from 32 mice. Restriction to type confidence ≥0.8 gives −0.020 with additive adjustment and +0.214 in just 48 exact-match cells. A noise or selection explanation remains open. See [results](motor189.tsv) and [matched subsets](sensitivity189.tsv).

## 2 · When does apparent adaptation occur?

**Feature definitions.** The [notebook, lines 301–311, 553–615 and 656–670](https://github.com/berenslab/mini-atlas/blob/3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9/code/preprocess-ephys-files.ipynb#L301-L311) computes SFA by dividing spikes in the later 300 ms by those in the first 300 ms. It starts at the first sweep with maximal count, backs off if spikes occur outside the window, and requires over five spikes and a positive denominator. The [ISI measure](https://github.com/berenslab/mini-atlas/blob/3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9/code/ephys_extractor.py#L285-L303) uses the second interval relative to the first, summarized over up to five eligible traces. Greater early slowing raises ISI but sustained slowing lowers SFA. Cacna1g vs early ISI in SST changes from −0.096 with additive controls to +0.176 with exact centering.

**Counting check.** Given selected count N = maximum minus Wildness, N/(1+SFA) must be an integer if both windows partition the count. It is an integer within 0.000001 in 213/270 SST and 58/289 PV cells. In **all** the remaining 57 and 231 cells the ratio is compatible with a total of N−1. Five and one cases respectively fit both totals. This is a consistency check. It cannot identify a missing spike or its location. The code counts thresholds with matching current strictly before or after the midpoint. A threshold exactly at the boundary, a mismatched current at onset or a change of code could contribute. [Audit](audit189.tsv).

**Burst sensitivity.** In PV, Kcnc2 correlates with the reported burstiness feature at −0.258 under additive controls, −0.353 in exact matches, but +0.248 in the high-confidence additive subset and −0.112 after removing undetected Kcnc2. The high-confidence exact estimate becomes undefined on one donor omission. SFA gives +0.009 with additive controls. Width is a cell feature. These data do not establish within-sweep spike widening.

## 3 · Does creatine kinase predict persistence?

**Reserve.** Within positive pairs, partial correlations of log2(Ckb/Ckmt1) with SFA are −0.065 in 226 SST cells and −0.043 in 231 PV cells. Exact centering yields −0.130 and −0.069 in 75 and 98 cells. No strong positive gradient of maintained firing. This cannot exclude a role in restoring phosphocreatine after the input ends.

## 4 · Which perturbation separates recruitment from recovery?

**Voltage.** [PMID 15146046, Figs. 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC1664973/) reports a low-threshold burst near −77 mV absent near −56 mV in 18 cortical low-threshold interneurons. Nickel reduced the dendritic calcium signal by 67% in three cells, with limited channel specificity. [PMID 15677322, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC547889/) links hyperpolarization to prolonged suppression in thalamic relay cells, absent with CaV3.1 deletion (13 WT vs 16 KO cells). The cortical SST mechanism is unresolved.

**False rescue.** [PMID 24285899, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3841456/) provides a direct counterexample. NNC 55-0396 changed the second/first ratio from 0.44 to 1.00 in seven auditory thalamic neurons. Only the first response decreased. A relative improvement can be entirely explained by weaker recruitment. Preserve absolute late output, first response and failures.

**Exposure.** [PMID 19451696, Fig. 2 and Tables 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2689113/) reports total brain TTA-A2 of 5.2 µM and CSF of 0.1 µM in rats at one hour. [PMID 20682849, abstract](https://pubmed.ncbi.nlm.nih.gov/20682849/) reports voltage-dependent inhibition of three T-type channels around 100 nM. Cortical free concentration and selective SST action are unknown. [PMID 9634550, Figs. 5–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC6792570/) shows a shift in thalamic firing with ethosuximide without detected T-current block. These are controls only. Retain the current ranks of creatine with pyruvate and the holds on two AUT00206 pairs. Require added late inhibitory output over either constituent with no loss of initial recruitment and no excess excitatory discharge.

### Reanalysis

[Motor extraction](motor189.py) and [sensitivity](audit189.py) require numpy, local iso181.py and the four [pinned files](motor189.sha256) from the linked repository under data/ with prefix m1_patchseq_ removed. Run each with python3 SCRIPT CACHE OUT. Raw reads are summed across genes within each source, individual expression is log2(1+CPM). Positive-pair log ratios have no offset. Additive adjustment residualizes each side on type, mouse, log library size, log genes detected and assignment confidence. Exact comparisons retain only repeated mouse by type strata, with separate centering in each and no other regressors. Mouse CR0 is an uncorrected clustered slope uncertainty diagnostic. Omission limits drop each animal's contribution from fixed cross products. Exploratory sensitivities share cells and are not independent replications.

## Next questions

1. Can acquisition-level spike times explain the one-spike discrepancy and its dependence on cell family?
2. Which changes in initial recruitment can mimic impaired later output when counts are normalized?
3. Is there a signature of spike narrowing or widening during the same drive, or instead only an onset burst?
4. Which temperature and current conditions preserve enough dynamic range to test a combined intervention?
