# IR2 · A contrast against a simple PV release defect

**Decision.** Challenge the one-step explanation that cell-autonomous Wwox loss makes PV cells deficient in the fast-release machinery at every stage. Keep testing a functional bottleneck under repeated demand. No drug gain is identified by the following RNA pattern.

## 1. Independent model, limited scope

The postnatal mosaic [Shi et al. preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [UCSC whole-brain perturbation browser](https://cells.ucsc.edu/?ds=whole-brain-perturb) and [mouse table](https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx) allow a distinct comparison. This is a new analysis of the same public screen as the [previous mosaic review](../../axonal_reserve_20261225/README.md). Target assignment does not verify protein loss. Cells that survived, were recovered and could be classified may systematically differ from the missing cells. Intact neighbors may compensate. Neither the age nor the perturbation reproduces juvenile congenital loss.

[Working forecast](IR2-design.md) · [matched estimates](mosaic.tsv) · [other perturbations](background.tsv) · [selection challenge](multiplicity.tsv). Within the isocortex GABA population assigned to the PV subclass, 98 of 99 Wwox-labelled profiles have joint support across 45 mouse sources and eight litters with five depth bins. Each group's stratum weight is the smallest of the three arm counts. References are non-targeting and safe-targeting assignments, respectively. Matching includes mouse, batch, annotated group and subclass. Assignment ratios refer to matched mean CPM. Litter omission keeps bins fixed. The two references reuse the target arm.

Wwox is 0.763 and 0.763 with 123 target-arm counts. The sodium module is 1.013 and 0.998, Kv3 1.011 and 1.007, and an axon panel 1.024 and 1.024. These data limit transfer of the bulk decreases to surviving postnatal PV profiles. The browser has no exact Bsn or Sptbn4 row in its index. The active-zone and axon panels here omit these respective genes and are labeled active3 and axon3.

## 2. A competing observation

Syt2 is 1.084 and 1.049, the broader release panel 1.052 and 1.043, and the general presynaptic panel 1.018 and 1.021. Modest increases do not show compensation or restored function. Syt2 crosses unity when omitting one litter across control choices. These data give no reason to infer depleted SYT2 from bulk alone.

A post hoc pattern seems to favor a question about using imported fuel. Ckmt1 is 0.895 and 0.891, Mpc2 0.906 and 0.891, Slc6a8 1.055 and 1.069, Mpc1 0.993 and 0.970. Across the two controls and single-litter omissions, the first two ratios remain below one. This does not show two limits in the same neuron. In juvenile synapsin-deletion cortex the corresponding [tissue](bulk.tsv) values are 0.983, 0.737, 0.580 and 1.299. A transport-sparing signature cannot be assumed across models. Human CKMT1 paralogs are left unresolved.

**Selection changes the decision.** Only 7 of 985 other perturbations with comparable matched support have both Ckmt1 and Mpc2 ratios at or below these two estimates against the mean control. But this pair was noticed after inspection. Convert each of 17 non-Wwox readouts to its ascending rank in this comparison. The less extreme partner ranks 84th of 986. Eleven of 985 have both specified readouts in that range and **367 of 985** have any two there, increasing to 530 when the eight ratios are also eligible. The raw joint count varies from 25/992 without depth bins to 2/1003 at ten bins. This comparison uses each perturbation's own supported cells and common reference pools. It is not a permutation p value. The search across genes, cell classes and matching schemes was larger. Treat the pair as a candidate falsification test, without a specificity claim.

## 3. Target gradients

Cortical excitatory profiles show Slc12a5 0.968 and 0.995 alongside Wwox 0.965 and 0.983 (406 overlap weight). The absence of a large transporter effect is weak counterevidence when target engagement itself is uncertain. In hippocampal excitatory profiles at weight 100 the estimates are 0.921 and 0.949 alongside Wwox 0.794 and 0.727. Transport function, subcellular placement, potassium gradients and GABA reversal remain unmeasured.

## 4. A1 and potassium

The [earlier regional objection](../../protection_activation_recovery/opposed.md) survives. Hippocampal excitatory Adora1 is 1.172 and 1.145 while summed Kcnj3 and Kcnj6 are 0.999 and 1.030. In the juvenile deletion hippocampal pools the [excitatory comparison](pools.tsv) gives Adora1 0.429 in permissive subtype matching and 0.243 under stricter exclusion. These are different models. Neither the direction nor the site of an adenosine effect follows. Receptor-mediated changes in presynaptic release and postsynaptic conductance could co-occur.

## Pulse audit and next questions

[Reconstruction](reproduce.tsv) reproduces the eligible first and four-pulse summaries of the small release to six decimals, including all 255 and 252 PV-to-excitatory pair/interval records respectively. Pulse numbers in the medium SQLite table are zero based. Distinct physical gaps (e.g. 252 and 253 ms) can have the same nominal label. Check both as a multiset before pooling to one pair per interval. Requiring exactly one detected somatic spike on all twelve pulses and at least three complete sweeps per pair retains 256 sweeps from 47 connections across 27 specimen prefixes at 250 ms. Median first-minus-train contrast by prefix is −0.180, negative in 23 of 27. Substituting plain amplitude fits gives −0.212 in the median and 18 negative prefixes. Applying the same calculation to baseline fits gives +0.006 and 13 negative prefixes. [Details](common.tsv). Reuse of the same sweep and the first pulse in both metrics means they are dependent. Two amplitude estimators are not two replications.

Hold both ranking orders. This is a more selective comparison of recovery windows and a counterexample to a universal RNA deficit, not a combination study. [Next design](IR3-design.md).

1. Does a first-return deficit survive stable somatic slope and peak?
2. Do later pulses regain absolute response or start from an already depressed reference?
3. Can the voltage conclusion reverse when the outcome is spike prevention at the same reversal?
4. Which constituent adds useful late inhibition when transmitter and energy supply are distinguished?
