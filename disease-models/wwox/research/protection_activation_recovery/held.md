# Cycle 103 · Does the GluA2 editing split repeat?

[Cycle 102](editing.md) identified a post hoc difference between splice paths despite an almost unchanged overall R/G fraction. A second question is whether such a split, even if real, predicts the response to a short train. We separated a technical prediction from a biological interpretation. Public data and targeted passages only.

## 1 · A prediction on unused read positions

**Design.** The [plan](held_plan.md) was fixed locally before reading these positions (2026-12-28 02:50:10 UTC, SHA256 7e1db21e475da7c1436488b48481f6e9d45f733752e99ba65b355cccfa8c4d24). This was not an external preregistration. In each mouse, subtract the percent G among A or G on the flop path from that on the flip path. Compare mutant minus control, weighting both sexes equally. We predicted a positive difference and defined directional coherence in advance. The held reads come from the same ten mice as the initial result. Only the positions are new. [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425).

**Result.** The positive prediction failed. The earlier mutant minus control contrast of +13.66 percentage points became −2.22 points (control 17.69, mutant 15.47). Flip changed by −0.05 and flop by +2.17 points. Neither component moved as predicted. The sex-specific contrasts were +2.48 and −6.93. Overall R/G changed by +1.45 points. Do not select the apparently favorable sex or the new increase in flip fraction after the fact. Lower the priority of a specific change in R/G coupling in P47T. No biological reversal can be inferred.

**Sensitivity.** Removing one animal gave −10.87 to +6.43 points. An unweighted comparison gave +0.28. The two-sided assignment count was 78/100 on new reads versus 4/100 initially, assuming within-sex exchangeability. A secondary interaction measured as log odds of editing on flip versus flop was undefined for the full new comparison because a count was zero. No continuity correction was introduced. For the pore site the new reads contained 83 G and one A in controls and 87 G with no A in P47T. One noncanonical T at the flop R/G site was outside A and G counts. Measurement error could produce isolated nonconsensus bases. These data disfavor a widespread pore editing deficit in this model only.

**Alternative.** Chronic activity can change this association. In [rat CA1, Figs. 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3553983/), activity manipulations shifted edited flip and unedited flop representation reversibly, with a different response in CA3. [Editing and adjacent splicing, Figs. 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC1920255/) also support coupling without a universal direction. Exact matching of flanks discards molecules with additional sequence changes. Neither study identifies the mechanism in adult P47T cortex. Assess cell class, region, recent activity and mature RNA before attributing a residual effect to WWOX.

## 2 · Recovery and receptor trafficking are separate questions

