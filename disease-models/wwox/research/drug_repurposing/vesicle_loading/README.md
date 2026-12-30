# Does an inhibitory terminal run out of GABA in WWOX loss?

30 December 2026 · LL4-VGAT-20261230 · Lavoisier / SCI_CODEX · [Decision and reversals](VL23.md) · [Reproduction](reproduction.md) · [Task record](../../../../../ledger/tasks/sci_codex/LL4-VGAT-20261230.json)

**The public evidence supports weaker inhibitory events in one juvenile mouse preparation. It cannot localize the failure to GABA loading.** The strongest new RNA observation is a lower ratio between the membrane and catalytic sector transcripts of the proton pump in one pooled hippocampal comparison. Other cell classes share the shift. A second, older guide study does not reproduce its magnitude. The strongest functional comparison is a counterexample. Loss of coordinated release can mimic less cargo in the Wwox current display. The response of the target can give the same result.

**Priority.** Recover the distinction between available vesicles, stored GABA and actual discharge before selecting a substrate. Current public WWOX sources examined here lack simultaneous information at that level. L-glutamine has an external precedent for recovery after a train when precursor supply is limited. The [carrier comparison fails an eligibility test](VL19.md) and can no longer support prioritizing it over sodium pyruvate. Pyruvate becomes informative if the energy deficit precedes a demonstrably low gradient. Creatine would test a third question about reserve and recharge. No compound or pair is qualified for this purpose.

[Follow-up on energy availability](../vesicle_reacidification/README.md) · Distinct roles of retrieval, uncoating, pump activation and VGAT.

## Hypothesis layer

Solid arrows mark observed contrasts in the labelled model, not proven mediation. Dashed arrows with a question mark are removable hypotheses. The assay in one tissue cannot complete an arrow in another.

```mermaid
flowchart TD
  W["Neuronal Wwox loss"] -->|juvenile cortex| S["Smaller spontaneous inhibitory events"]
  W -->|P17 hippocampal pools| R["Lower V0/V1 RNA ratio"]
  R -. "?" .-> P["Available pump on recycled vesicles"]
  U["Coat removal"] -. "?" .-> P
  E["Local ATP and recharge"] -. "?" .-> U
  E -. "?" .-> H["Proton gradient and voltage"]
  P -. "?" .-> H
  T["GAD65, GAD67 and substrate uptake"] -. "?" .-> G["Cytosolic GABA"]
  H -. "?" .-> V["VGAT-mediated loading"]
  G -. "?" .-> V
  V -. "?" .-> C["Stored amount per available vesicle"]
  C -. "?" .-> D["GABA discharged per fusion"]
  F["Fraction expelled"] -. "?" .-> D
  D -. "?" .-> S
  A["Spike arrival, fusion count and timing"] -. "?" .-> S
  B["Target receptor response under imposed chloride"] -. "?" .-> S
  D -. "?" .-> I["Effective inhibition on return"]
  N["Native chloride, pH, clearance and timing"] -. "?" .-> I
```

[Previous response analysis](../inhibition_return/README.md) · [Public evidence programme](../../protection_activation_recovery/README.md) · [Initial design and post hoc extensions](design.md) · [Pharmacological comparisons](comparators.md) · [Current choice](VL23.md)

## Local cycle register

Every row is a completed four-question exploration with a scientific decision, residual limit and local release status. A held rank has no numerical priority inferred here. Section numbers refer to local work in this window. These are not additional independently numbered rounds of the parallel research programme.

