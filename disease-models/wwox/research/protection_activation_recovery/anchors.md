# Cycle 142 · A relative RGS7BP signal in organoids does not transfer uniformly

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Prioritize timing after removal of inhibitory input in a developmentally matched system. Test R7BP localization alongside total RGS7. Neither a receptor-specific defect nor a benefit from shortening the signal has been demonstrated in WWOX.

## 1 · Does the relative signal survive?

**Human.** [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), [week 15 organoid contrasts](anchors.tsv). RGS7BP loss/control 0.461 by CPM (leave-one range 0.425–0.508), 0.543 relative to RGS7, 0.407 relative to GNB5, 0.545 relative to GPR158 and 0.662 relative to the geometric mean of SYN1, SYT1, SNAP25 and MAP2. Only one of fifteen library allocations reaches the absolute log contrast against the neuronal reference. This exploratory comparison has four loss and two control libraries after QC and one genetic background. Reference genes do not reconstruct maturity or cell composition.

**Tissue.** [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), P17 neuronal deletion. Rgs7bp is 0.731 hippocampal and 0.833 cortical by total TPM. Relative to Rgs7 the folds are 1.081 and 1.026, relative to Gpr158 1.031 and 1.009. Other components decline too. Selectivity seen in the [pooled excitatory profiles](shutoff.md) against Rgs7 is not a robust whole-tissue finding.

## 2 · What does the alternative anchor add?

**Comparator.** [Time and region checks](anchors_time.tsv) using [cycle 135 methods and datasets](pairtime.md). In P47T relative Rgs7bp/Gpr158 is 1.100–1.186 across four regions. In two acquired seizure studies all six contrasts are above one, even while Rgs7bp/Rgs7 is below one. These are multiple outcomes within three study families. A low ratio to Rgs7 is insufficient to identify WWOX loss, and the uniquely low organoid ratio to GPR158 could be developmental.

**Competition.** [PMID 30315127](https://pmc.ncbi.nlm.nih.gov/articles/PMC6234300/), Figures 2, 5–6 and 8. GPR158 and R7BP contribute to membrane association, yet their individual deletions did not have equivalent effects on GIRK kinetics. Overexpressing GPR158 lengthened deactivation. The partition of RGS7 between complexes could matter more than its total abundance. A transcript ratio cannot assign competition in an intact neuron.

## 3 · Does localization change on the right clock?

**Localization.** [PMID 21343290](https://pmc.ncbi.nlm.nih.gov/articles/PMC3075713/), Figures 1 and 6–7, and [PMID 24385443](https://pmc.ncbi.nlm.nih.gov/articles/PMC3937690/), Figures 2–4. Gi/o signaling and reversible lipid modification affect R7BP localization. Perturbing cycling can redistribute the protein and slow GIRK deactivation. Assays lasting hours support a possible baseline predisposition. They do not establish relocalization within seconds after an event. Distinguish the distribution before stimulation from current decay afterward.

## 4 · Would a long response necessarily compromise function?

**Counterexample.** [PMID 24755289](https://pmc.ncbi.nlm.nih.gov/articles/PMC3988575/), Figure 6. Despite delayed signal termination in Rgs7-deficient preparations, potentiation reached 166 ± 9% versus 155 ± 6% in WT (p=0.33), while depression and depotentiation differed. Absence of a detected difference does not establish equivalence. The informative comparison includes reset after successful recruitment and the ability to respond to changed input.

**Choice.** Hold both mechanistic and delivery positions. Neither a selective late defect nor a concentration that corrects R7BP-dependent timing has been shown for ganaxolone plus tiagabine. Compare creatine plus pyruvate when metabolic recovery lags. A prolonged current with normal late function would remove the rationale for shortening it in that context.

**Replay.** Run `python3 -B PATH/anchors.py CACHE OUTPUT` with [cycle 140 inputs](tails.md) excluding the protein files, plus [organoid counts](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv). Within-library log contrasts, equal sex weighting for P47T, single omissions and descriptive assignment tails. Human gene labels harmonized to mouse casing in tables. Both tables matched on replay.

**Next four questions.** Do neuronal age and identity account for the Rgs7bp contrast? Which partner changes in those same profiles? Does the alternative anchor alter synaptic architecture independently of GIRK? Does response preservation depend on stimulation frequency?
