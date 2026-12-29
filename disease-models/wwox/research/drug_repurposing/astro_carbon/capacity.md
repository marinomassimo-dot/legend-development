# A carbon balance test for astrocyte support

**Scope.** These are counterfactual capacity calculations with an optional fuel. The optimization can leave the added fuel unused. It identifies impossible combinations and conditions worth measuring. It cannot infer toxicity, uptake, seizure effects or the probability of a response. These are counts of designed mathematical scenarios, never biological samples. Nothing about the relative prevalence of scenarios is fitted to RNA. For assumed units, scope of alternative pathways and changes after initial estimates see the [design notes](model.md), [reaction list](network.py) and [time coupling](repeat.py).

## Why an ATP response can be misleading

Use one recovered glutamate as the reference load. With steady intermediate pools and within this network, the excess glutamine exported above glutamate recovered, plus other withdrawals, must equal

    PC flux + completed propionyl flux + imported cycle skeletons − malic enzyme loss.

Imported cycle skeletons count one per malate, citrate or 2-oxoglutarate used in this network. Carbon can leave as CO₂. A net skeleton is a replenished catalytic intermediate, not a count of individual labeled atoms. Acetyl-CoA can drive oxidation and deliver label to a product without replacing the lost intermediate. Alanine that supplies pyruvate can support PC only if PC still works. This identity follows from the modeled reactions and is checked numerically. It could fail biologically if another source or sink is active. The model omits other amino acid routes, changing stores of cycle intermediates, spatial limits, blood supply, actual transport kinetics and regulatory effects.

Under closed PC with a 0.20 withdrawal and work floor 8, minimum carbon entries are 1.4 for C7, 0.8 malate, 1.0 2-oxoglutarate and 1.2 citrate. Neither C8 nor alanine can meet that steady output alone. Under residual MPC capacity 0.25 with PC preserved, maximal residual work is 8.225 with C8 versus 7.55 with C7 in the reference calculation. Allowing an endogenous alanine shuttle raises the C7 value to 19.12. The shuttle is a permissive assumption about intercompartmental access, not an observed rescue. [Static results](envelope.tsv).

Changing the extra export requirement changes which substrate can meet work 8. At residual MPC 0.25 the following counts use matched corners of 13 binary factors, 8,192 per row. The three rows share the same background grid. [Small](stress_11.tsv) · [medium](stress_12.tsv) · [large](stress_13.tsv).

| Extra export | C7 | C8 |
|---:|---:|---:|
| 0.10 | 3,968 | 5,376 |
| 0.20 | 1,972 | 2,576 |
| 0.30 | 1,460 | 432 |

## Can the second active interval be followed by full recovery?

Impose a glutamate load of 1, 0.25, 1 and 0.25. Require work of at least 8 in each active and 2 in each quieter interval. Beyond replacement, each active interval requires 0.15 extra glutamine released and 0.05 glutamate committed to glutathione. Full recovery means no final glutamine or ATP debt or residual sodium excess. This requirement concerns glia. There is no simulated neuronal firing. Each table row contains the same 2,048 corners of 11 binary assumptions applied to different capacities. Entries count feasible settings **including** the background successes. Other fuels are absent when testing each column.

| Fixed condition | Background | C7 | C8 | Alanine | Malate | Citrate | 2-oxoglutarate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Reference | 1,024 | 1,600 | 1,920 | 2,048 | 1,236 | 1,136 | 1,136 |
| Residual MPC 0.25 | 128 | 1,208 | 1,816 | 2,048 | 502 | 296 | 296 |
| No MPC | 128 | 856 | 240 | 1,488 | 298 | 228 | 232 |
| Residual PC 0.05 | 0 | 1,600 | 0 | 0 | 980 | 752 | 752 |
| No PC | 0 | 1,600 | 0 | 0 | 724 | 496 | 368 |
| PC 0.05 and PCC 0.025 | 0 | 0 | 0 | 0 | 980 | 752 | 752 |

