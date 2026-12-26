# Which combination would change the next experiment in WOREE?

26 December 2026 · Review 19 · [Assessment history](../resilience_combinations/README.md) · [Atlas](https://marinomassimo-dot.github.io/legend-development/atlante/#resilience)

The leading metabolic and redox comparisons remain tied. Choose between them using the **first measured failure** during a controlled challenge. No combination here has demonstrated repeat functional recovery in WWOX-deficient human neurons. The order describes research value only.

## Start with the response that needs explaining

| Observed pattern in the model | Comparison to run first | What would reverse the choice |
| --- | --- | --- |
| First response already poor | Establish inhibitory recruitment, delivery of spikes and chloride-dependent efficacy | Do not interpret a small decline between trains as reserve preservation |
| First response preserved, NAD pool or ATP recovery lags | **Nicotinamide + pyruvate** with both singles. Include **NR + pyruvate** only to resolve [poor NAM salvage](ribose.md) | No extra benefit over the best single, reduced work, or an isolated redox ratio shift |
| First response preserved, energy returns but new glutathione lags | **NAC + sulforaphane**, separating prior induction and concurrent exposure, each against time-matched singles | More extracellular glutamate, impaired maturation, unchanged synthesis or failure of the second response |
| Cysteine and energy both low | **Pyruvate + NAC** to separate the two limitations | Correcting only one restores function, or correcting both still fails to restore inhibitory output |
| Initial phosphocreatine low versus slow post-load refill | **Creatine + pyruvate** with absolute pools, depletion, pH and time to half-refill | A larger pool with unchanged fractional recovery explains the signal |
| Oxidised membrane CoQ or lipid injury persists at equal activity | Compare **riboflavin + ubiquinol** and, separately, **ascorbic acid + alpha-tocopherol** | Oxidation falls only with less output, or recycling consumes the remaining reducing reserve |

Require equal viable composition, comparable input and verified delivered activity. Preserve the first response and report actual late and next-train inhibitory output per command and per delivered spike, excitation, glutamate clearance and recovery time. Report activation failures rather than conditioning them away. A stronger burst can reflect additional pathological recruitment. Use independent biological preparations as the unit of inference. The relevant interaction compares the gain from adding a partner in the presence and absence of the first component on a declared scale. Also report the direct gain over each single.

## Is the first-place metabolic pair supported by independent functional evidence?

**Component evidence.** The [mouse optic nerve comparison](README.md) for [PMID 33318177](https://pmc.ncbi.nlm.nih.gov/articles/PMC7776900/), supplementary Fig. S7, supports a structural advantage over the individual arms. No repeat-output advantage over both ingredients was established. This is the original experiment already in Atlas.

**Clinical context.** The adult glaucoma trial [PMID 34792559](https://pmc.ncbi.nlm.nih.gov/articles/PMC8603231/), Methods, Results and Tables 2–3, compared nicotinamide plus pyruvate with placebo. Of 42 randomised, 32 completed, 21 versus 11. Median counts of improving field locations were 15 versus 7, P = 0.005. The mean deviation and visual field index slopes did not show a significant difference. Pattern standard deviation did. Secondary tests were unadjusted. No component arms, developing brain outcome or WOREE cohort.

**Same trial.** [PMID 42517851](https://pmc.ncbi.nlm.nih.gov/articles/PMC13426866/), Study Design, Tables 2 and 4 and Sensitivity Analysis, reuses NCT03797469. Under a severity-specific slope threshold, the medians are now three versus one per eye. For that definition the reported Welch and Mann–Whitney P values are 0.022 and 0.071. These tests target different features. A stricter 95th-percentile analysis retained a slope signal, whereas the difference-based analysis had only three locations across arms and P = 0.44. The illustration concerns threshold sensitivity. The two publications count once.

**Recalculation.** Reconstructing the stratified odds ratios from Tables 2 and 4 gives 3.73 with severity-specific slopes and 5.08 using the baseline-calibrated difference criterion. Yet the absolute gap in qualifying locations falls from **9.38 to 1.21 percentage points** (144/1,084 versus 22/564 and 17/1,088 versus 2/572). Standardising to each table's pooled severity mix gives 9.33 and 1.34 points. Removing the most severely affected stratum gives 8.54 and 0.62 points after standardisation. The larger second odds ratio coexists with fewer events. The criteria, denominators and follow-up definitions differ. These are descriptive location counts within eyes. They cannot be treated as independent participants, paired changes or repeat efficacy estimates.

**Single-agent challenge.** [PMID 41167798](https://pubmed.ncbi.nlm.nih.gov/41167798/), abstract, a separate adult normal-tension glaucoma crossover trial. Nicotinamide alone improved two electrophysiology measures relative to placebo without a detected advantage on three visual field summaries. This alternative leaves the specific pyruvate increment unresolved. It cannot be subtracted from the combination study.

## Changes supported by the full sequence

**Redox choice.** [IDH1](idh1.md) is a useful candidate for a compensatory change in relative pathway use. Its reaction can run in either direction and the absolute transcript increase fails several checks. Test IDH1 against IDH2, cytosolic and mitochondrial NADPH, substrate availability and [NNT versus NADK2](nnt.md). A small NADP pool can be highly reduced. [Cell composition](pooltransfer.md) can mimic part of the transfer to human organoids. Trimethyl isocitrate (experimental probe) plus NAC stays exploratory.

**Glial choice.** [Sulforaphane](sfn.md) increased transcription of Pgd and Slc7a11 in external neonatal astrocytes. [Taldo1 and Tkt](carbon.md) also responded. The same tracks support all four findings. Strengthen pyruvate plus sulforaphane as a test of sequential energetic and glial support. The [GCL modifier](gclreserve.md) adds a specific reason to compare precursor delivery with enzyme capacity. Weaken the assumption that simultaneous NAC plus sulforaphane will work like [staged exposure](timing.md). Check [ion-dependent uptake](astrostate.md) beside glutamate export and [developmental effects](nrfwindow.md) beside antioxidant protection.

**Competing costs.** A lower [RPIA signal](pentose.md) could protect the redox state or constrain [NAD salvage](ribose.md). Neither flux is established. Use pyruvate plus AG1 (experimental probe) only if G6PD entry limits the pathway and downstream PGD throughput remains adequate. Recheck [cofactor supply](cofactor.md), [PDH regulation](pdp.md) and [cell-specific lactate production](hiftransfer.md) before considering pyruvate plus dichloroacetate (prescription drug). [Vitamin C and E](vitamin-ce.md) remain conditional because an apparently improved redox state can coexist with [altered ascorbate distribution](ascshift.md) or less neural work.

**Decision.** Preserve both first positions. A functional signal for a mixture against vehicle gains little weight for the extra component if the most relevant single is absent. Reopen priority only with a matched functional comparison or a demonstrated limitation that the partner can relieve. No triple earns preference without such a residual limitation after the best pair.

## Reproduction

[Code](endpoint_shift.py) · [Results](endpoint_shift.tsv). From an existing output directory run `python3 -B "$D/endpoint_shift.py" .` with D set to this research directory. No external dependencies. The calculation uses published aggregate cells. The direct standardisation weights each stratum by its fraction of locations in both arms together. The Mantel–Haenszel ratio uses sums of cross-products divided by each stratum total before taking their ratio. No continuity correction or cluster-independent P value. The Atlas search for nicotinamide plus pyruvate at 289a8518 provided navigation only. Targeted results and tables plus the indicated abstract, without participant-level data.
