# Cycle 146 · Near restoration of a glutathione pool leaves the reset question open

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Keep NAC plus sulforaphane tied for the first mechanistic comparison. The rat result warrants separating glutathione supply from redox recycling. The functional target is an appropriate response to a changed input and recovery on return to the original input. Requiring maximal amplitude throughout could penalize healthy adaptation.

## 1 · Does the response return?

**Return.** [PMID 31804570](https://www.nature.com/articles/s41598-019-54930-4), Figures 3–4. In young anesthetized mice four blocks of 6.25 minutes changed flicker from 101 to 11 Hz, sustained 11 Hz and returned to 101 Hz. In B6 mice recovery began within the sustained block. In D2 mice the response dropped more and did not fully recover. Constant-frequency controls also drifted, about 1.3 µV per recording. This is a physiological comparator without a treatment contrast. The [nicotinamide study](severity.md) does not give a comparative time constant of recovery.

## 2 · Adaptation or reduced responsiveness?

**Novelty.** [PMID 29247159](https://pmc.ncbi.nlm.nih.gov/articles/PMC5732270/), Figures 1 and 7, Table 2. In awake mice the lemniscal inferior colliculus showed repetition suppression 0.366 and a negative deviant-to-cascade index −0.128. Nonlemniscal auditory cortex showed 0.255 and +0.322. Different neural responses can therefore produce superficially similar declines. These are multiunit signals without a behavioral demonstration.

**Probe.** In a preclinical comparison, assess the same input as frequent, rare and equally rare but predictable, with balanced stimulus identity, preceding transition, baseline state and delivered work. Include an unchanged sequence to measure drift, and returns at different intervals. A preserved novel response with selective attenuation of familiar input supports adaptation. Reduced response to all probes suggests a broader limitation. Neither pattern alone localizes a metabolic cause.

## 3 · Can recycling alone explain the biochemical gain?

**Inventory.** [PMID 31145451](https://pmc.ncbi.nlm.nih.gov/articles/PMC6598637/), Figure 2A in the 2019 replacement, five rats per group. See [the editorial notice](https://academic.oup.com/brain/article/142/7/e38/5506574). Reuse [previous approximate readings](../axonal_reserve_20261225/timing.md) only. GSH plus twice GSSG gives about 28.16 nmol glutathione equivalents per mg protein in sham, 8.76 after injury, 21.88 with NAC, 18.56 with SFN and 27.70 under the joint schedule. A simple redistribution between these two measured pools conserves this sum. The increase needs a change in net supply, retention, loss, sampling or composition. It does not by itself establish increased synthesis.

**Residual.** [Derived contrasts](pool_contrast.tsv). The approximate fraction in disulfide, twice GSSG divided by total equivalents, is 0.57% in sham and 1.08% in the joint arm. The apparent difference has no inferential test here. The reconstructed log improvement in GSSG/GSH over SFN is about 49% attributable arithmetically to the larger reduced pool. Perturbing the reads by ±0.5 for GSH and ±0.01 for GSSG gives 41–59%. These arbitrary reading sensitivities are not confidence limits. Ratios of displayed means may differ from means of individual ratios. Measure new synthesis and recovery of reducing capacity separately.

## 4 · Is the schedule transferable?

**Schedule.** NAC overlapped the first week of a two-week SFN schedule in the rat comparison, with staggered initiation. The end of treatment may not align the single arms in time. Figure 3 follows the combination schedule versus vehicle, without both single arms. [PMID 20541518](https://pmc.ncbi.nlm.nih.gov/articles/PMC2992988/), Figure 2A, high excess NAC reduced SFN-associated radiolabel uptake in a non-neural system. This limits extrapolation about timing. The relevant free concentrations remain unresolved. No clinical schedule is inferred.

**Replay.** Run `python3 -B PATH/pool_contrast.py OUTPUT`. The table reproduced byte for byte from the rounded readings. It is an arithmetic audit of the published experiment. No new animal observations.

**Next four questions.** Which components of synthesis and recycling differ in the same Wwox populations? Is GSR or NADPH regeneration the stronger candidate? Does the answer change after jointly examining precursor and energy markers? Which comparison should take priority when function recovers incompletely?
