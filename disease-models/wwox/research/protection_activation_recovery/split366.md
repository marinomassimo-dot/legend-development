# Cycle 366 · A pooled effect can belong to different cells

**Decision.** Preserve the cortical PV voltage and antioxidant question. Reduce reliance on a strong-input marker, a pooled change in channel partners or a seizure count alone. Document the first joint pharmacology lead from this branch on hold.

**Electrical control.** [PMID 33184512](https://pubmed.ncbi.nlm.nih.gov/33184512/) · [plan](design366.md) · [code](passive366.py) · [resampling](passive366.tsv) · [transfer](warm366.tsv). In 233 healthy mouse Pvalb cells, the smaller Brier gain from adding Abcc8 across two RNA definitions is +0.00332 at 140 pA after resistance adjustment. All 96 mouse omissions preserve the sign. Only 1,297/2,000 full mouse resamples preserve the gain in both definitions. Counting one omission at a time substantially overstates stability if treated as replication.

- With voltage and nonlinear terms, gain at 140 pA is +0.00298. Adding the first spike indicator, count over the first 100 ms and starting voltage at the next lower current to the baseline leaves +0.00180. The comparison at 100 pA then gives +0.00296. In only 709/2,000 resamples is the 140 pA gain greater than the 100 pA gain for both RNA definitions. There is no reliable preference for a high input. Activity at the other current may be on the very pathway of interest. This is a question of extra information, with no assumption about the chronology of sweeps.
- Applying the fitted room models to ten cells from five further mice in the warmer preparation, three cells have early spikes at 140 pA. Every specification gives a higher mean mouse loss after adding the marker at that current. Composition, temperature and recording differences are confounded. This small transfer check is insufficient to exclude an effect.
- One thread, same scratch as [363](channel363.md), run passive366.py SCRATCH BLOCKS LO HI over [0,2097) then SCRATCH BLOCKS OUT. Recompute held-out predictions on each refit. The summary checks unique complete keys and reproduces the comparison in 365 to within 0.00000011. These are resampling sensitivities after selection and do not test KATP engagement.

**Two populations.** [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · [subclasses, control arms and marker selection](population366.md). None of four major hippocampal excitatory subclasses has all three pooled directions. The cortical PV contrast between Kcnq5 and Gpx1 is more persistent. When all other guide targets can select the greatest absolute standardized separation among seven genes, 15 of 1,528 attain at least the separation observed for Wwox guides versus mean controls. The within-cell relationship is unresolved. Neither result assigns the sign of a conductance.

**Two components.** [Evidence and figure checks](compare366.md) · [PMID 42032841](https://pmc.ncbi.nlm.nih.gov/articles/PMC13109079/), [38325382](https://pmc.ncbi.nlm.nih.gov/articles/PMC10897598/), [41790165](https://pmc.ncbi.nlm.nih.gov/articles/PMC12965916/) and [36256600](https://pubmed.ncbi.nlm.nih.gov/36256600/). Memantine (drug) plus FP802 (experimental compound) was reported to reduce events versus control in a different genetic epilepsy model. The rate unit differs between the plot and caption. A separate immunoblot panel has an inconsistent label. Do not assign synergy or cortical exposure. Add the combination to both lists without a numerical priority.

**Counting events.** [Exploratory calculation](compare366.md) · [PMID 40574972](https://pmc.ncbi.nlm.nih.gov/articles/PMC12199760/), [15598972](https://pubmed.ncbi.nlm.nih.gov/15598972/), [10493112](https://pubmed.ncbi.nlm.nih.gov/10493112/) and [29758221](https://pubmed.ncbi.nlm.nih.gov/29758221/). In separate wild-type and Trpm4-null cohorts the meclofenamate contrast differs more clearly in cumulative time than in event count in the acute window. Actions on other channels preclude using this compound alone to tell a sulfide response through Kv7 from one through Kv2.1 or TRPM4.

A fresh independent strategy reading of a neutral packet puts direct neuronal sulfur exposure ahead of additional channel attribution. The initial-output cost had already been identified. No new experimental evidence was supplied by this reading.

## Next four

1. Does neuronal NAC exposure yield measured reactive sulfur in the same window and compartment as channel responses?
2. Can developmental NMDA receptor context reverse a sulfide effect and is a coherent subunit shift evident in public WWOX models?
3. Is the reported paired result distinguishable from simpler modulation including probenecid, and how should that affect NAC combinations?
4. Which markers predict the late response at fixed input above the information in initial output across the two RNA definitions?