**False early success.** With PC at 0.05, 928 C8 and 1,936 alanine settings meet both active intervals if the last interval can leave debts. None do after repayment. At this PC ceiling, production at most 4 × 0.05 cannot meet 2 × 0.20 net withdrawal. Letting both carboxylases contribute at 0.05 and 0.025 reaches just 0.30. This is a mass balance consequence of the assumed workload. With pure cycling and no additional drain C8 instead supports 1,984 settings and C7 supports 1,536. With only the glutathione drain and redox cost, C8 supports 1,920. [With extra demand](repeat_extra.tsv) · [pure cycling](repeat_pure_cycle.tsv) · [thiol only](repeat_cycle_thiol.tsv) · [without thiol cost](repeat_extra_no_thiol.tsv).

**When C7 fails.** When the completed propionyl branch ceiling drops from 0.25 to 0.025 after the first recovery at low PC, C7 feasibility falls from 1,600 to zero. Allowing up to 0.25 glutamine above initial stores before the next bout restores 896. Transient loading can mask declining enzyme capacity. A C5 ketone surrogate supports 1,536 at standard settings but zero with both carboxylases restricted. The model does not resolve systemic parent and ketone exposure. [Delivery controls](delivery.tsv).

**When alanine fails.** In residual MPC settings, cutting entry to one quarter reduces the 2,048 successes to 608. Capping matrix transamination at 0.05 leaves none, including the 128 baseline settings which also had access to endogenous transamination. A result from alanine alone cannot establish or exclude an MPC defect.

## Which observation identifies a bottleneck?

A selective C7 result against background and C8 arises in 1,600 low-PC settings **and** in 656 settings with complete MPC loss. Even the patterns with added alanine under low PC can occur when MPC is absent. In contrast, the three-fuel pattern plus background separates isolated partial MPC limitation from low PC in the original binary grid. This diagnostic implication is conditional on access and on the set of possible defects. [Patterns](patterns.tsv) · [overlap by probe](identification.tsv).

- **Propionyl completion.** The lower bound on the four-interval common capacity is 0.05 with low PC and 0.10 with PC absent. Among 1,600 feasible low-PC C7 settings the median minimum is 0.125 and the maximum is 0.1682. Stores, interval constraints and energy demand matter beyond stoichiometry. [Thresholds](threshold_mut.tsv).
- **Sharing biotin-dependent capacity.** If PC and PCC ceilings scale together from 2/3 and 0.5, the theoretical minimum common scale is 0.10 / (2/3 + 0.5) = 0.0857 with C7 and 0.15 with C8. The inequality alone leaves out energy use. Of 1,600 matched feasible pairs at reference MPC, C7 needs less common capacity in 1,280, C8 in 320. A further 320 succeed only with C8. At MPC 0.25 those three counts are 656, 552 and 608. No common scale was inferred from biotin levels. [Paired thresholds](pairs_both.tsv).
- **Alternative entry.** In 976 jointly feasible low-PC corners malate needs less delivered carbon in 816 and C7 in 160. Four more support malate alone and 624 C7 alone. Among the two sets of 1,024 corners with low or high dicarboxylate exchange capacity, malate succeeds in 256 vs 724. The corresponding sodium clearance comparison gives 480 vs 500. These are responses to chosen ranges. The mitochondrial exchange step is lumped, without a measured counterion gradient. Only 2 and 1 Slc25a10 UMIs in the original astrocyte selection preclude a dependable WWOX estimate. [Paired carbon](pairs_carbon.tsv) · [delivery](delivery.tsv) · [nuclear support](matched.tsv).

## Workload and timing challenges

In [rat somatosensory cortex, Fig. 5 and Results referencing Supplementary Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4853840/), the modeled change in transmitter cycling was +0.067 ± 0.031 versus +0.005 ± 0.012 µmol/g/min for PC (8 rest, 7 stimulation). The small slope is uncertain. [An independent awake rat model, Fig. 5 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC9274856/) estimated a 12–14% PC contribution relative to glutamine synthesis. These are transfer checks on demand scale. Neither experiment measures net withdrawal in WWOX.

Reallocating 0.15 new glutamine between active and quiet to 0.078 and 0.072, with the same active 0.05 glutathione drain, changes low-PC C7 feasibility from 1,600 to 1,504, compared with 512 and 528 if all transient storage is removed. Under either split C8 remains impossible. Removing net demand matters more than this timing change. [Timing](timing.tsv).

