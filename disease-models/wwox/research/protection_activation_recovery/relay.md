# Cycle 123 · Input discrimination and thalamic channel availability

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Preserve the ability to distinguish task-relevant stimuli alongside the duration of a response. Existing channels can be recruited at a different voltage without a large RNA change. The strongest unexpected RNA signal here comes from sparse Cacna1h detection. Check its cellular source and background before giving it mechanistic weight.

## 1 · Does the published treatment contrast survive at the level of animals?

**Experts.** [Heimburg et al.](https://www.nature.com/articles/s41467-026-76581-6), PMID 42581298, [source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC13463074.1/41467_2026_76581_MOESM9_ESM.xlsx) Figure 6f, rows 5–8, 11–14 and 17–20. Average four sessions per condition within each of six mice before comparing discrimination d′. Z944, an experimental T-type blocker, gave 2.025 versus 3.210 with vehicle, lower for all six. Average difference −1.186, leaving one mouse out −1.338 to −1.016. Two of 64 within-animal condition sign flips are as extreme under exchangeability. The pre-intervention reference matters. Vehicle performance exceeded pre-intervention performance in all six and the intervention fell below pre-intervention performance in five of six. Natural learning, carryover and order remain plausible modifiers.

**Audit.** Figure 6d rows 17–18 give 758 median trials to criterion with CaV3.1 knockdown and 533 with scrambled control, five animals each. The Results and [cycle 122](alignment.md) quote 723 versus 533. The 723 value does not appear among the five supplied knockdown values. Keep both versions pending clarification. The direction agrees in 23 of 25 cross-arm comparisons. Figure 6g rows 16–17 agree with the text at 617 versus 413.5, four per arm. All 16 pairwise contrasts favor faster learning on vehicle. Pairs share animals. The complete reallocations in [learning.tsv](learning.tsv) use absolute median differences, a distinct statistic from the paper's rank test.

## 2 · What do bursts predict?

**Rules.** Figures 1–3 and decoding methods of PMID 42581298. Reversing stimulus contingencies reversed burst preference for familiar inputs. Reward expectation and preparation to lick remain competitors because the decoder classified aperture and actions covaried with the rule. Compare errors with correct trials at the same aperture, prior reward and movement, then examine transfer to novel cues with the same rule. Isolated sensory detection, maintaining a state and rule learning are different outputs.

## 3 · Is a specific channel loss visible in the Wwox comparison?

**Relay.** [Public mosaic screen](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), PMID 42039528. Same 278 thalamic glutamatergic guide profiles as [cycle 112](within.md). Cacna1g was detected in 277. Its guide to combined control mean was 0.976. Hcn2 was 1.064, Hcn4 0.927. The planned Cacna1g/Hcn2 fold was 0.918, range 0.907–0.921 across depth and guide controls. Changing Hcn2 to Hcn4 gives 1.053. Wwox itself measured 0.855. These data do not establish channel failure, current density or protein depletion in a particular relay nucleus.

**Sparse.** Cacna1h was 1.450 versus combined controls, 1.413 and 1.490 versus each arm, yet only 30 guide nuclei were positive. Cacna1i was 1.131 with 59 positive. Six potassium channel contrasts lay between 0.954 and 1.033. Whole thalamic glutamatergic profiles are broader than VPM. Check which profiles carry this signal, detection versus abundance, technical background and empirical dispersion before pursuing it.

**Voltage.** [PMID 38670100](https://pmc.ncbi.nlm.nih.gov/articles/PMC11149412/) Figures 3–4 and S7, Shank3 model. Reduced Ih coexisted with no detected T-current density difference. Correcting HCN2 changed membrane and burst properties. [PMID 36538279](https://pmc.ncbi.nlm.nih.gov/articles/PMC10169982/) Figure 8E–F, a nerve injury model, gives a separate reason for caution. Following VPL Hcn2 reduction, optically evoked cortical spike probability changed from 0.45 to 0.21. Terminal stimulation bypasses somatic recruitment. Test rebound at native and equalized voltages, then downstream delivery, separately.

## 4 · Does the pair restore specific behavior?

**Behavior.** [PMID 22081291](https://pubmed.ncbi.nlm.nih.gov/22081291/) and [author manuscript](https://lume.ufrgs.br/bitstream/10183/179175/1/001067809.pdf#page=35), discussion and figure legends. Creatine and pyruvate together attenuated increased exploration under tryptophan challenge. A time course is described. An explicit group by interval comparison at similar initial movement and component-only arms were not verified. [PMID 22101931](https://pubmed.ncbi.nlm.nih.gov/22101931/) examined separate substances with different routes under phenylalanine challenge. This does not fill the factorial gap. No promotion in either ranking.

**Replay.** [Plan](relay_plan.md). Run [burst.py](burst.py) with a public cache and existing output directory to reproduce [expert.tsv](expert.tsv) and [learning.tsv](learning.tsv) from the workbook with digest embedded. Run [relay.py](relay.py) with the cycle 120 CACHE and OUTPUT for [relay.tsv](relay.tsv) and [additional features](relay.sha256). Analyses of published data with known aggregate direction.

**Next four questions.** Is the sparse marker supported beyond its detection rate? Do sites and cell classes line up with the proposed mechanism? Does the late thalamic effect survive a change in neuronal inclusion? How close is pharmacological suppression to the threshold for disrupting useful behavior?
