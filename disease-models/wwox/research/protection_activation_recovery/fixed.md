# Cycle 132 · Preserved relative GluA4 can coexist with a smaller AMPA transcript pool

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Test delayed inhibitory recruitment under controlled input. A higher relative Gria4 signal coexists with nearly unchanged Gria4 and lower summed AMPA transcripts. None of these estimates measures AMPA current. No evidence yet that a compound would selectively preserve this route.

## 1 · Fix the matched support

**Fixed.** In [the same screen](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), PMID 42039528, preserve every original thalamus-independent cortical match and its animal and litter weight. Associate each guide profile with the original mean of its two stratum controls. Split those fixed contributions by the four recorded identifiers. Gria4 relative to the sum of Gria1–3 in SST gives 1.245, 1.478, 1.080 and 1.495. Cortical PV gives 1.061, 0.889, 1.156 and 0.922. [Table](fixed.tsv). There are zero strata containing all four guides together. This method removes rematching drift. It cannot compare different guides under identical biological representation.

## 2 · Which component changes?

**Components.** SST Gria1 to Gria4 folds 0.707, 0.859, 0.797, 1.017. The sum of all four gives 0.825. Gria1–3 together give 0.799, or 0.831 relative to the four vesicle markers and 0.814 relative to Gad1 plus Gad2. The corresponding four separate guide estimates for Gria1–3 all fall below parity (0.772–0.901). Gria4 itself varies from 0.837 to 1.348. Pooled Wwox 1.079 leaves target engagement uncertain. The result is compatible with selective relative preservation in a changing population. The underlying dataset is unchanged.

## 3 · Does this transfer to another preparation?

**Tissue.** [Bulk estimates](fixed_bulk.tsv) in [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682). Gria4/other in P17 hippocampus changes from 1.253 to 0.910 with coding restriction. Cortex gives 1.091 and 1.039. All four single-library omission ranges cross one. No independent replication in identified SST neurons and no inference about maturation.

**Contacts.** [PMID 29311821](https://pmc.ncbi.nlm.nih.gov/articles/PMC5744073/), Figure 4. In stargazer cortex GluA4 density on PV excitatory postsynaptic sites fell from 7.42 to 5.25 immunogold particles per micrometre, with lower GluA1 and GluA2/3 too. No direct comparison with SST. Measure receptor density at existing contacts separately from contact number. [Baylor AES 1.019](https://aesnet.org/abstractslisting/cellular-and-circuit-dysfunction-driving-targeted-therapy-in-wwox-epilepsy) describes impaired excitability and recruitment in Wwox inhibitory cells. It does not resolve afferent class, subunit or intervention identity. [PMID 34634460](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/), Figure 4, measures miniature excitatory currents in pyramidal neurons. Those currents cannot close this gap.

## 4 · Which response could a compound spare or impair?

**Time.** [PMID 18245383](https://pmc.ncbi.nlm.nih.gov/articles/PMC2538896/), Figure 2. In mouse thalamocortical trains at 10–40 Hz, 86% of recorded fast-spiking/PV cells showed depression and 90% of the somatostatin cells showed facilitation. The latter can miss the first stimuli and still provide later inhibition. This is a pathway- and preparation-specific discriminator. Compare absolute first and late excitatory input to both cell types, recruitment and inhibitory transfer to principal cells. Direct current injection bypasses the relevant input.

**Isolation.** [PMID 36070750](https://pmc.ncbi.nlm.nih.gov/articles/PMC9588671/), Figure 8. Perampanel at 0.5 µM was associated with smaller spontaneous EPSCs, no detected change in spontaneous IPSCs and greater evoked IPSCs. AP5 and NBQX isolated inhibition during measurement. [PMID 26608744](https://pmc.ncbi.nlm.nih.gov/articles/PMC4805082/), Figure 2. Decanoic acid at 300 µM reduced evoked EPSCs by 38.9% with no detected change in isolated IPSCs, six observations per assay. AMPA blockade during the inhibitory assay prevents testing intact excitatory recruitment. [PMID 32911258](https://pubmed.ncbi.nlm.nih.gov/32911258/), abstract, receptor expression systems show perampanel activity across AMPA subunits. Native mixed channels and their auxiliary proteins remain unresolved.

**Strategy.** Keep C10 plus perampanel conditional on a separate intact-circuit test. Require improvement over each component while preserving late inhibitory recruitment and discrimination. A deficit confined to incoming excitation would weaken an intrinsic excitability rescue strategy, while intact input with failing spikes would support testing intrinsic mechanisms first. No pair has demonstrated this in WWOX.

**Replay.** Run `python3 -B PATH/fixed.py CACHE AUX OUTPUT` as in [cycle 131](gverify.md). Both tables reproduced byte for byte. The detected mode applies calculations to detection indicators. Sums in this mode count detected genes per profile. No cross-guide common stratum is implied.

**Next four questions.** Do changes persist within finer SST populations? Is another synaptic family similarly affected? Which input pathways show the opposite temporal profile? Can preserved late inhibition result from compensatory release rather than preserved recruitment?
