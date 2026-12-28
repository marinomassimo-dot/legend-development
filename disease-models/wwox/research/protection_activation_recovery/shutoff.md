# Cycle 141 · Weak support for a GIRK2 splice call and a separate candidate for delayed shutoff

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Downgrade the GIRK2a abundance explanation pending direct terminal-junction evidence. Prioritize a high-load test of inhibition ending on time, separately for GABA-B and adenosine A1. In Wwox the profile that nominates this question is reduced Rgs7bp with nearly unchanged Rgs7. It does not demonstrate a defective complex.

## 1 · Does the hippocampal ratio generalize?

**Models.** [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), [within-study contrasts](shutoff_iso.tsv). For GIRK2c/a the neuronal and Nestin contrasts are 1.414 and 1.602 (four of six and four of four loss-control comparisons higher). The whole-loss contrast is 0.633 (single omissions 0.341–1.178). The mean control share of c already differs between groups, 0.616, 0.566 and 0.808. Distinct controls and tiny groups preclude a severity gradient. This is one P17 study family.

## 2 · Identifiable reference proteins need not imply identifiable abundances

**Sequence.** [Window counts](shutoff_windows.tsv) against the three release 92 Kcnj6 cDNAs identified [previously](tails_mapping.tsv). Of 1,674 possible 100-base windows in GIRK2a, four differ from every same-length window in the other two transcripts. For GIRK2c the count is 1,317 of 2,987. Across 50, 75, 100 and 150 bases the short form retains only four such starts, at the end. Exact unstrandedness, paired-fragment pattern, abundance allocation and genome-wide mappability are outside this calculation. No observed reads counted. A shared-region estimate can still carry information, but a precise isoform assignment requires a more direct check.

## 3 · Could the brake last after input subsides?

**Anchor.** [Matched P17 profiles](shutoff.tsv) from [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684). Excitatory Rgs7bp is 0.802 (0.828 stricter), Rgs7 0.991 (0.975), Gnb5 1.196 (1.208). With and without Prox1 detection Rgs7bp is 0.716 and 0.857, respectively. Relative directions do not demonstrate protein recruitment to membrane or identify a rate-limiting step. One nuclear pool per arm.

**Dose.** [PMID 24755289](https://elifesciences.org/articles/02053), Figure 2D. Losing R7BP in cultured hippocampal neurons slowed GIRK deactivation mostly at higher agonist concentrations. [PMID 30315127](https://pmc.ncbi.nlm.nih.gov/articles/PMC6234300/), Figures 4–7, recovery of calcium-channel current from baclofen inhibition had a half-time of 2.4 s in control, 3.8 s with loss of R7BP and 5.0 s with loss of RGS7. Barium current is not glutamate release. Complete loss provides no estimate for a modest transcriptional difference.

**Specificity.** [PMID 39542413](https://pmc.ncbi.nlm.nih.gov/articles/PMC11923652/), Figures 3 and 7. RGS7 deletion prolonged baclofen response decay, while measured responses to saturating adenosine did not detectably differ. The receptors had unequal access to an overlapping GIRK pool. Compare both matched peak and matched fractions of each maximal response. An effect on RGS7 cannot simply be assigned to R7BP or generalized to an extracellular adenosine excess.

## 4 · Is the signal still present or has the receptor failed to reset?

**Input.** [PMID 19193888](https://pmc.ncbi.nlm.nih.gov/articles/PMC6666076/), Figure 6. Presynaptic GABA-B1a-dependent depression of the mossy-fiber test response can persist after conditioning with adenosine A1 blocked. Compare evoked glutamate release with postsynaptic current, direct firing and response to a second afferent train. Normal direct firing plus reduced glutamate release would favor diminished input.

**Action.** Compare ligand clearance, response after verified removal and ATP recovery in the same interval. A persistent GABA-B current despite recovered ATP and cleared ligand would strengthen a termination mechanism. Normal kinetics after removal would redirect attention upstream. Hold ganaxolone plus tiagabine as a mechanistic comparison. No verified adjustment of R7BP by the combination and no reason to infer a patient-specific sequence.

**Replay.** Run `python3 -B PATH/shutoff.py OUTPUT` after [tails.py](tails.md) with the same cDNA, bulk and [nuclear inputs](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv). Counts reflect exact forward sequence windows. Ratios use geometric means. Three outputs matched byte for byte.

**Next four questions.** Does Rgs7bp fall relative to Rgs7 across systems? Is the scaffold signal unique to WWOX loss? Does membrane recruitment depend on a second anchoring protein? Can receptor-specific recovery coexist with normal secondary responses?
