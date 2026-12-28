# Cycle 130 · Test the scope of a vesicular GABA transport hypothesis

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Reject a uniform vesicular transporter deficit across inhibitory neurons. A lower transporter signal merits a focused check in two subsets. The cortical PV comparison is near parity against GABA synthesis genes. The pooled hippocampal comparison can reverse direction. Changes in synthesis, terminal number and filling remain distinct.

## 1 · Does the transporter contrast extend across subtypes?

**Prediction.** The mixed RT-ZI Slc32a1 decrease is exploratory. If it reflects a broader transport imbalance, Wwox versus both controls should give lower Slc32a1 relative to Gad1+Gad2 and to Syp+Sv2a+Vamp2+Syn1 in cortical PV and SST, with compatible direction in P17 Syn1 whole cortex and hippocampus and in a P17 inhibitory call independent of Slc32a1. Opposite directions in both reference panels in a transfer context defeat the broad interpretation. GABA content and firing remain separate. No thresholds for efficacy. This working prediction was recorded locally before running [the calculation](vpack.py). It was informed by prior results in RT-ZI and general familiarity with these datasets. This is exploratory reanalysis.

**Transfer.** [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [public screen](https://cells.ucsc.edu/?ds=whole-brain-perturb), [table](vpack.tsv). Same methods as [cycle 129](animal.md), equal litters. SV sums Syp, Sv2a, Vamp2 and Syn1. Gad sums Gad1 and Gad2. Each ratio compares Wwox guides with the mean of non-target and safe-target profiles before forming the within-group contrast.

|Subset|Guide profiles|Slc32a1|Relative to Gad|Relative to SV|
|---|---:|---:|---:|---:|
|Mixed RT-ZI|24|0.711|0.649|0.730|
|Cortical PV|98|0.993|0.997|0.963|
|Cortical SST|33|0.783|0.798|0.814|
|Other cortical inhibitory|64|0.955|0.966|1.046|

With guide-depth matching, SST ratios remain 0.812 and 0.827. The small sample and weak evidence of Wwox depletion in these SST profiles prevent attributing the result to successful loss. Class assignment already used RNA. Neither control arm constitutes independent replication.

## 2 · Does a different model agree?

**Tissue.** [P17 neuronal deletion cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) 3 versus 4 libraries and [hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) 3 versus 2. [Bulk estimates](vpack_bulk.tsv) are geometric group contrasts without offsets. Cortex Slc32a1/SV is 0.666 using all transcripts and 0.659 using annotated coding transcripts without incomplete CDS flags. Slc32a1/Gad is 0.977 and 0.902. Hippocampal Slc32a1/Gad crosses unity from 1.059 to 0.812. A bulk SV denominator also samples excitatory terminals. This shifts attention to composition and the actual transcripts behind the difference.

**Nuclei.** [P17 pooled hippocampal nuclei](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), [table](vpack_nuc.tsv). At least 500 UMIs, exclude other major lineage calls, match depth sextiles and Lhx6, Sst and Vip detection. Requiring both Gad genes retains 63 control and 43 KO profiles with common weight 37. Transporter UMIs total 21 and 15. Relative to Gad and SV the contrasts are 1.118 and 1.645. Depth alone gives 0.960 and 1.290. An alternative gate using at least two of Dlx1/2/5/6, Erbb4, Lhx6, Sst and Vip gives 1.746 and 1.322 with only 9 and 13 UMIs. Including Slc32a1 itself in selection inflates the state-matched estimates to 2.765 and 3.692. This defeats transfer of a simple lower-RNA prediction. Sparse pooled samples cannot demonstrate a gain or resolve protein abundance. Bulk and nuclei share a study family.

**WWOX.** [PMID 30290271](https://pmc.ncbi.nlm.nih.gov/articles/PMC7104842/), Figures 1 and 5, fewer PV-positive cells and lower tissue GAD65/67 in null hippocampus. [PMID 34268881](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/), Figure 1E–F, higher GAD67 in KO human organoids. [PMID 34634460](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/), Figure 4G–H, smaller spontaneous inhibitory currents in mouse cortex. These different observations lack an independent count of competent terminals paired with GABA per fusion.

## 3 · Can release probability explain the difference?

**Quanta.** [PMID 36073542](https://pure.mpg.de/rest/items/item_3432830_7/component/file_3493177/content#page=6), Table 3. VGAT-deficient striatal autapses with WT versus F322C replacement. Mean miniature amplitude 25.18 versus 15.55 pA (51 and 23 cells), train charge 1.05 versus 0.29 nC (48 and 20), release probability estimate 0.111 versus 0.108 (62 and 28). Different cell counts and lower initial efficacy prevent attributing the train deficit specifically to refill. Direct transporter mutation is a comparator for interpretation.

**Rate.** [PMID 29562170](https://pubmed.ncbi.nlm.nih.gov/29562170/), [author report](https://groups.oist.jp/system/files/AnnRep017R2_web.pdf#page=10). Rat cerebellar synapses showed faster recovery with greater cytosolic GABA. The estimated minimum filling time constant was about 40 seconds. This does not impose that duration on cortical PV cells. Compare early and late charge per verified fusion, vesicle availability, recovery and postsynaptic sensitivity together.

## 4 · Which pair follows?

**Acidity.** [PMID 27601664](https://pmc.ncbi.nlm.nih.gov/articles/PMC5035854/), Figure 3D. Removing VGAT made inhibitory vesicles more acidic, resting pH 6.42 to 5.98. A larger proton signal alone cannot establish improved loading. Calibrate pH-dependent reporters independently of fusion.

**Pairs.** Keep glutamine plus pyruvate conditional on residual transporter function, low precursor supply and deficient local energy. Confirm that increased charge reaches the relevant principal cell without increasing excitation. Compare glutamine plus creatine only if a verified reserve deficit coexists. Increased recruitment by a Kv3 modulator could encounter a filling limit earlier. A successful first spike alone would leave that question unresolved. No new joint brain exposure evidence.

**Replay.** From a directory containing the public files in [the pinned GEO manifest](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv) and the Ensembl 92 GTF identified by checksum in the script, run `python3 -B PATH/vpack.py CACHE OUTPUT` with the cycle 129 cache and [feature checksums](vpack.sha256). Three tables reproduced byte for byte. Omission limits describe sensitivity and are not confidence intervals.

**Next four questions.** Which transcripts move the hippocampal ratio? Is cortical Slc32a1 low after accounting for cellular representation? Is the SST result robust across individual guides? Can transmitter recovery be separated from a pH reporter artifact?
