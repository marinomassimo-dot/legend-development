# Cycle 138 · An organoid activity contrast survives while gamma and chloride claims narrow

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Prioritize the joint NPTX2 and ARC contrast as a cross-model observation. Separate the trajectory of slowed rhythms, recruitment of inhibition and recovery of chloride. The measured transcript signal alone does not justify either boosting or suppressing PV activity.

## 1 · How much comes from the Prox1 stratum?

**Partition.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), [partition](organ_partition.tsv) of the previous [matched means](overlap.md). Multiply each stratum's loss minus control difference by its share of total matching weight. Profiles with Prox1 detected contribute 6.45 of the 14.64 CPM increase in Nptx2 (44%, or 30% under the stricter gate). For Arc they contribute +0.42 against −4.33 CPM outside the stratum. Thus the population decline in Arc occurs outside that detected subset, even though its Nptx2 increase is substantial. Each marker partition overlaps other partitions. These are descriptive contributions in pooled nuclei.

## 2 · Does a similar signal transfer to human organoids?

**Organoids.** [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), [results](organ_transfer.tsv), week 15 WiBR3 bulk, four loss and two control libraries after two control QC failures. Geometric loss/control NPTX2 2.246 and ARC 0.573 by library CPM, ratio 3.918 (single library omissions 2.795–5.590). All eight cross-group comparisons have the same ordering for the ratio. Only six libraries contribute to those eight comparisons. Three of fifteen possible assignments are at least as extreme by absolute log ratio. This is a label sensitivity check, not a significance claim. One genetic background, distinguishable from the P17 mouse family, does not establish a disease signature. [Acquired seizure datasets](pairtime.md) also share the direction.

**Reference.** Relative to the geometric mean of SYN1, SYT1, SNAP25 and MAP2, NPTX2 is 3.231 and ARC 0.825. NPTX1 and NPTXR are near parity by CPM. SLC12A5 is 1.606 by CPM and 1.549 relative to SLC12A2. GAD1 rises 21.35-fold by CPM but one control has only six estimated counts and the omission range spans 5.13 to 88.80. KCNC1 is 1.014. A global increase in mature PV inhibition does not follow. HCN2 0.752 and KCNJ6 1.559 nominate a relative conductance question whose cell and developmental specificity remain unresolved.

**Time.** [PMID 34268881](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/), Figure 2 and [direct figure EV1G–I](https://pmc-oa-opendata.s3.amazonaws.com/PMC8350905.1/EMMM-13-e13610-g011.jpg). The week-seven gamma mean is lower, but EV1H explicitly marks the 30–79.9 Hz comparison nonsignificant (14 slices per group from five control and eight loss organoids). EV1I also provides a slow-band follow-up at week 15. Baseline 0.25–1 Hz power drops across ages in both mutant lines, with no detected age difference in controls. These are group comparisons. No verified one-to-one pairing with RNA, age-by-line test or native chloride readout. A gamma deficit cannot serve as the established bridge from this dataset to interneuron recruitment.

## 3 · Recruitment can depend on the pathway

**State.** [PMID 30811979](https://pmc.ncbi.nlm.nih.gov/articles/PMC6407626/), locus coeruleus stimulation panels C–D. In awake mice the calcium response increased in the positively pupil-coupled PV subset, with no significant increase in the other (86 and 72 cells from two mice). In a different circuit [PMID 33737458](https://pmc.ncbi.nlm.nih.gov/articles/PMC8084318/), Figures 1 and 5, noradrenergic signaling weakened feedforward recruitment in accumbens shell. An afferent-specific change may look like terminal fatigue when only downstream current is recorded. Compare direct interneuron output and output through an identified input at comparable state.

## 4 · Is the potassium cost inevitable?

**Reversal.** [PMID 37537840](https://pmc.ncbi.nlm.nih.gov/articles/PMC10480490/), Figure 1B–C. In glutamatergic CA1 stimulation with GABA-A blockade, KCC2 inhibition increased potassium transients from 0.72 to 0.80 mM (13 recordings), opposite to the [intense inhibitory-loading precedent](overlap.md). Separate dendritic chloride-sensitive lifetime measurements showed no significant change (4.932 to 4.913 ns, n=22). The two measures did not resolve both trajectories in the same event. Varying ionic gradients may switch the direction of transport. An unconditional potassium penalty would discard a plausible clearance contribution.

**Combinations.** Keep OV350 plus creatine conditional on joint measurement and recovery of useful function. Compare AUT00206 plus pyruvate with the single components only after distinguishing altered input from failed output. Glutamine plus perampanel could influence recruitment itself. No measured improvement in joint CNS exposure or functional rescue in WOREE.

**Replay.** Run `python3 -B PATH/organ_transfer.py OUTPUT` with [these public inputs](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv) and the committed overlap table. Ratios use positive rows, no pseudocount. Center refers to the median sample-to-gene-geometric-mean ratio among jointly positive genes, fixed for the omission check. CPM uses all table rows. Two tables replayed byte for byte.

**Next four questions.** Do HCN2 and KCNJ6 move apart within matched excitatory nuclei? Which sister subunits change alongside them? Can shared receptor signaling couple opposing current changes? When should a change in resting conductance reverse selection of a metabolic partner?