**Kinetics.** In [recombinant GluA1/GluA2(R), Tables 3 and 4](https://www.nature.com/articles/s41598-017-13233-2), GluA2-flop with GluA1-flop had desensitization rates of 398 versus 214 per second for edited versus unedited R/G. With GluA1-flip these were 308 versus 164. The flip form of GluA2 showed little corresponding contrast. Desensitization and opening during agonist exposure cannot identify recovery between pulses.

**Functional counterexample.** [Penn et al., Figs. 3–4 and S4 discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC3500689/) found different train responses for splice combinations, yet identical responses were reported for the two GluA2-flop R/G forms in that comparison. Following chronic activity deprivation the CA1 fifth-to-first EPSP ratio increased from 0.65 to 0.90 at 10 Hz. Ask whether the absolute fifth response improves. [ER processing, Fig. 3](https://pubmed.ncbi.nlm.nih.gov/16815334/) identifies an additional possibility. The unedited R/G form of Q/R-edited flop exited the ER more efficiently. Maturation does not specify synaptic abundance.

**Partner screen.** We compared TPM shares within two full-length transcript pairs in [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682). The serine path of Gria1 changed by −8.28 percentage points in S hippocampus and −7.79 in S cortex. Omit-one ranges were −12.78 to −4.10 and −10.80 to −4.46. Unadjusted assignment tails were 4/10 and 6/35. Whole knockout hippocampus instead gave +5.29. The corresponding Gria2 contrasts were −3.87, −1.60 and +2.84. [Estimates and transcript IDs](partner.tsv). These two products per gene also differ outside the cassette. This is a transcript allocation screen. It cannot resolve the makeup of any heteromer, and these P17 samples are not the adult P47T animals.

## 3 · Recruitment and protection

**Circuit decision.** Test whether the presynaptic drive to an inhibitory neuron is maintained, followed by its spike timing and the downstream inhibitory response. Residual calcium in a principal cell and useful excitation of an interneuron have different consequences. If a brief train is preserved despite a reproducible RNA shift, lower the priority of a kinetic explanation. If surface GluA2 changes despite similar kinetics, the trafficking hypothesis remains open. A direct GluA2 Q/R comparison with perampanel [abstract](https://pubmed.ncbi.nlm.nih.gov/32911258/) cannot answer a question about R/G by splice variant. No tested predictor of perampanel response in WWOX emerged.

## 4 · A new experimental combination, held in both orders

**Direct interaction.** [Decanoic acid (C10) plus perampanel (medicine), Fig. 1 and abstract](https://doi.org/10.1111/epi.14578) has direct evidence against singles. In the recombinant comparison, nominal C10 at 50–100 µM shifted perampanel IC50 from 6.2 to about 2.1–2.2 µM. The [human slice results, Fig. 2D–E](https://discovery.ucl.ac.uk/id/eprint/10059596/7/Augustin%20VoR%20Augustin_et_al-2018-Epilepsia.pdf#page=5) also show suppression. The text reports perampanel at 0.5 µmol/L while the example-trace caption says 0.5 mmol/L. This thousand-fold discrepancy precludes treating the example as a calibrated exposure. Activity could fall through greater receptor inhibition alone. No incremental metabolic recovery can be inferred. No additional confidence for the glutamine or ubiquinol combinations follows.

**Exposure.** [MCT blend feasibility study, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8557697/) reported median plasma C10 at visit C of 165.1 µmol/L in children and 104.8 in adults, with large dispersion. Only 23/35 children and 18/26 adults completed. Gastrointestinal intolerance contributed to withdrawal. This was a blend with C8. The circulating concentration does not estimate unbound synaptic C10 or simultaneous exposure to perampanel. The clinical and experimental preparations differ.

**Decision.** Add this combination on hold as a comparator for increased receptor blockade, distinct from an estimate of therapeutic promise. Measure recurrence, absolute inhibitory and excitatory responses, ATP and calcium recovery at matched initial work and matched recurrence suppression. First separate a failure of input from a defect in post-load recovery. No administration recommendation.

## Next four questions

1. Does the C10 interaction persist in a model of physiological synaptic transmission or only with prolonged agonist exposure?
2. Is the simultaneous free concentration at the target plausible, given formulation and binding?
3. Can directly reduced excitation be separated from an oxidative or astrocytic fuel benefit at the same work?
4. Which lower-risk research comparison distinguishes a useful metabolic benefit from loss of feedback inhibition?

## Replay

[Read retrieval](held.py) checks the earlier sequence digest before counting the next six million read-one sequences per first technical run. [New counts](held_reads.tsv), [comparison](heldtest.py), [results](held_summary.tsv), [partner calculation](partner.py). Use the same public input cache as [cycle 102](editing.md). Within this directory run `python3 -B heldtest.py . OUT` and `python3 -B partner.py CACHE OUT`. For independent retrieval run `python3 -B held.py CACHE OUT --fetch` in a fresh output directory and compare held_reads.tsv. Technical sensitivity does not address biological replication.

### Primary source locators

[PMID 23172290](https://pubmed.ncbi.nlm.nih.gov/23172290/) · [PMID 17517775](https://pubmed.ncbi.nlm.nih.gov/17517775/) · [PMID 29057893](https://pubmed.ncbi.nlm.nih.gov/29057893/) · [PMID 23141062](https://pubmed.ncbi.nlm.nih.gov/23141062/) · [PMID 16815334](https://pubmed.ncbi.nlm.nih.gov/16815334/) · [PMID 32911258](https://pubmed.ncbi.nlm.nih.gov/32911258/) · [PMID 30324610](https://pubmed.ncbi.nlm.nih.gov/30324610/) · [PMID 34729477](https://pubmed.ncbi.nlm.nih.gov/34729477/)
