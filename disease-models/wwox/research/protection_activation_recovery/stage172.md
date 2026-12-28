# Cycle 172 · Prior input can shape apparent recovery without a new command

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Compare trials in which a second command is delivered with interleaved omissions at the same delay after identical conditioning. Cross both with prior drive. Require a larger increment in correctly timed responses above the omission rate without greater unsolicited bursting. Also report raw hits and false alarms. Distinguish alpha5-sensitive dendritic integration from PV output, tonic conductance and energetic recovery.

## 1 · Does one developmental axis explain the receptor contrast?

**Support.** [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), one WiBR3 background at week 15, two WT retained after two QC exclusions, four KO. GABRA5 estimated gene counts span approximately 92–120 in WT and 118–148 in KO. GABRD spans 45–50 and 66–91. Neither is a one-read denominator. Zero counts instead prevent a no-offset GABRA1/GABRA3 comparison. The KO/WT fold in GABRD relative to an excitatory marker panel is 2.187, versus 0.122 relative to an inhibitory panel. For GABRA5 these are 1.598 and 0.089. This reference dependence leaves cell origin open. These ratios cannot remove cell mixture. Raw gene counts are shown for support only.

**Maturation.** The organoid synaptic/progenitor ratio falls to 0.406 (single omissions 0.371–0.447) while GRIN2A/GRIN2B rises to 2.671 and SLC12A5/SLC12A2 to 1.549. In P17 Syn hippocampus the respective estimates are 1.044, 1.990 and 1.515, in cortex 1.115, 1.007 and 0.880. Thus even two same-direction organoid and hippocampal ratios coexist with the opposite GABRA5/GABRD findings in [cycle 171](field171.md). No unique maturational or chloride state follows. Inhibitory/excitatory RNA in organoids is particularly uncertain at 17.86 (4.57–69.86 after one omission, WT GAD2 counts 3–96). This ratio is not an estimate of cell numbers.

**Provenance.** [PMID 34268881](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/), Figs 1E–F and 4. Higher GAD67 staining with similar VGLUT1 at week 10 (eight organoids per genotype, three batches) and altered cortical layering make cell composition a serious rival. These are related observations, not replications of the RNA comparison. In separate adult [human cortex, PMID 34667071](https://pmc.ncbi.nlm.nih.gov/articles/PMC8612645/), Fig 1A–B, GABRD was detected in 7/34 and 7/30 interneuron clusters in the two datasets, only three and four of these also classified as GABRA5 positive. Neither adult clusters nor tissue markers assign the developing organoid signal to a specific interneuron.

[Script](stage172.py) · [contrasts](stage172.tsv) · [support](stage172range.tsv). Run the script from the repository root with a single output directory argument using the pinned [multi157 reader](multi157.py). Two runs agreed byte for byte. Panel references are within-library geometric means of SLC17A7/SATB2/TBR1, GAD1/GAD2/SLC32A1, SYN1/SNAP25/SYT1/MAP2 and SOX2/NES/VIM/HES1 for excitatory, inhibitory, synaptic and progenitor signals. Condition ratios use geometric means without offsets. Missing indicates insufficient positive support. Estimates are explorations on the same small samples. Leave-one intervals are sensitivity ranges.

## 2 · Can more spikes arise without better inhibition?

**Dendrites.** In [PMID 30177704](https://pmc.ncbi.nlm.nih.gov/articles/PMC6120902/), Figs 1–3, Supplementary Figs 2–3, mouse CA1 RO4938581 (experimental alpha5 negative modulator) reduced tonic current 37.7% in added GABA (11 cells). Input resistance rose 3.9% (18 cells), theta-burst rate rose from 7.6 to 13.5 Hz (nine cells), and a subthreshold burst integral reached 147.9% before returning to 108.7% with AP5 (12 cells). Suppression of dendritic inhibition can increase NMDA recruitment. The small resistance effect alone is a poor predictor of burst behavior. Direct PV photostimulation bypasses endogenous recruitment.

## 3 · Does the prior input matter after inhibition ends?

**Omissions.** In [PMID 40668033](https://pmc.ncbi.nlm.nih.gov/articles/PMC12369306/), Experiment 3, Figs 8–9, anaesthetized mouse visual cortex, prior visual drive during PV stimulation changed rebound size in 134 putative pyramidal units (reported p 0.00871), with no detected main effect of subsequent drive (p 0.333). Suppression after stimulation in 34 PV units depended on both epochs. Failure to detect a main effect is not equivalence. This was an optogenetic rebound, without a test of conscious perception, WWOX or energy. A separate [CA1 pause](within.md) need not have the same mechanism.

## 4 · Comparison worth retaining

**Readout.** Keep RO4938581 as a perturbation control in a separate arm to identify dendritic disinhibition. Monitor paired SOM and PV recruitment, dendritic voltage, tonic current and omission responses during the existing energy comparisons. A second burst accompanied by increased firing on omission trials and no improved command discrimination would weaken an energetic interpretation. Do not select an alpha5 intervention from RNA. There is no demonstrated incremental WWOX benefit or exposure argument for adding the probe to a ranked combination.

**Next four questions.** Does the high SST/PVALB ratio mainly reflect Pvalb state, cell abundance or increased SST output? Can an SST input change the length of a PV interruption without depleting energy? Does a physiological afferent restart an interrupted cell reliably? Which comparison could distinguish restored timing from simple disinhibition?
