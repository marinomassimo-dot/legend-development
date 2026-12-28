# Cycle 140 · A relative GIRK2c shift without an increase in the longer isoform

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** The hippocampal shift warrants an input-location comparison. A larger GIRK2c to GIRK2a ratio is not evidence that the longer protein increased. The smaller Hcn2 denominator can also raise the apparent channel contrast in tissue even when total Kcnj6 falls.

## 1 · Does the channel comparison identify preserved function?

**Regions.** As proposed [before transfer](balance_plan.md), apply [the same library contrasts](pairtime.md) to the channel panel. In adult P47T [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), equal-sex Kcnj6/Hcn2 folds are 1.359 prefrontal, 1.085 hippocampal, 1.530 cortical and 0.811 cerebellar. Hippocampal single omissions span 0.996–1.181. The two cortical directions resemble the severe P17 comparison. The cerebellar direction differs, without a link to motor preservation. Regions share animals or labels and must not be counted as independent studies.

**History.** [Transfer table](tails_transfer.tsv). In [GSE241219](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE241219) the ratios are 1.45, 1.12 and 1.42 at 12, 36 and 72 h. In [GSE319769](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE319769) they are 1.39, 0.77 and 0.88 at days 3, 7 and 14. These separate acquired seizure comparisons show an early shared direction and a later reversal within the second model. Do not combine them into one time series or assign the signal uniquely to congenital loss.

## 2 · Can two distal tails actually be identified?

**Identification.** [PMID 28487514](https://pmc.ncbi.nlm.nih.gov/articles/PMC5431628/), constructs and Figures 3–6. Matching the entire published mouse reference proteins plus an in-frame stop against release 92 cDNA gives [GIRK2a](https://www.ncbi.nlm.nih.gov/protein/NP_001020755.1) at ENSMUST00000095873.10 and [GIRK2c](https://www.ncbi.nlm.nih.gov/protein/NP_034736.2) at ENSMUST00000099508.2 (414 and 425 amino acids). The third annotated transcript matches neither. [Mapping and checksums](tails_mapping.tsv). Both variants can support inhibition. The reported difference in distal versus proximal recruitment after re-expression in CA1 does not identify their endogenous proportions.

**Hippocampus.** [P17 neuronal deletion, GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), three loss and two control libraries. Estimated GIRK2c/a is 1.414 relative to controls (leave one out 1.149–1.740), driven by 2a at 0.693 with 2c at 0.979. Mean c share of the two assigned TPMs rises from 61.6% to 69.2%. The directional prediction is preferential preservation of a distal response if RNA transfers to surface channels. Measure absolute responses to both inputs before inferring distal gain.

## 3 · Does the region or annotation change the call?

**Cortex.** [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), three loss and four control libraries. Estimated c/a geometric fold 0.716 (0.370–1.093), yet arithmetic mean c/a increases from 1.776 to 2.011. Mean c share falls from 63.7% to 53.8%. Keep the regional difference tentative. Transcript estimates from short reads are not direct counts of unique junctions.

**Denominator.** [P17 contrasts](tails.tsv). Kcnj6/Hcn2 rises to 1.416 and 1.379 in hippocampus and cortex. Removing coding models marked incomplete and noncoding transcripts leaves both unchanged to six decimals. Total Kcnj6 is 0.874 and 0.839, Hcn2 0.617 and 0.608. The relative shift resembles [the nuclear comparison](balance.md), but differs in its numerator. The GSE158684 and bulk samples share a study family.

## 4 · Metabolic support or signal termination?

**Kinetics.** [PMID 12807991](https://pubmed.ncbi.nlm.nih.gov/12807991/), abstract and patch measurements, ATP favored longer GIRK openings in excised cerebellar patches. That does not predict the duration of a pause in intact neurons. [PMID 20453851](https://pmc.ncbi.nlm.nih.gov/articles/PMC2876203/), Figure 2e–g, Gβ5 deletion increased slow synaptic inhibitory charge about 2.5-fold in CA1 with no detected change in peak. A delayed signal shutoff could outlast energetic recovery. Align ATP recovery with current decay and onset of the next effective spike at equal peak and voltage trajectory.

**Compounds.** [PMID 31578230](https://pmc.ncbi.nlm.nih.gov/articles/PMC6867813/), Figure 7, tiagabine reduced glutamatergic input through a GABA-B-sensitive component at high bath exposure. [PMID 9331358](https://pubmed.ncbi.nlm.nih.gov/9331358/), abstract, presynaptic modulation persisted after loss of postsynaptic GIRK2 responses. Reduced drive can mimic a long postsynaptic pause. Keep ganaxolone plus tiagabine conditional. No exposure bridge from the high-concentration comparator. For creatine plus pyruvate, failure of signal termination despite verified energetic recovery argues against a fuel-only explanation.

**Replay.** Download the two versioned protein records above as FASTA into REFS named `NP_001020755.fa` and `NP_034736.fa`. Run `python3 -B PATH/tails.py REFS CACHE OUTPUT` with the [transition inputs](../axonal_reserve_20261225/transition.sha256), [P17 tables and cDNA](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv) and release 92 GTF from [vpack.py](vpack.py). Ratio folds use geometric means of within-library quantities. Mean columns are arithmetic. The three tables replayed byte for byte.

**Next four questions.** Do other Wwox deletion models support the hippocampal shift? How much transcript sequence distinguishes the two estimates? Which deactivation regulators stay altered after matching cell state? Is prolonged inhibition separable from presynaptic withdrawal at equal initial current?