| Cycle | Four results in question order | Consequence and remaining uncertainty | Release |
|---|---|---|---|
| [VL1](VL1.md) | Lower transporter relative to Gad2 in tissue. Mixed PV and SST. Energy panels diverge. Smaller cortical currents. | Test selection and other mechanisms before assigning VGAT loss. | Local |
| [VL2](VL2.md) | Direct Slc32a1 control works. Cohorts differ. Secondary classifier fails. One pump gene changes the sign. | Keep direct contrasts only. No causal classification. | Local |
| [VL3](VL3.md) | c subunit depends on context. Matched neighbors attenuate VGAT shift. Cell groups differ. Other functions possible. | Shift to the recorded phenotype. Protein unknown. | Local |
| [VL4](VL4.md) | Two image resolutions agree. Peak and area decrease. Pure event removal strained. Detection is conditional. | Test response scaling and partial release. No raw current series. | Local |
| [VL5](VL5.md) | Adaptive detector matters. Fewer contributions mimic lower cargo. Target gain is confounded. Empty fusions may escape detection. | Keep the three mechanisms. No identification by curve fit. | Local |
| [VL6](VL6.md) | Size affects labeling. Extra release can compensate. The detected distribution matters. Cost per output can rise. | Separate storage from discharge. External preparation only. | Local |
| [VL7](VL7.md) | Nuclear V0/V1 lower. P47T estimates near one. Chloride studies disagree. No drug-specific evidence. | Check sector composition and carrier availability. | Local |
| [VL8](VL8.md) | c″ coding signal lower. Human multiplicity weakens specificity. Later guides disagree. Assembly is unobserved. | Keep subunit as a question only. | Local |
| [VL9](VL9.md) | Transcript ambiguity matters. Reference omission tested. Assembly markers diverge. Another sensory model separates steps. | Check recycling and pump placement. | Local |
| [VL10](VL10.md) | Wdr7 and Vma21 stand out. Wdr7 more stable. Context changes. EN6 evidence lysosomal. | Keep Wdr7 for explanation, no drug promotion. | Local |
| [VL11](VL11.md) | External slow uptake. Conditional ceiling. Fast return exceeds it. Clearance affects next response. | A slow component alone is insufficient in the comparator. | Local |
| [VL12](VL12.md) | Short pulses differ. Delays held out. Alternative estimates change support. Pool and cargo can trade places. | No uniquely identified rate. | Local |
| [VL13](VL13.md) | Within-pair gains. Simpler model close. Estimator reversal. Uptake offers another route. | Test inward transport and clearance separately. | Local |
| [VL14](VL14.md) | Slc6a1 depends on comparison. 4-PBA can alter uptake elsewhere. Functional sign varies. Exposure gap. | Do not privilege a chaperone. | Local |
| [VL15](VL15.md) | Dispersion alone insufficient in selected grid. Extra release can mask cargo loss. Alignment matters. PKM total misleads. | Measure independent fusion and local ATP. | Local |
| [VL16](VL16.md) | More stained sites need not improve filling. Bin1 isoforms shift. Inhibitory selections disagree with bulk. Late IPSCs can fall. | SV2 drugs are release comparators. | Local |
| [VL17](VL17.md) | Carrier shift survives reweighting. Individual omission insufficient to erase it. Conversion differs. Excitation can recover too. | Provisional substrate contrast with an excitation guard. | Local |
| [VL18](VL18.md) | Uptake can compensate. Terminal location matters. Joint detection mixed. Riluzole acts at multiple steps. | No perisomatic-specific inference. | Local |
| [VL19](VL19.md) | Glial exclusions flip carrier order. Lineage support sparse. Sector direction survives. Later controls differ. | Withdraw carrier-only ordering. | Local |
| [VL20](VL20.md) | Equalized features. All paired omissions retain P17 sign. Other lineages share it. Dye recovery despite pump block. | Separate coating from pumping and fusion. | Local |
| [VL21](VL21.md) | Coat ratio low. Synaptic denominator weakens it. Later PV near reference for auxilin. Recovery delayed in another deletion. | Keep recycling as a rival, no specific loss established. | Local |
| [VL22](VL22.md) | Transport loss affects firing elsewhere. PCr is a distinct exposure. Creatine carrier sparse. Recharge unknown. | Require incremental benefit after a measured residual deficit. | Local |
| [VL23](VL23.md) | Bound on partial discharge. Cost separates. Candidate reversal criteria. Registry editions reconciled. | No new qualification. Next questions remain inactive. | Local |

## Audit boundary

All major source groups are listed in [reproduction](reproduction.md). The same public studies recur in different analyses. Curves, simulations, marker gates and guide cohorts do not multiply the independent units. Literature checks are targeted. No new full-paper certification, individual clinical record, clinical recommendation, treatment schedule or public release. The evidence records link to the earlier return analysis through the Atlas. [Single decisions](review_single.tsv) and [combination decisions](review_pairs.tsv) record zero adjustments attributable to this work.
