# Cycle 104 · A large interaction can still be a poor recovery strategy

We revisited the [C10 and perampanel comparison](held.md) from both directions. If less activity merely reduces demand, preservation of ATP will be easiest to show where recruitment has been lost. If a fuel benefit persists, it should survive matching of actual spikes and first inhibitory output. Public targeted results, figures and abstracts. No clinical extrapolation.

## 1 · What is actually suppressed?

**Units.** An independent check of [Augustin et al., Fig. 2D–E, pp. e175–176](https://discovery.ucl.ac.uk/id/eprint/10059596/7/Augustin%20VoR%20Augustin_et_al-2018-Epilepsia.pdf#page=5) resolves part of the ambiguity. Labels in the trace panel and bar graph agree with the results text on perampanel 0.5 µM. The caption instead says 0.5 mmol/L. We use 0.5 µM only for a conditional comparison. The article does not certify the actual bath preparation. This is the same experiment as cycle 103.

**Power.** With C10 at 100 µM, reported mean epileptiform power in induced human cortical slices was 1690 µV² in control, 1088 with C10, 1621 with perampanel and 144.7 with both. This leaves 8.56% of control. Under addition of absolute reductions the expected combination mean would be 1019 and under multiplication of remaining fractions 1043.58. These comparisons concern residual pathological activity. Their near agreement does not establish a therapeutic window. The paper's receptor isobole, tissue comparisons against singles and an interaction on power are three different questions.

**Uncertainty.** Counts of 21/8/10/11 observations came from tissue from eight donors. Slice covariance, donors per condition and pairing cannot be reconstructed from the marginal summaries. Combining opposite extremes of reported marginal intervals produces as little as 122.15 µV² under multiplication, below the observed combination mean. The unconstrained additive lower corner is even negative. These corners are stress tests, not joint intervals, probabilities or tests of the reported pairwise differences. Reproduce [means](scale.tsv) and [scenarios](scale_sensitivity.tsv) with [scale.py](scale.py) and `python3 -B scale.py OUT`.

**Physiology.** [C10 alone in CA1, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4805082/) already reduced evoked AMPA EPSCs by 17.0% at 100 µM and 38.9% at 300 µM. The absence of a clear change in isolated GABA currents at 300 µM cannot establish preserved recruitment. AMPA receptors were blocked in the inhibitory assay. [Perampanel alone, abstract](https://pubmed.ncbi.nlm.nih.gov/22433907/) halved isolated AMPA field responses at 0.23 µM. In contrast [strong versus weak drive, abstract](https://pubmed.ncbi.nlm.nih.gov/41866772/) suggests a possible selectivity for strong input. The alternative risk is that an interneuron relies on precisely that strong input. No matched intact co-exposure comparison in Wwox was identified.

## 2 · Can both compounds reach the relevant compartment?

**Free exposure.** [Measured free perampanel in plasma, abstract](https://pubmed.ncbi.nlm.nih.gov/39964192/) was 1.82–15.29 ng/mL. Using the [anhydrous molecular weight of 349.38](https://www.dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=bc8f7cf2-c19c-4235-859f-9ff1dd21908e), that is about 5.2–43.8 nM. Nominal 500 nM is about 11.4 times the high endpoint. This comparison across matrices and studies is neither a pharmacokinetic prediction nor an exposure ceiling. A rat slice effect occurred at lower nominal concentrations in [Fig. 2A–B](https://doi.org/10.1111/epi.14578). No joint unbound brain interval is established.

**Carbon exposure.** [Dietary tridecanoin in mice, Fig. 1d–e](https://pmc.ncbi.nlm.nih.gov/articles/PMC5464699/) raised circulating C10 to 76 µM while measured brain content was 1.17 nmol/g. The units, compartments and sampling times preclude comparison to a free synaptic concentration. [Human C8 and C10 blend, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8557697/) verifies circulating substrate availability in some participants. It cannot validate exposure to the combination with perampanel. Reduce translational confidence within the existing hold.

## 3 · Oxygen use, ATP generation and transmitter transfer

**Astrocytes.** [Mouse experiments, Figs. 2–3 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC8414667/) show distinct oxygen consumption patterns. C8 increased ATP-linked respiration while C10 increased proton leak. Inhibiting glutamine synthetase left 25.4% of control labeling of GABA from C10. This is a reason to compare the two substrates and their blend. It does not show greater GABA release, timely inhibition or faster neuronal ATP regeneration. In [a neuronal cell line, abstract](https://pubmed.ncbi.nlm.nih.gov/28682459/) C8 reduced C10 oxidation. Competition and beneficial complementarity remain alternatives.

**Contrary outcome.** [Separate dietary arms in mice, Figs. 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5464699/) showed opposing 6 Hz threshold changes in two experiments, +27% and +13% for tridecanoin versus −11% and −14% for trioctanoin relative to controls. Longer exposure also changed mitochondrial measures. The two arms are not the blend, and the chronic response is not predicted by acute ATP-linked respiration in astrocytes.

## 4 · Next comparison and decision

**Baylor comparison.** Contrast C8, C10 and the blend at matched available carbon with a receptor-only control at equal recurrence suppression. Capture immediate and later responses separately. Compare the command, successful axonal spikes, evoked charge per spike and interstimulus baseline. If oxygen consumption rises without increased ATP-linked output, test expenditure and proton leak. If GABA labeling rises, distinguish vesicular release from a persistent extracellular signal. If the second response improves only when the first is reduced, the recovery hypothesis fails this comparison.

**Ranking.** Retain decanoate and perampanel (medicine) on hold with weaker transfer confidence. Add octanoate and decanoate as a separate hold in both orders. Their interaction is a comparison of substrates. It is not a proxy for a ketogenic diet or a pediatric intervention. Glutamine transfer remains a mechanistic control. No increase for a glutamine partner without improved output per successful spike.

## Next four questions

1. Can C10 generate tonic astrocytic GABA while substrate transfer supports phasic interneuron release?
2. Which transporters or receptor populations determine whether baseline inhibition outlasts the period of need?
3. Is either route selectively changed in Wwox tissue or matched cellular compartments?
4. Which comparison with glutamine or a mitochondrial substrate would actually distinguish the two effects?

### Primary source locators

[PMID 30324610](https://pubmed.ncbi.nlm.nih.gov/30324610/) · [PMID 26608744](https://pubmed.ncbi.nlm.nih.gov/26608744/) · [PMID 22433907](https://pubmed.ncbi.nlm.nih.gov/22433907/) · [PMID 41866772](https://pubmed.ncbi.nlm.nih.gov/41866772/) · [PMID 39964192](https://pubmed.ncbi.nlm.nih.gov/39964192/) · [PMID 27418037](https://pubmed.ncbi.nlm.nih.gov/27418037/) · [PMID 34729477](https://pubmed.ncbi.nlm.nih.gov/34729477/) · [PMID 34479615](https://pubmed.ncbi.nlm.nih.gov/34479615/) · [PMID 28682459](https://pubmed.ncbi.nlm.nih.gov/28682459/)