In a second model, replacing 20% of glutamate uptake with GABA uptake at constant total capture retains 1,600 C7 successes at low PC. Adding that GABA load while also requiring the corresponding extra glutamine output leaves 592. These are different workloads. GABA can supply succinate but its transamination needs 2-oxoglutarate. The model includes aldehyde oxidation, checks the [sodium cost](https://pubmed.ncbi.nlm.nih.gov/25824654/) and assumes available cofactors. It omits receptor effects and spatial coupling. [Alternative GABA loads](capture.tsv).

## Are the results artifacts of choosing extreme corners?

A scrambled low-discrepancy design spans 4,096 continuous settings for each scenario. Work, glucose, storage, timing, delivered carbon and enzyme capacities now vary as well. This is a different sensitivity domain. Counts cannot be compared as if only the sampling scheme changed.

| Scenario centered on | Background | C7 | C8 | Alanine | Malate | Citrate | 2-oxoglutarate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Reference | 3,030 | 3,663 | 3,731 | 3,668 | 3,468 | 3,501 | 3,490 |
| Residual MPC | 766 | 2,898 | 3,187 | 2,061 | 1,690 | 1,919 | 1,648 |
| Low PC | 0 | 2,762 | 0 | 0 | 3,147 | 3,060 | 3,078 |
| Low PC and PCC | 0 | 151 | 0 | 0 | 3,147 | 3,060 | 3,078 |
| Low PC and MPC | 0 | 2,287 | 0 | 0 | 1,570 | 1,713 | 1,462 |

C7 supported the target when C8 did not in **0** reference and **2** residual MPC settings at equal availability. Restricting C8 availability to a quarter raised these counts to **290** and **1,154**. This can imitate a specific C7 effect. Verify carbon actually delivered and oxidized before interpreting a head-to-head result. A recovery in both arms is also informative if PC remains active. [Continuous challenge](continuum.tsv).

## Does import masquerade as restoration?

[HEK293T tracer study, Figs. 2D and 4A–B](https://pmc.ncbi.nlm.nih.gov/articles/PMC12020922/) provides a rival. With either heptanoate or octanoate, glutamine-derived aspartate accumulated and fractional turnover of glutamine-derived oxidative intermediates decreased. The 3-hour glutamine experiment and the 8-hour pool comparison measure different things. These cells use extracellular glutamine extensively. Direction of transport in WWOX glia is unknown.

Allow up to 0.25 units of glutamine entry per interval into the modeled glial pool at a cost of one sodium ion per unit. Allow hydrolysis to glutamate and ammonium. Minimize total import. With low PC, C8 sustains the **gross** secretion schedule in 1,984 settings instead of zero. Of those settings, 1,920 still have positive net extra release above glutamate replacement, but below the full 0.30 target. In 64 even the least possible import consumes the extra contribution and more. The median requirement among these 1,984 is 0.25 units imported against 0.30 extra exported. The background alone now succeeds under the gross definition in 1,536. C7 rises from 1,600 to 1,664. When every imported molecule must also be replaced, C7 returns to 1,600 and C8 to zero. This does not exclude useful partial support. [Gross versus net](reentry.tsv).

A minimum discriminating observation is the **change in absolute net glutamine supply after both bouts**, with uptake, starting stores, de novo contribution and the extracellular compartment reconciled. A larger labeled fraction without a larger net contribution is inadequate. A change in the fate of pre-existing glutamine may be a genuine metabolic effect of a different kind.

## ATP delivery and oxidation as separate constraints

The baseline ATP balance is shared. In a separate challenge, charge matrix ATP for PC, PCC and fatty acid activation, keep glycolysis, glutathione synthesis, glutamine synthesis, sodium pumping, general work and adjustable short-term ATP stocks outside the matrix. Require the matrix to cover its costs without borrowing from cytosol. Minimize the maximum net ATP export per interval. This tests where ATP must be available, with no explicit kinetic or membrane-potential model. It is not a measurement of ANT1, mitochondrial ATP concentrations or the rate of ATP synthesis.

With residual PC 0.05, C7 requires an ATP transfer ceiling of at least 6.45 among feasible settings. The median requirement is 6.69 and the largest 7.11. At a ceiling of 7, 1,536 of 2,048 meet the task, versus 1,408 if fatty acid activation is paid in cytosol. Independently imposing 0.5 extra matrix demand per interval leaves 1,408 even without an export ceiling. Equal counts under different causes are not diagnostic. In partial MPC limitation, at a ceiling of 7, C7 meets the task in 1,088 settings, C8 in 1,816 and alanine in 1,680. [Compartment thresholds](energy.tsv).

The independent flavin-transfer check assigns two fatty acid oxidation electron pairs to C7 and three to C8. The common respiratory ceiling is retained. With partial MPC and an added ETF ceiling of 0.1, the 1,208 C7 and 1,816 C8 successes shrink to 176 and 128, the latter identical in count to background. The low-PC C7 count falls from 1,600 to 448. The modeled C5 ketone avoids the two C7 oxidation cycles, but still requires matrix use and propionyl completion. A C5 advantage under this assumption would not establish a riboflavin requirement. Etfb has zero detected UMIs in the original selection. Etfa and Etfdh have 25 → 23 and 11 → 16, respectively. Neither zero nor a higher point estimate reports catalytic availability. [Capture limits](matched.tsv).

## The original three-way question revisited

[Biotin-restricted primary rat astrocytes](https://pubmed.ncbi.nlm.nih.gov/1520405/) retained 15% of control mitochondrial carboxylase activity with growth and glutamine synthetase activity preserved. [Another panel of cultured cells](https://pubmed.ncbi.nlm.nih.gov/12214565/) reported a 12–28% range for primary astrocytes and a glial line. These percentages refer to induced deficiency outside WWOX. They motivate a challenge to the assumed ceilings, without estimating the WWOX state. In particular, [biotin uptake in restricted cultures](https://pubmed.ncbi.nlm.nih.gov/1548480/) could increase, and [rat cortex in vivo](https://pubmed.ncbi.nlm.nih.gov/27264091/) could preserve holocarboxylases despite dietary deficiency.

Compare 512 backgrounds with initial respiratory cap 4, coupling 0.7 and MPC 0.25. For the scale challenge set PC and PCC to the same fraction of their respective reference ceilings. Restore only PC and PCC together, only MPC, or only respiratory cap and coupling. Numbers below include the settings already feasible at baseline. All scenarios require the same work, new output and repayment.

| Shared scale | Fuel | Start | PC + PCC restored | MPC restored | Energetics restored | All three restored |
|---|---|---:|---:|---:|---:|---:|
| 12% | C7 | 16 | 152 | 128 | 16 | 448 |
| 15% | C7 | 32 | 152 | 256 | 80 | 448 |
| 28% | C7 | 152 | 152 | 320 | 296 | 448 |
| 15% | Background | 16 | 32 | 128 | 16 | 256 |
| 15% | C8 | 16 | 280 | 128 | 256 | 512 |
| 15% | Alanine | 176 | 512 | 320 | 512 | 512 |
| 15% | Malate | 98 | 98 | 228 | 144 | 320 |

The C7 response does **not** make this a test of PC alone. At the 15% setting restoring PC alone leaves 32. Restoring PCC alone reaches 152. Of 512 settings, 32 already pass, 288 gain sufficient capacity from at least one single change, 128 need a pair and 64 fail even with all three changes. The single change can be unique to a particular setting. Of those 288, 64 respond only to releasing both carboxylase ceilings among the three single interventions, 144 only to releasing MPC, and none only to increasing energy capacity. At 28%, 64 instead respond uniquely to energetic relief. This challenges assigning priority to one cause from the first numbers alone. [Matched changes](relief.tsv) · [PC vs PCC](separate.tsv) · [background controls](anchor.tsv).

**Boundary artifact.** In this model, 15% is also exactly the common threshold at which PC alone could fill 0.40 units of net demand over four intervals, because 4 × 0.15 × (2/3) = 0.40. The coincidence with the external study has no biological meaning. Moving from 14.99% to 15.00% at restricted MPC and low energetic capacity changes alanine feasibility from 0 to 176. At the same 15% but with 0.10, 0.15 or 0.20 extra glutamine per active interval, alanine meets the goal in 312, 176 or zero settings. The corresponding C7 counts are 32, 32 and 16. The scale challenge makes the measurement of actual **net withdrawals, PC and PCC separately** more important. No conversion to a biotin concentration is valid. [Boundary audit](boundary.tsv).
