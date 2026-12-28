# Cycle 128 · Separate who remains in the sample from how controls are weighted

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Nearly all the change in the initial channel ratio follows the retained Wwox profiles and weights. Higher Pvalb is more stable. A first response, a correct response and sustained discriminative performance warrant separate measurement. The leading comparison remains a test of recovery under matched demand.

## 1 · What changed in the thalamic contrast?

**Decomposition.** [Analysis choices](reweight_plan.md), [results](reweight.tsv) from the same [public screen](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), PMID 42039528. Guide-depth matching in the mixed RT-ZI group keeps 17 of 24 guide profiles. The Kcnn2/Cacna1i fold starts at 0.81485. Keep the 17 and their new weights, but give each the controls from its original stratum. The fold becomes 0.99494. Restricting controls to also match the guide indicator gives 0.99365. The changes are +0.18009 and −0.00129. They quantify sensitivity to the estimand. They do not prove which sample is biologically representative.

**Alternative.** Repeating for detected Spp1 and Ecel1 instead of guide depth moves 0.81485 to 0.75448 and then 0.69683. Selection and control changes are of comparable magnitude in this case. Combining the adjustments retains seven profiles. Partial overlap limits generalization. Avoid selecting the most favorable configuration.

## 2 · Which biological direction is least dependent on this choice?

**Markers.** In the 17-profile comparison Pvalb was 1.319, almost unchanged from the 24-profile fold 1.320. Relative to summed Gad1 and Gad2, Slc32a1, Syt2 and the sum of Kcnc1 and Kcnc2 the ratios of ratios were 1.237, 1.689, 1.357 and 1.288. Four correlated denominators test sensitivity within one family. They offer no independent evidence of stronger inhibition or more cells. Wwox RNA was 0.550 versus the initial 0.708.

**Synthesis.** Gss was detected in ten of the initial 24. Its apparent 1.600 fold changed to 1.404 with guide matching. Against Gclc the latter comparison gives 0.964 and against Gsr 1.283. The [separate coding analysis](../drug_repurposing/neuronal_gss/README.md) in P17 neuronal deletion hippocampus estimated 0.339 for the two complete coding products from three versus two libraries. The tissues, readouts, perturbations and ages do not support averaging these estimates. GSS capacity in reticular neurons remains open.

## 3 · Redox response and network function

**Mediation.** [PMID 26572666](https://pmc.ncbi.nlm.nih.gov/articles/PMC4720670/), Figures 2–3. In an EAAC1-deficient model GCL inhibition removed the neuronal GSH and protection benefit of NAC. In an independent adult early psychosis pilot [PMID 31283822](https://pmc.ncbi.nlm.nih.gov/articles/PMC6672595/), Figures 2 and 5, connectivity changed but its association with change in brain GSH in the NAC arm was unresolved (reported r = 0.33, P = 0.17). Neither study tests a WWOX-specific GSS limitation.

**Cortical.** [PMID 18004285](https://www.alamaya.net/wp-content/uploads/2015/04/lavoie-npp-2008.pdf), Figure 2 and Table 2. In a small adult crossover study NAC improved mismatch negativity without a detected timing advantage, mean reaction times 800 vs 829 ms. Near-ceiling accuracy and blood rather than brain GSH limit interpretation. These data do not establish an incremental effect of adding sulforaphane.

## 4 · Operational definition of useful recovery

**Return.** [PMID 34867222](https://pmc.ncbi.nlm.nih.gov/articles/PMC8637163/) Figure 3. Five of eight rats regained the windowed accuracy criterion after righting, reported median 63.1 min. Response accuracy omitted missing responses. [PMID 32049333](https://pmc.ncbi.nlm.nih.gov/articles/PMC7868001/) Figure 1 and S4, in two macaques after anesthesia the return of task initiation preceded high accuracy and residual slowing was measurable. Neither establishes postictal or WOREE timing.

**Comparison.** Record the first response, correctness per offered opportunity including omissions, sustained correct responses and false alarms. Where a task is unavailable, state explicitly which dimensions remain unobserved. In neural preparations separate verified input, evoked charge per spike, actual late inhibition and spontaneous activity. A response detected earlier with worse later selectivity is a trade-off. Require incremental functional improvement over each constituent at comparable initial recruitment and energy demand.

**Replay.** Run [reweight.py](reweight.py) using CACHE and OUTPUT per [cycle 127](cosk.md). The full standardization uses the original strata for the control comparison conditional on retained guide weights. Each matched table preserves its own target composition. Recalculation from the verified cache reproduced identical output.

**Next four questions.** Do the marker ratios survive equal animal weighting? Can a held-out model distinguish high PV detectability from a cell mixture? Which kinetic signature identifies an energy-independent pause? Can a functional test reverse the order of the top combinations?
