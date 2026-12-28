# Cycle 101 · Can γ8 selectivity preserve inhibition?

[Cycle 100](tarp.md) left open a difference between fewer recurrent discharges and intact processing. An antagonist biased toward one auxiliary protein might spare fast inhibition. It could also reduce the recurrent input needed to recruit that inhibition. Targeted public evidence only.

## 1 · A bulk comparison hides a second distinction

**Circuit.** In [the original LY3130481 study, Figs. 3–4](https://research-information.bris.ac.uk/ws/files/157240931/Binder1.pdf), Schaffer to CA1 transmission was inhibited with an IC50 of 87.5 nM in rat, and the effect required γ8 in mice. [Rat amygdala with 4-AP, Fig. 2b](https://pmc.ncbi.nlm.nih.gov/articles/PMC7589018/) provides a warning about broader block. [CA1 anatomy, Figs. 5 and 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC6601775/) places γ8 on PV inputs as well. A direct comparison at matched suppression of recurrent excitation is missing. In the Baylor setting, compare short-latency PV spiking driven directly by an afferent with PV spiking driven indirectly by local excitatory neurons. A preserved direct response with loss of feedback would falsify broad sparing.

**Nuclei.** We reprocessed the public [P17 hippocampal matrices](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684). Within excitatory-enriched nuclear profiles, mutant/control Cacng8 was 0.631 unbalanced, 0.633 depth-balanced and 0.723 after balancing depth, the exact marker pattern and indicators of maturation and subregion. Matched Cacng2 was 1.001, Cnih2 1.087 and Gria1 1.237. Relative Cacng8/Gria1 was therefore 0.585, compared with 0.988 in the prior tissue analysis. The difference survives requiring three markers (0.794/1.283 = 0.619). This raises the priority of checking a cellular discrepancy. Sampling, RNA localization, nuclear retention and different weighting of cells could all account for it. It is not a second experimental replication. No test establishes a protein shortage.

**Support.** State matching retained 1,185 control and 1,084 mutant excitatory profiles with total overlap weight 790 per arm. Inhibitory profiles contributed weight 20, falling to four with a third marker. Under the primary match, two control and one mutant inhibitory profile had detectable Pvalb. Any assertion about differential PV preservation from these data is premature. Among matched excitatory mutant profiles, Cacng8 and Cacng2 were jointly detected 103 times, versus a descriptive 129.3 expected from independent detection within strata. For Cacng8 with Cnih2 these were 180 and 176.1. Different transcript detection patterns do not establish which proteins occupy the same channel.

**Replay.** From repository root run `python3 -B disease-models/wwox/research/protection_activation_recovery/aux.py OUT` with the pinned public GEO inputs of the existing [reader](../drug_repurposing/redox_lipid_recovery_20261225/replay.py). [Code](aux.py), [means](aux_means.tsv), [overlap](aux_overlap.tsv). At least 500 UMIs, two or three marker detections and no second class with two detections. Depth deciles pooled within each class and threshold. Average within-stratum per-nucleus counts per million, weighted by the smaller stratum count across genotypes. Overlap counts are unweighted on common support. One pool per genotype. No animal-level precision estimate or extrapolation to human cortex.

## 2 · Identical RNA abundance would not identify drug action

**Assembly.** In [Table S1a, p. 35](https://research-information.bris.ac.uk/ws/files/157240931/Binder1.pdf#page=35), introducing CNIH2 with GluA1i/GluA2i and γ8 shifted LY3130481 IC50 from 8.8 to 23 nM and maximum inhibition from 89.7% to 66.5% (11 and 12 cells). The γ8 occupancy of a channel may change too. Relative preservation of Cnih2 nuclear RNA does not predict drug resistance.

**Direction.** [Recombinant receptors, Fig. 6](https://www.nature.com/articles/s41467-023-37259-5) showed opposite effects of JNJ-61432059 (experimental probe) on desensitization with GluA1 and GluA2Q even with linked γ8. JNJ-55511118 (experimental drug) behaved differently. This is a reason to compare peak and late current, pore composition and editing. Neither the behavior of one compound nor that of an unedited subunit should be projected onto all native receptors.

## 3 · Apparent motor sparing is insufficient

**Performance.** [Maher et al., Figs. 7–8 and S10](https://doi.org/10.1124/jpet.115.231712) observed protection in amygdala kindling in 11/12 versus 1/12 rats. At a corresponding exposure schedule in a separate cohort, early spatial acquisition slowed before performance caught up. Lack of a rotarod deficit in mice cannot settle the cognitive question. [LY3130481, abstract](https://pubmed.ncbi.nlm.nih.gov/28757050/) also separates spontaneous alternation and trace conditioning from delay conditioning. In studying SCAR12-like functional preservation, distinguish starting, retaining and flexibly changing a response.

**Injury.** [Kainate, Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2141854/) found substantially less hippocampal injury with γ8 loss despite a comparable behavioral seizure index (five null versus eight heterozygous animals for index). [Another study, abstract](https://pubmed.ncbi.nlm.nih.gov/25921737/) found less tonic convulsion and lethality. Endpoint definitions and preparations differ. Neither result equates neuronal preservation with seizure prevention or useful learning.

## 4 · When would adding a partner be informative?

**Decision.** ES-481 (experimental drug) remains a head-to-head mechanistic comparator. The data strengthen the case for measuring receptor composition before testing a partner. They do not identify a residual bioenergetic lesion caused by receptor modulation. Compare available inhibitory output, initial acquisition and subsequent recovery. If energy falls first at matched successful work despite useful initial recruitment, a creatine comparison could test reserve loading. If first PV input disappears with intact energy, no such rationale remains. The perampanel pairs remain held, and the existing metabolic comparisons retain their ranks. No pediatric exposure or combination efficacy inferred.

## Next four questions

1. Does the apparent Cacng8 divergence persist after accounting for excitatory subpopulation and sparse detection?
2. Do other pore or scaffold genes show the same separation between nuclei and tissue?
3. Can altered GluA2 editing or receptor composition change the calcium cost of the same synaptic output?
4. Which finding would justify a downstream calcium or redox partner without sacrificing plasticity?

### Primary source locators

[PMID 27820603](https://pubmed.ncbi.nlm.nih.gov/27820603/) · [PMID 27076426](https://pubmed.ncbi.nlm.nih.gov/27076426/) · [PMID 32901915](https://pubmed.ncbi.nlm.nih.gov/32901915/) · [PMID 36966141](https://pubmed.ncbi.nlm.nih.gov/36966141/) · [PMID 26989142](https://pubmed.ncbi.nlm.nih.gov/26989142/) · [PMID 28757050](https://pubmed.ncbi.nlm.nih.gov/28757050/) · [PMID 18000041](https://pubmed.ncbi.nlm.nih.gov/18000041/) · [PMID 25921737](https://pubmed.ncbi.nlm.nih.gov/25921737/)
