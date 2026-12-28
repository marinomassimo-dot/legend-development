# Cycle 133 · Do neighboring cells and pathway identity matter more than a receptor ratio?

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Downgrade the specificity of the SST receptor contrast. Prioritize a question about the source and destination of excitation. Presynaptic support, inhibition by a parallel pathway and compensatory release could each alter recruitment without an intrinsic change in firing.

## 1 · Does the SST contrast survive finer matching?

**Resolution.** [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [same screen and metadata](gverify.md). Original SST Gria4 relative to Gria1–3 gives 1.274 in 33 Wwox profiles. With author QC, subclass probability at least 0.8 and matching on predicted supertype, it falls to 1.103 among 20 profiles (leave-one-litter 1.016–1.286). The numerator is 0.985 and denominator 0.893. The Wwox RNA estimate remains above parity at 1.167. There is no clean identification of gene loss. Fine types are assigned from RNA and could also condition on a consequence of perturbation.

## 2 · Is this selective?

**Panels.** [Full comparisons](families.tsv). SST TARP auxiliary transcripts shift from 0.840 to 0.962. Kainate receptor RNA changes from 1.018 to 0.858 and NMDA from 0.956 to 0.965. A restricted AMPA contrast of 0.893 for the first three genes is thus no longer exceptional. Panels summarize sums, often dominated by one component. They are exploratory comparisons, not a significance screen.

**Chloride.** An alternative worth checking is Slc12a5. In cortical PV the estimate is 1.098 then 1.104. SST gives 0.830 then 0.717. Mixed RT-ZI gives 0.707 then 0.550, with just 13 guide UMIs in the strict group. The strength and direction of GABA depend on the receiving cell. A change in an interneuron cannot be transferred to the principal neuron it inhibits.

## 3 · Does late input necessarily facilitate?

**Pathway.** [PMID 28334225](https://pmc.ncbi.nlm.nih.gov/articles/PMC6093433/), Figure 6J and supplementary train results. In the higher-order POm pathway, 4 of 5 SST cells showed small depressing inputs in ordinary solution, one none during the ten-pulse train. Layer 5 SST firing was initially suppressed. Optical release may enhance depression. This differs from the facilitating route in [cycle 132](fixed.md). Input identity, temporal summation and cortical layer matter. Late field activity cannot identify an SST pathway.

**Neighbor.** [PMID 20729843](https://pmc.ncbi.nlm.nih.gov/articles/PMC2949072/), Figure 5e–f. In mouse hippocampal cultures the reported GluR4 signal on PV cells was 100% in WT pairs, 35.57% with Narp absent from both sides, 68.89% in deficient PV cells surrounded by WT cells and 34.67% in WT PV cells with deficient neighbors (26, 25, 19, 13 cells). The descriptive 33.32 percentage point increase recovers about half the staining gap. It does not estimate a corrected-cell threshold or restored firing. [PMID 25754824](https://pmc.ncbi.nlm.nih.gov/articles/PMC4368480/), double Nptx2/Nptxr deletion disrupts feedforward inhibition. A donor neuron and recipient contact comparison is warranted. No evidence that this rescues Wwox loss or applies identically to SST.

## 4 · Can compensation resemble sparing?

**Timing.** [PMID 36070750](https://pmc.ncbi.nlm.nih.gov/articles/PMC9588671/), Figures 1–3, 7–8. Acute GYKI depressed evoked EPSCs. Responses recovered with continued exposure over about 30–40 minutes despite persistent spontaneous effects. The time course belongs to GYKI. Perampanel preincubation potentiated NMDA responses and altered vesicle docking. The evoked inhibitory increase after perampanel cannot be interpreted as simple absence of drug effect. This is the same experiment family used in cycle 132.

**Comparison.** Preserve C10 plus perampanel as conditional. Compare immediate versus sustained exposure and first response versus late charge and recovery. Increased presynaptic release may maintain initial efficacy at the expense of later reserve. Reject a sparing interpretation if correct late output declines. For KCC2 comparators measure native chloride in the receiving cells before assigning a role to the new RNA observation.

**Replay.** Run `python3 -B PATH/families.py CACHE AUX OUTPUT` with [cycle 131 inputs](gverify.md) and [additional checksums](synfam.sha256). Fixed panels are defined in the script. Five matching policies, common support and aggregate UMIs are reported. The table reproduced byte for byte.

**Next four questions.** Are pentraxins altered in plausible source cells? Which components dominate the mixed inhibitory result? Could reduced chloride export have opposite effects in the two locations? Could homeostatic recovery preferentially preserve a first response while consuming later reserve?
