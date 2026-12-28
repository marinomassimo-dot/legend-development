# Cycle 121 · Matching initial power leaves a timing difference

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Matching single-trial early power leaves the early time-locked response unequal. In this comparator reduced late activity and a change in timing may coexist. Simple loss of alignment across trials appears insufficient. Check drift in the reference before estimating recovery. A simultaneous mechanistic claim about CK and chloride would outrun these data.

## 1 · What is actually matched?

**Overlap.** [Analysis choices](trajectory_plan.md), [results](overlap.tsv). Repeat [cycle 120](evoked.md) with the same six mouse recordings from [DANDI](https://doi.org/10.48324/dandi.000458/0.230317.0039), PMID 37358562. Four mice had adequate overlap between quiet and anesthetized trials for the 10–50 ms single-trial spatial mean square at the same current. In 142 pairs the median within-mouse ratio of mean single-trial powers was 1.000 at displayed precision. Early time-locked power was still lower under anesthesia in three mice, with a paired median change of −1044 squared microvolts. Late time-locked power fell in all four. Matching on a noisy response affected by state also risks selection bias.

**Crosscheck.** Three mice had multiple currents. Choose the closest pair of positive early signals between states using one half of the trials and evaluate on the other half. Late power was lower in only two of three mice in either split. Median paired early differences were −35.6 and +84.7 squared microvolts. The folds share animals. Current changes can alter recruitment geometry. This is weak support for an independent late deficit.

## 2 · Alignment and time within each state

**Separate.** Subtract each trial's prestimulus spatial mean square from its late value before averaging. This quantity can change with ongoing activity. It fell in all six under anesthesia and in four of four in the recovery epoch versus quiet wake. Median changes above baseline during quiet wake and anesthesia were +2074 and +80 squared microvolts. Pure trial jitter of a fixed response confined to this window would not readily explain this result. Voltage cancellation among neurons, altered background, response latency outside the window and reduced neural activity remain possible.

**Drift.** [Elapsed thirds](thirds.tsv) in the four recovery-eligible recordings, balanced within each state and mouse. Late medians rose from 7 to 47 to 106 during recovery, three of four gaining. In quiet wake the corresponding sequence was 502, 579, 278. All four ended with lower early and late power than at the start of quiet wake. Restricting movement classification to the preceding window retained these counts. A changing reference can exaggerate apparent incomplete recovery.

**Dispersion.** [Russo et al.](https://www.nature.com/articles/s41467-025-58717-2), PMID 40240330, Figures 1 and 3, S13, use the same mouse dataset family. With movement, onset spread among low-frequency thalamic units increased from 35.7 to 40.7 ms and intraburst frequency changed in high-frequency units. The spread is across units within a trial. Our EEG-only analysis cannot identify either process. Movement and anesthetic recovery are separate contrasts.

## 3 · Why retain the SST observation?

**Guide.** [Public mosaic screen](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), PMID 42039528. [Reanalysis](guided.tsv) with the guide UMI indicator above ten added to the matching factors gives Ckb/Ckmt1 ratios of 0.616 in 32 SST, 1.121 in 97 PV and 1.074 in 382 excitatory guide profiles relative to the combined controls. Of 4,999 within-stratum shuffles the add-one absolute-log tail fractions were 0.0064, 0.1714 and 0.1262, respectively. These are exploratory checks after marker selection. Cells sharing mice and litters are correlated. Wwox RNA itself was 1.046 in SST. This weakens attribution to the target even where the marker pattern looks unusual.

**Reverse.** [PMID 20979657](https://pmc.ncbi.nlm.nih.gov/articles/PMC2978220/) Figure 1. Astrocytic BCK immunoreactivity fell to 70% of control one day after pilocarpine status in rats, while mitochondrial staining was described as unchanged. Seizure burden can precede a CK difference. Here the cell type, model and readout differ from cortical SST RNA.

## 4 · Does more substrate correct the chloride constraint?

**Pump.** [PMID 22742935](https://pubmed.ncbi.nlm.nih.gov/22742935/) abstract and Figures 1–2. Creatine increased hippocampal sodium pump activity in rat slices at 10 mM and after local delivery. NMDA antagonism blunted the effect. Increased pump demand and better gradient restoration are distinct explanations. No measured native chloride rescue from adding creatine to a KCC2 activator was verified. Keep OV350 plus creatine on hold. Require a gain over each constituent without greater excitatory recruitment.

**Replay.** From cycle 120 caches run [trajectory.py](trajectory.py) with RAW and an existing output directory and [guided.py](guided.py) with CACHE and the output directory. NumPy seed 121. Aggregate results only. Negative baseline-adjusted values are retained.

**Next four questions.** Does the direction depend on where quiet wake is sampled? Can a held-out electrode detect latency variability beyond spontaneous activity? Is the SST kinase effect specific to one annotated subclass? Would baseline shifts favor or weaken a reserve interpretation?
