# Which signal fails first, and is the scaffold actually missing?

Cycle 191 · Public research with Keplero, SCI_CODEX and Galeno. Free reasoning and Explore First challenged a simple sequence from membrane disorganization to failure of inhibition. Targeted results only. Atlas par-sc190 unresolved at 2cd4d2b26b09cb9f088e54b18d0bb6d360a273fe. Direct fallback [cycle 190](onset190.md), 7303f35ea.

**Decision.** Lower the priority of a general ANK1 transcript deficit inside PV cells. Keep the more specific alternatives of altered spectrin, extracellular matrix and Kv3.1b localization open. At high drive, the voltage detector and the effective stimulus both change which cells appear to fail. The mechanism and exposure reviews remain unchanged.

## 1 · What is a failed response?

**Detector disagreement.** In the [same public motor subset, PMID 33184512](https://pmc.ncbi.nlm.nih.gov/articles/PMC8113357/), an upward crossing of −20 mV followed by a peak of at least −5 mV was missing in the last 100 ms of 17/20 SST and 3/20 PV cells at 400 pA. But **eight of those SST and two of those PV cells still crossed zero**. A depolarized trace need not recross a lower threshold. Counts without a late event at either level drop to nine SST and one PV. No spike inference from zero crossings alone. [Reanalysis](drive191.tsv).

**Plateau.** Among the nine SST cases missing both events, eight had median voltage above −30 mV in the last 25 ms and five above −20 mV. Across their group the median shift from baseline was +45.0 mV. These observations support testing a depolarized state. The remaining small excursions and rates of rise of events missed by both rules were not stored. Electrode voltage errors remain possible. Neither voltage alone nor a missing spike establishes cell protection or damage.

## 2 · Does a class difference persist at comparable drive?

**Input alignment.** A fixed 400 pA is a median of 10 times the detected threshold in SST and 3.67 in PV. At four times threshold, **two of 20 cells in each class** lacked a late event by both criteria. At twice threshold the counts were 3/20 SST and 0/20 PV. Decreasing drive can limit output too. Relative current is distinct from matching actual postsynaptic work.

**Return.** Look above each cell's selected maximum for three successive stronger inputs with neither late crossing. Sixteen PV and 20 SST cells met this criterion. Among them, two PV and ten SST showed a later crossing at still higher current. The first occurrence was a median 120 pA above the selected peak in both groups. The acquisition has distinct input amplitudes. Reappearance at a stronger command is not recovery in time. [Persistence of missed detections](span191.tsv).

## 3 · Test the scaffold explanation against public Wwox models

**Tissue contrast.** In neuronal deletion [P17 cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) 3/4 and [hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) 3/2 loss/control libraries, median-centered coding Ank1 ratios are 0.815 and 0.815. Relative to Pvalb these become 1.02 and 2.11. The geometric mean of Ank1, Sptb, Nrcam and Kcnc1 falls to 0.834 and 0.873 but relative to Pvalb gives 1.05 and 2.26. This denominator is itself sensitive to maturation and expression. [PMID 30290271, Fig. 1D](https://pmc.ncbi.nlm.nih.gov/articles/PMC7104842/) reports about 44% fewer PV-labelled hippocampal cells in a different global loss model at two weeks. Loss of label cannot separate maturation from abundance.

**Opposing measurements.** [A postnatal mosaic, PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [data](https://cells.ucsc.edu/?ds=whole-brain-perturb). In 48 targeted PV nuclei on joint PV and SST support from 22 mice, Wwox averages 0.74 vs matched controls but Ank1 1.057, Kcnc1 1.037 and Nrcam 1.069. Sptb 0.876 and Acan 0.813 are lower. Excluding one litter at a time gives 0.815–0.923 and 0.753–0.849. Adding the guide-depth split moves Sptb to 0.952 with an omission reaching 1.005. Low counts, post hoc selection and the absence of an equivalent Wwox RNA decrease in the SST comparison limit the inference. [Paired populations](paired191.tsv).

**Model conflict.** In contrast, Acan is higher in P17 neuronal-loss tissue at 1.77 in cortex and 2.42 in hippocampus. [Adult P47T](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) CTX, PFC and HPC ratios are 2.68, 2.53 and 2.76, while the four-gene scaffold summary is 1.02, 1.08 and 0.99. [Human organoid](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) summary 1.08 in one background, four KO and two WT. Tissue composition, age, mutation, capture of nuclear versus total RNA and cell selection differ. Opposite directions do not establish glial compensation. [All scales and omissions](tissue191.tsv).

**Protein alternative.** [PMID 34180393, Figs. 1 and 6](https://elifesciences.org/articles/66491) demonstrates a dependence of membrane Kv3.1b on AnkR in another mouse model and identifies a binding segment in the long tail. [PMID 22105078, Figs. 4–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC3265858/) supports differential axonal trafficking of the short and long forms. Preserved gene-level RNA can coexist with altered splice products or membrane localization. Prioritize whether the appropriate form reaches the relevant compartment.

## 4 · Would a better somatic spike predict better inhibition?

**Compensating release.** [PMID 15917463, Figs. 1–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC6724815/) reports 73.7% larger evoked inhibitory currents after TEA in 14 observations and a paired ratio fall from 0.86 to 0.66 in seven. Do not multiply those separate summaries to infer the second current. [PMID 41676634, preprint, Figs. 2, 4–6 and S5](https://pmc.ncbi.nlm.nih.gov/articles/PMC12889714/) describes disproportionate axonal changes with prolonged high frequencies, while some small somatic events retained large distal signals in seizure-like activity. PV recordings do not establish the corresponding SST relation.

**Intervention limit.** [PMID 21900579, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC3170039/) shows that SKA-31, an experimental calcium-activated potassium channel modulator, moved the current associated with block from 0.55 to 0.73 nA in SCA3 Purkinje cells. Text and figure report different sample counts. [PMID 18955585, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC2635097/) reports brain exposure, with no established free level in cortical PV cells for the relevant effect. Retain as an external control. The channel and cell type differ. No AUT00206 combination moves. Require an increase in the range of effective inhibitory output with preserved onset, then an independent fuel increment beyond the modulator, at matched delivered activity.

### Reanalysis

From the repository root use [tissue191.py](tissue191.py) with output directory and the pinned inputs in [cycle 176](tissue176.py) and [cycle 178](variant178.py). Refit positive-row median scaling after each library omission, no offset. The summary labelled chain is a descriptive geometric mean and implies no direction of causation. Use [paired191.py](paired191.py) with the public UCSC cache, [digests](pool191.sha256) and output directory. Apply [cycle 184](paired184.py) weighting by mouse and separate control arms. The same models recur in previous cycles. [drive191.py](drive191.py) reuses the [40-cell feasibility set](plan190.md) with arguments M1, WAVE_CACHE and OUT. First and late windows are 100 ms each. First positive input with a qualifying event defines threshold. Voltage cutoffs and cessation rules are diagnostics chosen after seeing the initial distributions. No raw-data expansion.

## Next questions

1. Does the fraction of Kv3.1 coding RNA compatible with the AnkR-binding tail change in P17 Wwox tissue?
2. Do the PV Sptb and Acan departures survive broader support, technical conditioning and appropriate comparison genes?
3. Can the opposite Acan directions be localized to age, region, nuclear capture or a distinct cell source?
4. Which protein and membrane measurements could separate scaffold loss, perineuronal net changes and metabolic insufficiency?
