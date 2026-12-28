# Cycle 105 · Does more substrate reach the right inhibitory signal?

[The C8 and C10 comparison](scale.md) leaves a fork. Metabolites can supply GABA for a timed response, increase a tonic current or fail to change either. Even the sign of a larger tonic conductance depends on which cell receives it. This review uses targeted primary passages and public data only. It sets research priorities in WWOX deficiency.

## 1 · Three separate quantities

**Synthesis.** In [primary mouse astrocytes, Figs. 3–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC6221839/), decanoate at 100 μM for 24 hours increased GABA immunofluorescence. Selegiline attenuated that increase. The rapid response differed between hypothalamus and cortex. This is intracellular staining. Extracellular release, tonic conductance and repeated inhibitory output remain unmeasured.

**Counterexample.** [High-fat diet, mouse arcuate nucleus, Figs. 1–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9272119/) increased glial GABA and MAO-B. The investigators detected no group difference in tonic current density (16 and 15 cells from seven mice per group, p = 0.5851). GAT1 blockade exposed a difference. Enhanced removal is a plausible explanation. Diet, region and duration differ from isolated C10. This comparison tests the inference from staining, not C10 efficacy.

**Carbon.** In [mouse cortical tissue, Figs. 3 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC8414667/), inhibition of glutamine synthetase left 23.4% and 25.4% of control GABA labeling from octanoate and decanoate respectively. Label from β-hydroxybutyrate was relatively preserved. That makes βHB a useful metabolic comparator. Reduced fractional labeling with another substrate present can reflect dilution. These observations cannot establish vesicular delivery or net release. This is the same study as in cycle 104.

## 2 · Two ways for activity to stay low

