# Cycle 131 · A guide-sensitive vesicle result and a more consistent relative receptor signal

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Withdraw the cortical SST transporter decrease as a reliable general premise. Keep the mixed RT-ZI contrast as an unresolved observation. The more consistent SST signal is the relative AMPA receptor composition, mostly through the denominator. Preserve the possibility that maturation or cell selection accounts for all three findings.

## 1 · What changed the tissue estimate?

**Split.** [P17 hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), [recalculation](split.tsv) and [transcript table](split_tx.tsv). The group fold of Slc32a1 stays at 0.737 after restricting to annotated coding transcripts without incomplete CDS flags. Gad1 plus Gad2 moves from 0.695 to 0.907. This explains the entire −0.383 log2 shift in their ratio (omissions −0.546 to −0.217). Two Gad1 estimated transcripts account for much of the arithmetic group difference. ENSMUST00000130618, incomplete coding annotation, drops from 81.41 to 58.22 mean TPM and ENSMUST00000140478, processed transcript, from 56.45 to 33.76. Arithmetic TPM changes and geometric folds answer different questions.

**Products.** [PMID 7935469](https://pubmed.ncbi.nlm.nih.gov/7935469/), abstract. Some developmental mouse Gad1 transcripts produce truncated products, including a catalytically active form. No such functional identity has been assigned to the transcripts above. The filter is an annotation sensitivity. Junction support, translation and enzymatic function remain separate.

## 2 · Can cell representation explain cortex?

**Reference.** [Cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), complete coding annotation. Slc32a1 fold 0.780 becomes 1.116 relative to Gad1, 0.556 relative to Gad2, 1.179 relative to Slc6a1 and 0.761 relative to Lhx6 plus Erbb4. None of these references measures absolute terminal number. Even postsynaptic staining can miss inhibitory contacts ([PMID 34576197](https://pmc.ncbi.nlm.nih.gov/articles/PMC8467468/), Figure 7). Require an independent cell and terminal census before interpreting ratios as vesicular capacity.

## 3 · Does one guide drive the SST result?

**Linkage.** Same mouse screen as [cycle 130](vpack.md), [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/). Matched [author metadata](https://huggingface.co/datasets/perturbai/wholebrain_crispr_atlas/tree/a7c65dc0a64da4bd47cf6ef5f4dec6c7ef745e87/metadata) to [UCSC](https://cells.ucsc.edu/?ds=whole-brain-perturb) by unique cell ID. All 27,751 selected profiles matched mouse, guide category, RNA and guide UMI counts. Safe-target numbered categories map to one UCSC class. The author QC flag excludes 38 of 2,111 Wwox profiles across all classes and 132 selected controls. It was applied to all three arms in a separate analysis. Two data portals represent one study.

**Guides.** [Guide sensitivities](gverify.tsv). Sort the four recorded identifiers and use ordinal labels only. Refit matching, equal mice within litters and equal litters separately each time. In cortical SST the Slc32a1/Gad contrast was 0.507, 1.611, 0.878 and 1.205 with 12, 6, 9 and 6 guide profiles. Removing the first group changes the combined estimate from 0.798 to 1.125. RT-ZI omissions remain below parity (0.589–0.744) but single-guide directions split. Small overlapping arms and different retained controls preclude attributing the difference to an individual guide.

**Receptors.** SST Gria4 divided by Gria1–3 gives 1.487, 1.518, 1.239 and 1.267. The pooled relative fold is 1.274, or 1.299 after QC and 1.318 after also requiring subclass assignment probability at least 0.8. In the pooled comparison Gria4 itself is 1.017 and the other three sum to 0.799. Each single-guide Gria4 contrast exceeds the pooled estimate because weights and support change. Wwox itself is 1.079 overall. This weakens target attribution even with consistent relative direction. RNA proportions cannot identify receptor assembly.

## 4 · Can a pH signal stand in for transmitter recovery?

**Optics.** [PMID 30559659](https://www.frontiersin.org/journals/synaptic-neuroscience/articles/10.3389/fnsyn.2018.00044/full), Figures 7–8. During optical proton pumping after V-ATPase inhibition, GABAergic responses rose from 0.94 to 9.77 nA (14 cells), with a 36.3 second time constant fitted to the average of responding cells. Light-off proton efflux is a different phase. Do not equate time constants from different phases with transport.

**Excitation.** [PMID 20920794](https://pmc.ncbi.nlm.nih.gov/articles/PMC2978156/), Figure 3A. Pyruvate inhibited glutamate uptake by reconstituted VGLUT2. The acetoacetate potency cannot be assigned to pyruvate. No matched cytosolic exposure at a WWOX terminal. Measure glutamate per fusion as well as late inhibitory charge. Improved inhibition relative to excitation can arise from reduced excitatory output.

**Replay.** From a directory containing files/ as in cycle 130, run `python3 -B PATH/split.py . OUT` and `python3 -B PATH/gverify.py CACHE AUX OUT` with existing output directories. AUX contains the author all_obs.parquet as mouse.parquet and [cellId.bin.gz](https://cells.ucsc.edu/whole-brain-perturb/metaFields/cellId.bin.gz) as ids.gz. File hashes are checked by the script. DuckDB 1.4.4 and NumPy. Aggregate outputs reproduced byte for byte. No single-cell tables are distributed.

**Next four questions.** Do the four receptor estimates persist under fixed support? Is one subunit or a broad RNA shift responsible? Can an independent model separate receptor balance from maturation? Does AMPA modulation selectively depress recruitment of inhibitory cell classes?
