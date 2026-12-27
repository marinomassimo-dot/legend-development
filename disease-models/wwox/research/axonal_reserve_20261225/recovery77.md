# WOREE | What survives a comparison with the better single component?

2026-12-27T05:16:43Z · Research cycle 77 · Public evidence · No clinical use

Challenge the leading combinations against their own components on biochemical, functional and exposure endpoints. Treat the second response as a distinct outcome.

Lead recalculated concentration-specific increments and the sensitivity of observed median ranks to incomplete follow-up. SCI_CODEX checked the corrected seizure study, Keplero separated adaptation and recovery, Galeno assessed sampling constraints. The main rival to complementarity is that a single component accounts for the benefit.

## A · Separate the early biochemical and late seizure experiments

**The epilepsy study tested different comparators across outcomes.** In rats after status epilepticus the hippocampal thiol measures favoured the pair over individual arms, five animals per group. Spontaneous seizures were about 70 percent lower at five months versus vehicle, nine per group. No comparable separation was apparent at two months. Republished version, Figures 2 and 3. The seizure regimen included a later sulforaphane-only period. There were no long-term single-agent EEG comparisons. Use the corrected article only. Neither attribution of the late seizure benefit to both agents nor a formal interaction follows from the biochemical result. [PMID 31145451](https://pubmed.ncbi.nlm.nih.gov/31145451/) · queried not full read.

**The direction of the apparent increment changes across concentrations.** On the reported control-normalized scale the pair at a fixed 1 to 10 sulforaphane to NAC ratio differed from sulforaphane alone by +11 points at the lower inducer concentration and −18 at the higher. At the higher inducer level, two larger NAC ratios gave −62 and −51. Figures 2A–B. Differences of reported means between panels on the MAP2 scale with induced injury at zero and the inhibitor control at 100. No paired observations or formal interaction. These are not percentages of neurons saved. [Subtractions](cycle77_increment.tsv). The same ratio does not imply the same gain. Separate both absolute concentrations and free parent from ratio. [PMID 34638900](https://pubmed.ncbi.nlm.nih.gov/34638900/) · queried not full read.

## B · Can one component preserve an adaptive decrease?

**Functional adaptation can involve a smaller response during stimulation.** In a mouse glaucoma model, nicotinamide alone preserved a 17.5 percent adaptation of pattern electroretinography to flicker at the endpoint versus zero in controls. Figure 1B. A physiological reduction during flicker differs from recovery after an interval. Higher amplitude throughout need not be better.  [PMID 32605122](https://pubmed.ncbi.nlm.nih.gov/32605122/) · queried not full read.

**Structural protection over individual arms leaves a functional gap.** The mouse glaucoma comparison included individual components for nerve degeneration. The relevant electrophysiological comparison in the main figures concerned pyruvate alone. Supplementary Figure S7 and Figure 1. This is the same study already used for the structural ranking. It cannot supply an incremental functional comparison for the pair.  [PMID 33318177](https://pubmed.ncbi.nlm.nih.gov/33318177/) · queried not full read.

## C · Stress-test the human outcome without individual data

**Completion and location-level estimates constrain the inference.** In adult glaucoma, 21 of 29 assigned to the pair and 11 of 13 controls completed follow-up. Median numbers of improving test locations were 15 and 7. The full-arm medians could lie between observed order statistics 7 and 15 for the pair and 5 and 7 for controls. Trial flow and Results. Those intervals denote positions in sorted completer data, not outcome values. They assume an outcome could be defined for missing participants and impose no mechanism for missingness. No single-component arm. [Calculation](cycle77_medians.tsv). One eye per participant. Pointwise odds in Table 2 do not give a participant response probability. The paper reports different P values in text and Table 2 for this secondary model. [PMID 34792559](https://pubmed.ncbi.nlm.nih.gov/34792559/) · queried not full read.

## D · Which exposure changes the comparison?

**The barrier context affects interpretation of sulforaphane measurements.** In the adult haemorrhage study, CSF levels were often below quantification. The CSF to serum albumin ratio was associated with observed exposure, reported R squared 0.182. Pharmacokinetic results. Repeated samples in injured adults cannot determine the fraction of children with useful exposure. No separate penalty for the same underlying observation.  [PMID 39028412](https://pubmed.ncbi.nlm.nih.gov/39028412/) · queried not full read.

**A selected subgroup can give a misleading impression of typical exposure.** For nicotinamide in an adult study, mean CSF concentration rose from 18 to 57 micromolar when analysis was restricted to the subgroup with elevated CSF nicotinamide. Figure 3C. The subgroup was selected on the response. A late observation cannot identify failure of absorption or simultaneous exposure with creatine or pyruvate.  [PMID 40069789](https://pubmed.ncbi.nlm.nih.gov/40069789/) · queried not full read.

## Reproducibility and next questions

[Code](cycle77.py) takes an output directory. The lower possible rank among observed values subtracts the number of missing outcomes from the randomized median position. The upper rank places missing observations last. No participant-level values are inferred. Next challenge the equal Galeno leaders on joint exposure, compartment, adverse chemistry and demonstrated function. Check whether a delivery distinction survives a change in the comparison assumptions.

## Decision and delivery review

Keep the two mechanism leaders tied on different questions. Do not equate either pair with functional superiority over single components. Preserve the Galeno distinction between separate and joint evidence.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Stable | 1 → 1 | 3 → 3 (B) | Keep B. Barrier context and repeated sampling preclude upgrading central availability. |
| Nicotinamide (NAM) (supplement) + Pyruvate (metabolic substrate) | Stable | 1 → 1 | 9 → 9 (C) | Keep C. Adult visual improvement and late CSF nicotinamide do not establish joint brain exposure. |
| Nicotinamide (NAM) (supplement) + Creatine (supplement) | Stable | 6 → 6 | 1 → 1 (A) | Keep A for separate observations. The selected nicotinamide subgroup cannot represent typical joint exposure. |

[Decisions](cycle77_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.77.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.77.json)
