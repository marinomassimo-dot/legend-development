# Cycle 116 · Late responses can rise when adaptation weakens

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** A larger late response could reflect loss of adaptive inhibition. Preserve timing, discrimination and erroneous responses alongside amplitude. A cortical SST transcript contrast deserves independent checking, alongside the PV question. It does not select a compound.

## 1 · Does the SST contrast survive challenges?

**Panel.** [Analysis note](sst_plan.md), [output](sst.tsv), same [public screen](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), PMID 42039528. In 33 Wwox-guide cortical SST profiles from 26 mice and eight litters, Gria4 divided by the summed Gria1–3 arm means was 0.17558 vs 0.13925 in the equally combined controls (554 non-target and 253 safe-target). Fold 1.261. Against the two control arms separately 1.274 and 1.248. With individual subunit denominators the fold remained between 1.228 and 1.315. Omitting each litter in turn left 1.175–1.353. The single-profile stress test left 1.178–1.304. The same contrast in 98 PV guide profiles was 1.012. No test establishes a differential effect between cell types.

**Selection.** On original five-band support a fixed-seed profile shuffle within matched strata met or exceeded the absolute log ratio in 333 of 10,000 draws for SST and 8,279 for PV. [Results](sst_shuffle.tsv). Illustrative calibration under exchangeability conditional on assignment strata. The selected contrast comes from a wider search. Profiles share animals. No correction for prior selection. Neither count is confirmatory. Gria4 itself is 1.113 while the other subunits sum to 0.883. Wwox nuclear CPM in these SST profiles is 1.005. Target transcript depletion is not demonstrated and an RNA measurement cannot specify protein loss.

**Guide.** One guide was recorded per retained profile. The public fields used here lack guide sequence identity. Adding guide counts above versus at most ten UMIs to the match retained 32 guide profiles and a fold of 1.321. Separate rematches above and below that split gave 1.741 in ten and 1.196 in 23 profiles. Different supports, no inference of dose dependence. Adding subclass 056 yielded 1.259 with 33 guide profiles. The initial result survives these descriptive checks but still requires independent verification of target loss.

## 2 · Adaptation or recovery?

**Late response.** [Mouse auditory cortex, Fig. 3A–F](https://pmc.ncbi.nlm.nih.gov/articles/PMC5830304/), PMID 29069595. During repeated tones, suppressing somatostatin cells increased the last response with little detected change at the first (55 neurons, first-to-last contrast p=0.007). Failure to detect an initial change does not establish equivalence. The PV result was inconclusive. In [quiet wake, Figs. 4–5](https://doi.org/10.7554/eLife.26177), PMID 28509666, suppressing PV or SST cells facilitated entry into an active state, with different reported latencies. Compare late response to the repeated input with an infrequent alternative and spontaneous activity. A similar increase across all three weakens a selective recovery claim.

## 3 · Does work move to NMDA receptors?

**Acute.** [Mouse hippocampus, Figs. 2 and 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC9588671/), PMID 36070750. Preincubation with AMPA antagonists including perampanel potentiated evoked NMDA responses. A presynaptic change is possible. Separate [GluA1 deletion, B3–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3632349/), PMID 19409270, reduced AMPA responses from 77.7 to 15.1 pA in magnitude without a detected NMDA increase (40.0 vs 33.6 pA). In [developing interneurons, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC6443733/), PMID 30931998, NMDA currents were deliberately matched to 100–150 pA for a ratio. Relative and absolute current answer different questions.

**WWOX.** [Bretón et al., Fig. 3C–D and S3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/), PMID 34634460, supports NMDA dependence of Wwox cortical bursting. The APV group included 51 bursts across five slices from three mice. No AMPA-antagonism comparison or matched receptor charge. A larger fraction of a smaller total can reduce work. Measure absolute NMDA-sensitive charge, spike timing and energy recovery together after equal input.

## 4 · Can C8 spare C10?

**Competition.** [Khabbush et al.](https://pubmed.ncbi.nlm.nih.gov/28682459/), PMID 28682459, and [same research family, thesis Fig. 4.3](https://discovery.ucl.ac.uk/id/eprint/10053453/1/Khabbush_10053453_thesis.Redacted.pdf#page=139). At fixed labelled C10 in a neuronal cell model, adding C8 reduced oxidation from 167 to 119 pmol/h (four experiments). In [mouse cortex, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8414667/), PMID 34479615, C10 remained preferentially metabolized in an equimolar comparison, yet GABA labelling from C10 fell to 65.4% of control. Competition and isotope dilution are alternatives. Neither experiment measures an increase in extracellular free C10. [Mouse motor tests, abstract](https://pubmed.ncbi.nlm.nih.gov/25445478/), PMID 25445478, detected impairment at higher C10 doses than effective in two seizure tests. Retain the C8 and C10 hold. Check free exposure at fixed C10, net GABA synthesis and accurate output before preferring either pairing.

**Replay.** Run `python3 sst.py CACHE OUTPUT` after cycle 115. [Code](sst.py) reads [four verified fields](guidemeta.sha256). NumPy seed 116, 10,000 within-stratum shuffles for the two baseline panels. Deleting the only guide profile in a stratum removes its whole three-arm match. Otherwise the remaining guide profiles share their previous individual weights. No independent replication.

**Next four questions.** Do the source workbooks reproduce the PV and SST latency contrast? Does either population prolong the active state more? Can disinhibition mask degraded stimulus selectivity? Can additional glutamine restore specific inhibition without increasing recurrent excitation?
