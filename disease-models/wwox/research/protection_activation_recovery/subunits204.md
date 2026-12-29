# A similar subunit ratio can hide two different changes

Cycle 204 · [Follow-up question](plan204.md) after the [odd-chain comparison](donor203.md). The same PCCA to PCCB ratio does not imply the same limiting enzyme component. Two interrogations of a related set of libraries are not two replications.

## 1 · What is actually lower?

**Annotation.** [P17 hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) from the Syn deletion family. S-KO/control geometric ratio of within-library Pcca over Pccb. No offsets. Inclusion decisions use the matched Ensembl 92 transcript model.

| Scope | Hippocampus, 3 vs 2 | Cortex, 3 vs 4 |
|---|---:|---:|
| All annotated transcripts | 0.656 | 0.634 |
| Protein coding | 0.491 | 0.500 |
| Coding weighted by effective length | 0.576 | 0.587 |
| Without incomplete CDS tags | 0.574 | 0.600 |
| Same restriction, omit each library | 0.541–0.607 | 0.540–0.723 |

The last comparison uses one Pcca and two Pccb isoforms. Omission of the sole complete Pcca cannot give another complete coding ratio. In the broader coding analysis, deleting one path where the ratio is still defined retains the direction. Deleting the dominant Pccb transcript gives 0.189 and 0.171, relying on residual estimates. Effective-length weighting is only a fragment sensitivity and cannot recover unreported counts.

**Two sources.** Pcca spans 356,777 bases and Pccb spans 52,867. Compare each with 50 nearest coding-complete genes in log2 genomic span and pooled log2 abundance, excluding the target panel. In hippocampus adjusted Pcca and Pccb changes are 0.641 and 1.143. In cortex they are 0.958 and 1.604. The two adjusted ratios are 0.561 and 0.597. In cortex the large denominator change dominates. Of 2,500 ordered combinations of those peer genes 8.2% and 7.0% respectively have a log contrast as low or lower than the target. Reused genes make this a descriptive distribution. Length-related transcription or capture alone need not account for the difference, but the peers are not a cell correction.

## 2 · Check biotin handling and a second carboxylase

**Cofactor fork.** Relative to the median gene fold of the same scope, coding Hlcs is 0.632 and 0.395. Restricting to complete coding annotations gives 1.040 and 1.069. Slc5a6 remains lower at 0.560 and 0.682, whereas Btd is 0.896 and 0.942. A lower Slc5a6 cannot distinguish substrate scarcity, endothelial RNA representation or broader transport changes. The apparent Hlcs deficit is annotation-sensitive.

**Parallel pair.** Mccc1 relative to Mccc2 is 0.587 and 0.792 with complete coding estimates, compared with 0.891 and 0.998 for all transcripts. The apparent imbalance of two alpha to beta subunit pairs warrants a joint composition challenge. The RNA ratio alone measures neither protein stoichiometry nor biotin occupancy.

## 3 · Could composition be sufficient?

**Reference envelope.** [PMID 25186741](https://pmc.ncbi.nlm.nih.gov/articles/PMC4152602/), [GSE52564](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE52564). Mean Pcca/Pccb ranges from 0.156 in myelinating oligodendrocytes to 1.559 in endothelium. Any mixture with common positive weights has a ratio inside this interval, using Pccb-weighted contributions. The extreme fold between two mixtures is 0.100. This broad bound permits a halving but does not show that realistic shifts can produce it. Removing only low-ratio myelinating cells from most mixtures predicts an increase, a useful counterprediction. Cell classes and ages overlap imperfectly.

**Developmental trap.** [PMID 38594596, associated public tables](https://github.com/noush-joglekar/biccn_tilgner_scisorseq/tree/f2e7efb285f6df0264ffcb3946553416e4f1986f/data). In an independent mouse reference, summing all transcript weights by stable gene ID gives P21/P14 ratios of Pcca/Pccb of 0.553 in visual cortex and 0.573 in hippocampus. This tempting numerical match is fragile. Feature labels under the same ID include names from other genes, including Hmgn2 and Gm12440. Those names do not prove wrong mapping, but restricting to independently annotated coding paths leaves zero denominator support in P14 visual cortex and changes the hippocampal ratio to 0.388. The latter is a developmental decrease, so a simple shift to a younger state would point the other way there. No developmental equivalence claimed.

## 4 · Does an available cofactor rescue an enzyme?

**Assembly.** [PMID 38204914, Figs. 4–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC10776996/) shows that altering PCCA splicing can increase both subunit proteins and enzyme activity. Conversely a HepG2 model retained approximately 30% activity without the corresponding marker accumulation at baseline. [PMID 540014, abstract](https://pubmed.ncbi.nlm.nih.gov/540014/) reports a biotin response of MCC but essentially unchanged PCC activity in PCC-deficient fibroblasts. Genetic enzyme deficiencies and a liver line are mechanistic controls only.

**Alternative route.** [PMID 17286595, abstract](https://pubmed.ncbi.nlm.nih.gov/17286595/) reports that neurons take up propionate and express PCC despite limited conversion of extracellular propionate. Oxidation of isoleucine supplies an alternative route within mitochondria. A failure at activation or matrix entry can mimic low PCC. [PMID 29339464, abstract](https://pubmed.ncbi.nlm.nih.gov/29339464/) shows that excess propionate can independently inhibit GABA transaminase and raise extracellular GABA. Neither finding establishes the same effect of heptanoate or C5 ketones.

**Priority.** [PMID 25809983, abstract](https://pubmed.ncbi.nlm.nih.gov/25809983/) assigns 88.7% of measured biotin uptake in a human brain endothelial cell line to SLC5A6. Uptake into the barrier is not trans-barrier delivery. Keep thiamine with biotin on hold and C7 with BHB exploratory. Before considering a biotin partner, separate biotinylated PCCA, both mature proteins, assembled PCC and activity per complex. If MCC responds while PCC remains low, deprioritize generic biotin shortage. If propionyl-CoA formation fails, interrogate entry instead. No new pair or tested WWOX intervention.

## Audit and next comparisons

[subunit204.py](subunit204.py) generates [isoform values](tx204.tsv), [ratios](ratios204.tsv), [marker estimates](biotin204.tsv), [peer lists](sets204.tsv) and [adjusted contrasts](residual204.tsv). Run [mix204.py](mix204.py) from the repository root with the cycle 195 pinned long-read cache and this folder, followed by [check204.py](check204.py). [Sorted](sorted204.tsv), [bounds](hull204.tsv), [by stable ID](age204.tsv), [split](split204.tsv), [mapping](tags204.tsv), [alternative labels](bylabel204.tsv) and [age comparison](agefold204.tsv). Fractional weights in the reference are not counts of animals. Targeted results and abstracts only.

1. Can a single plausible composition change explain both alpha/beta ratios and Slc5a6?
2. Do label-independent marker panels support this change in the same libraries?
3. Is the multivitamin transporter signal endothelial, neuronal or shared?
4. Which substrate or cofactor interpretation is most vulnerable to this alternative?