**Direction.** A GABA transporter can matter through different processes. [Under reduced magnesium with Schaffer stimulation](https://pmc.ncbi.nlm.nih.gov/articles/PMC3342137/), blocking GAT2/3 lowered the holding current from 68.8 to 49.3 pA (eight cells from seven animals). This supports an activity-dependent release route in that preparation. Uptake could dominate during recovery. The pharmacology does not uniquely identify GAT3.

**Alternative.** In [hippocampal slices, Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC5133667/), A1 antagonism increased the evoked EPSC by 34.1% and occluded the effect of GAT3 inhibition. Glial uptake can therefore be linked to diminished presynaptic drive through adenosine. The competing prediction is reduced evoked glutamate release even after the tonic GABA current recovers. Occlusion alone cannot prove that a persistent A1 signal causes slow recovery in WWOX.

## 3 · Public Wwox reanalysis changes the question

**Supply and clearance.** At P17 in the neuronal knockout, Slc6a11 relative to Aldh1l1, Sox9 and Hepacam gave loss/control 0.688 in hippocampus and 0.542 in cortex. Using Slc1a2, Kcnj10 and Slc4a4 instead gave 0.810 and 1.047. Matched hippocampal astrocyte-enriched nuclei gave Slc6a11 0.632, Maob 0.550 and Glul 1.284. Requiring three lineage markers gave 0.663, 0.746 and 1.436 with only 45 units of common weight. Both candidate production and removal transcripts are lower. The effect on ambient GABA is indeterminate. Best1 had one control and zero mutant UMIs at the two-marker matched gate.

**Receiver.** Gabrd/Gabrg2 RNA was 0.497 of control in P17 hippocampus and 0.532 in cortex. Adult P47T hippocampus, parietal and prefrontal cortex showed 0.505, 0.531 and 0.606. Cerebellum gave 1.045. Against four neuronal markers the three adult forebrain ratios were 0.523, 0.555 and 0.531. This pattern in both mouse genotypes makes it a weak explanation by itself of their functional divergence. The cerebellar exception warrants a more stringent check against lineage and maturation. [The P47T paper, Fig. 6c](https://pmc.ncbi.nlm.nih.gov/articles/PMC10835625/) also reports altered glial signatures. Animal tags recur across regions. Regional contrasts are clustered and cerebellar pathology makes a preservation claim premature.

**Compartment.** In P17 state-matched excitatory-enriched hippocampal profiles, Gabrd gave 0.327 (133 vs 43 UMIs on support), Gabra5 0.872 and Adora1 0.524. Requiring three markers gave 0.324, 0.843 and 0.459. Delta and alpha5 routes need separate evaluation. Inhibitory overlap weight was only 20 at two markers. These are ratios of weighted means from one deposited pool per arm, without independent animal inference. Surface abundance and conductance could differ in either direction.

**Contradiction.** In human WWOX knockout cerebral organoids GABRD/GABRG2 instead gave 1.770 (one-library omissions 1.388–2.257). The GABRD fold relative to neuronal markers was 2.148. Both control libraries contained detectable GABRD. By contrast the inhibitory reference for SLC6A1 includes a control with only six estimated GAD1 counts and three GAD2 counts. Avoid a quantitative human GAT1 deficiency claim from that ratio. Organoids cover one line and a different developmental context.

### Replay

Use Python and NumPy from this directory. Run `python3 tonic.py CACHE OUT` with the [checksummed files](preservation.sha256) for [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) and [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425). Log ratios use positive values, geometric reference means and equal weight across sex strata where available. Omissions and unadjusted permutation tails are exploratory. From the repository root run `python3 -B disease-models/wwox/research/protection_activation_recovery/tonuc.py OUT` with [the same local GSE158684 cache as cycle 101](aux.md). Include profiles with at least 500 UMIs and two or three lineage markers, excluding mixed gates. The state comparison matches depth decile, detected marker pattern and early glial or neuronal subtype indicators within class, weighting strata by the smaller group. [Ratios](tonic_ratios.tsv) · [Unavailable comparisons](tonic_missing.tsv) · [Nuclear coverage](tonic_means.tsv). These analyses reuse source families.

## 4 · Decision for Baylor-linked work

**Functional test.** At matched initial output, distinguish an increase in extracellular GABA and tonic conductance from a fall in excitatory input to interneurons. Compare tonic current on principal cells and interneurons, chloride driving force, successful axonal spikes, late inhibitory charge per spike and the next response. Track adenosine and energy over the same recovery window. Increased inhibition of the interneuron itself could weaken network inhibition. If the second response recovers with direct interneuron drive while the evoked excitatory input stays low, prioritize recruitment. If charge per spike remains low with adequate presynaptic drive, test glutamine supply separately from βHB-supported oxidation.

**Ranking.** No combination has demonstrated this separation. Retain the C8 and C10 comparison on hold. The BHB comparisons remain conditional on delivery and substrate use. Glutamine can help after a train without improvement during it [in another preparation, Fig. 5c](https://pmc.ncbi.nlm.nih.gov/articles/PMC3225960/). Require preserved output during work and recovery afterwards before upgrading the glutamine combinations. No sequence of treatment follows.

## Next four questions

1. Does the forebrain Gabrd difference survive regional cell-type, maturation and mapping controls?
2. Can preserved tonic inhibition coexist with a lower delta signal through alpha5 or redistributed gamma2 receptors?
3. Is the P47T cerebellar exception reproducible within individual animals and distinct from a change in granule-cell abundance?
4. Which pharmacological contrasts distinguish receiver compensation from preserved network function?

### Primary source locators

[PMID 30429646](https://pubmed.ncbi.nlm.nih.gov/30429646/) · [PMID 35786638](https://pubmed.ncbi.nlm.nih.gov/35786638/) · [PMID 34479615](https://pubmed.ncbi.nlm.nih.gov/34479615/) · [PMID 22420899](https://pubmed.ncbi.nlm.nih.gov/22420899/) · [PMID 27886179](https://pubmed.ncbi.nlm.nih.gov/27886179/) · [PMID 36828035](https://pubmed.ncbi.nlm.nih.gov/36828035/)
