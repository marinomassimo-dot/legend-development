# When do stronger inputs reveal two different pH responses?

**Decision.** Assess intracellular responses of distinct astrocytes and extracellular pH at the receiving synapse separately. Strengthen the question of an acquired Slc4a4–Gja1 relationship in the partial-loss model. A larger nucleotide pool can coexist with greater adenosine-linked suppression. This makes pattern and recovery essential for judging energy support. [Plan](plan246.md) · [Starting results](contrast245.md)

## 1. Coordinated glial expression or an extreme animal?

**Mutant contrast.** Reanalysis of [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), centered by the positive-gene regional median. Within the five P47T tags in each forebrain region, log Slc4a4 and Gja1 correlate at 0.74, 0.65 and 0.95 in cortex, prefrontal cortex and hippocampus. After each single omission the minima are 0.51, 0.43 and 0.86. Control correlations are −0.71, 0.30 and −0.29. The comparison extends the selected observation in cycle 245. There are ten repeating tags across regions, not thirty independent samples. [Regional checks](coherence246.tsv)

**Specificity test.** Mean mutant-minus-control correlation difference is +1.015. Only 17 of 2,466 ordered comparison pairs from [the two neighborhoods](neighbors244.tsv) reach this signed value. One of 100 group allocations preserving putative sex tags reaches the absolute difference. Split references reduce stability. One reversed split on ranks gives 38/100 and P47T prefrontal correlation becomes negative on both split references. The neighborhood shares genes, includes reciprocal pairs and reuses the discovery set. No calibrated discovery probability or evidence of cell-autonomous interaction follows. [All specifications](placebo246.tsv)

## 2. A stronger stimulus increases both directions of the astrocyte response

**Two populations.** New analysis of [PMID 33033238, Fig. 2d source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC7545092.1/41467_2020_18756_MOESM4_ESM.xlsx). With a single pulse at 3 vs 32 mA, mean fractional BCECF changes were −0.0317 vs −0.0622 in the acidifying subset and +0.0299 vs +0.0492 in the alkalinizing subset. Using aligned rows as in the paired comparison, 43/47 and 23/26 respectively increased in magnitude. Even arbitrary re-pairing requires at least 18 and 15 increases. These are conditionally selected responder groups in hippocampal slices. The legend reports 5–9 preparations from at least five animals without row-to-animal assignments. Single-pulse and burst rows may overlap. No conversion to pH units or population share. [All four contrasts](stimulus246.tsv)

**Fast extracellular effect.** [PMID 17626204, Figs. 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6672609/). In CA1, exogenous carbonic anhydrase reduced the alkaline transient after a train from 0.044 to 0.029 pH units in ten slices. In a separate six-cell single-input comparison, postsynaptic charge fell from 30 to 20 pC at −30 mV with no detected change at −80 mV (8.4 to 7.9 pC). Intracellular NMDA receptor blockade removed evidence of shortening. Picrotoxin was present. A small extracellular transient can matter disproportionately after depolarization. This differs in time and compartment from residual acidity in [cycle 243](phase243.md).

## 3. Glucose-preserving counterexamples

**Pathway selectivity.** [PMID 33180836, Figs. 1 and 7, recording solutions](https://pmc.ncbi.nlm.nih.gov/articles/PMC7660554/). Added L-lactate under standard glucose depressed mossy fiber input transiently to 73.3% in rat CA3 (n=10). Recurrent EPSCs instead reached 215% after washout (n=9), following early inhibition. Spike probability to a weak recurrent train rose from 0.83% to 45.5% following washout. Intracellular solutions included ATP and phosphocreatine. Potentiating recurrent excitation is a confound for recovery in an epileptic circuit.

**Early restraint.** [PMID 21084619, Figs. 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6633692/). Under constant glucose in neonatal rat CA3, L-lactate reduced spontaneous event frequency to 51.4% (12 slices), returning to 87.6% during continued exposure. D-lactate and acidification controls argue for a pH-sensitive early component. This response is developmental, spontaneous and distinct from restored evoked output in juvenile WWOX tissue.

**More reserve.** [PMID 21508245, Figs. 4B, 5, 6B, 7 and text on Supplementary Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6632980/). In rat slices with glucose, ribose and adenine preload increased total adenine nucleotides from 19.1 to 25.8 nmol/mg protein after three hours (n=3–5). Basal input–output curves showed no detected difference. Greater fatigue appeared after pulse 20 in a continuous tetanus. At 55–60 minutes potentiation was 135 vs 108% (n=9/11) and with A1 blockade 143 vs 154% (n=5–6). Direct adenosine increases required a stronger burst protocol for detection. Pool size and each functional result come from different groups. This is a mechanistic control for salvage, outside the WWOX combination ranking. Do not equate adenine with nicotinamide.

## 4. A pH effect can recruit a second process

**State dependence.** [PMID 19625534, Figs. 1–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2746788/). In rat CA1 an intracellular acid challenge elicited little basal change in field responses or adenosine. With GABA-A blockade field slope fell by 33.6% (n=23) and extracellular adenosine increased by 0.44 µM (n=7). In mice, the effect on field slope was lost after A1 deletion (n=10 per genotype). This is an artificial disinhibition and acid challenge, without astrocyte assignment. Separate a fast pH-sensitive postsynaptic component from a delayed A1-dependent component by monitoring both pH compartments and adenosine at matched inputs. For pyruvate retain the [acellular peroxide control](contrast245.md).

**Paired comparison.** Reduce confidence that lactate-containing pairs will restore low-input access uniformly. A late recurrent gain with no afferent gain can look like recovery. Retain the reserve comparison and require recurrent discharge monitoring. No evidence that creatine or pyruvate abolishes this divergence. No new joint brain delivery data.

**Coverage and reproduction.** Targeted results, captions, recording methods and indicated source worksheet. The independent reading suggested the three constant-glucose studies, rechecked in their public primary text. Run python3 disease-models/wwox/research/protection_activation_recovery/stimulus246.py XLSX OUT from root with cycle 242 workbook and pinned GSE215425 plus cycle 244 neighbors. Two runs agree byte for byte. Correlations use log expression within each genotype. Rank checks use ordinal ranks. Sex-centered residuals use the design tags only. No causal inference or patient data.

## Next four

1. Can moderate intracellular acidification alone weaken interastrocyte coupling, or does calcium better explain uncoupling?
2. Can K and sodium alter the direction of bicarbonate transport enough to connect astrocyte voltage to weak recruitment?
3. Which stimulus pattern separates adenosine-mediated fatigue from fuel limitation when total impulse count is similar?
4. Is there a pre-existing control for metabolic support with preserved afferent recruitment and no excess recurrent gain?
