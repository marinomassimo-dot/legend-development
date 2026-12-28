# Cycle 120 · Late electrical response and local creatine kinase capacity

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Separate the state-dependent persistence of a response from its initial recruitment. In a public comparator the later response usually fell more in relative terms. The two signals moved together frequently enough that the first could still explain part of the second. At the molecular level, test the receiving cell before combining a chloride probe and creatine.

## 1 · An electrical comparator with a clock

**Contrast.** [Claar et al.](https://elifesciences.org/articles/84630) PMID 37358562, Figures 1 and 5–7, and [DANDI 000458](https://doi.org/10.48324/dandi.000458/0.230317.0039) CC BY 4.0. In [our planned subset](evoked_plan.md) of six distinct mice with EEG and no unit table, the early 10–50 ms median spatial signal changed from 2580.75 to 1041.71 squared microvolts, late 100–300 ms from 1079.31 to 6.79 under isoflurane versus quiet wake. Within each recording the current and trial counts were equal between states. There were 814 trials per arm across six mice, minimum 52 per mouse. The paired median changes were −1850.21 early and −1067.82 late. The larger proportional drop was late for five of six. In absolute units the median early loss was larger.

**Estimator.** Mean the product of two interleaved trial averages after removing the spatial mean at each time. This estimates reproducible spatial response power under independent zero-mean noise. It retains negative values. The −300 to −100 ms medians were −0.58 and −0.35. Serial correlation, shared artifacts and fixed state order can bias the product. It differs from the original standardized global field measure and does not measure consciousness, cell-specific function or energy.

## 2 · Selection and recovery

**Robustness.** Five early and six late signals fell. The median paired late minus early retained fraction was −0.258 when using the deposited stationary label, −0.259 with only the preceding 500 ms of zero mean wheel speed and −0.271 retaining all valid trials. This avoids relying only on movement measured after stimulation. Alternative windows gave six larger relative late losses. One deep recording cannot validate a laminar explanation. Restricting to five superficial recordings left four larger proportional late losses.

**Recovery.** Four mice supplied valid recovery trials. The other two had an absent or entirely invalid recovery epoch. All four had smaller early and late signal than their own quiet wake references, 672 matched trials per arm. The label marks a period in the recording. It cannot certify restored behavior or exclude residual anesthetic. Assess timing within the epoch and compare at overlapping early amplitudes before interpreting a delayed return.

## 3 · The two sides of the kinase ratio

**Kinases.** In the [public mosaic screen](https://cells.ucsc.edu/?ds=whole-brain-perturb), preprint PMID 42039528, exploratory Ckb/Ckmt1 in cortical Wwox-guide nuclei versus the mean of two control arms was 1.128 in PV, 0.639 in SST and 1.049 in excitatory profiles. Across three to ten depth bins SST spanned 0.595–0.647, PV 1.107–1.128. Omitting one litter with fixed five-bin weights left SST at 0.599–0.693 and PV at 1.074–1.212. The 33 SST guide profiles come from the same screen used to notice this contrast. Raw marker inspection preceded the plan, with no established knockdown or independent validation.

**Specificity.** With geometric means of the four mitochondrial and five glycolytic reference abundances, PV Ckmt1/mitochondrial was 0.858 and Ckb/glycolytic 0.976. SST was 1.060 and 0.800 respectively. SST Slc12a5 was 0.894 and excitatory Slc12a5 was 0.981. These are exploratory population averages. Pairing an SST kinase difference with a pyramidal chloride change would cross a cell boundary.

## 4 · Does the receiving cell have a local energy constraint?

**Coupling.** [PMID 16336223](https://pubmed.ncbi.nlm.nih.gov/16336223/), abstract. Dominant-negative CKB shifted reversal potential in KCC2-expressing cells, while a CK inhibitor depolarized GABA reversal in primary cortical cells. The inhibitor is broader and neither result tests a creatine response. In [human brain](https://pubmed.ncbi.nlm.nih.gov/23715059/), PMID 23715059, cytosolic CK is prominent in astrocytes with selective neuronal expression. Test local recovery of the ionic gradient and effective inhibition in the identified postsynaptic cell at matched chloride load, potassium and activity.

**Dissociation.** [PMID 12059977](https://pubmed.ncbi.nlm.nih.gov/12059977/) found apparently reduced phosphorus exchange despite maintained ATP and PCr in mice lacking B-CK. [PMID 11746413](https://pubmed.ncbi.nlm.nih.gov/11746413/) found similar hypoxic PCr loss but an overshoot of both pools after hypoxia in mitochondrial CK mutants. Both are abstract-level checks. Pool size and exchange can diverge. Neither indicates an effective combination. Preserve physiological shunting as an alternative per [cycle 119](supply.md).

**Replay.** In this folder use Python 3.11+, requests, NumPy and h5py. Run `python3 get_nwb.py RAW`, then `python3 epochs.py RAW` in a fresh cache, then `python3 evoked.py RAW OUTPUT` with an existing output folder. The six [hashes](epochs.sha256) are verified before extraction. See [processing](epochs.py), [metrics](evoked.py) and [aggregate results](evoked.tsv). From the [cycle 119](supply.md) cache run `python3 kinase.py CACHE OUTPUT` with [nine additional verified columns](context.sha256). [Kinase results](kinase.tsv) use the same three-arm matching. The sub-1.2 GB selection is for tractability and overrepresents superficial stimulation.

**Next four questions.** Does this persist across input levels? Does the late component return within recovery? Do guide and subtype differences explain the kinase result? Does adding creatine restore chloride handling in a neural comparator?
