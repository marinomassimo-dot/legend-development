# Cycle 392 · A longer GABA signal can accompany a smaller response

**Decision.** Keep pyruvate plus NAC conditional. Measure release, removal and the useful timing of inhibition separately. Apparent preservation of ATP with less evoked work, or an extracellular GABA change by itself, cannot establish benefit or harm.

[Question and second reading](design392.md). The timing contrast is exploratory and follows the cycle 391 result. Public material only.

**Support.** In [the same Allen recordings](contact391.md), matching by clock within 120 seconds retains 40 paired trains across six slices. The additional recovery on PV versus excitatory targets at restart is +0.266 mV, and +0.051 for the mean of the three following pulses. Requiring similar earlier outputs of both targets and holding voltages with the wider bounds retains 30 matches, giving +0.339 and +0.056. Tighter bounds leave eight matches in four slices (+0.163 and +0.110). The first response before waiting remains imbalanced even then (−0.273 mV). The difference for pulse 11 changes sign, and the pooled-first scaling in the time-only comparison gives a negative mean follower difference. Each of the three original follower estimates crosses zero on single-slice omission. A larger recurrent restart remains worth checking. These data cannot prove that the difference originates in vesicle recovery or that firing in the recipient was inhibited. [All matches and sensitivity checks](balance392.tsv).

**Channel context.** Compare P17 Syn hippocampus and cortex coding TPM jointly. Of 1,473 other genes within twofold at both control baselines, 48 fall at least as much as Kcnb2 in both regions. Among 197 with the same dominant broad cell class in the healthy reference, only one does. Using the weakest reduction across single omissions within each region, none of those 197 does. This is post hoc, with correlated controls. In the same reference Kcnb1 peaks in OPCs, so using that label as proof of PV origin would be particularly misleading. Among 2,380 abundance neighbours, 67 decline as much as Kcnb1 in both regions. [Profiles](near392.tsv) · [Thresholds](cell392.tsv). The [390 firing comparison](design390.md) remains independently defined.

**Transport and synthesis.** In the [PMID 33914858](https://doi.org/10.1093/brain/awab174) supplement, File012 normalized counts give the following geometric ratios. RNA for the enzyme that synthesizes transmitter and RNA for the transporters that remove or package it diverge. The GAD2 result survives all single omissions in these normalized tables. A marker panel including it cannot be assumed constant.

| Syn loss relative to control | File012 row | Hippocampus | Cortex |
|---|---:|---:|---:|
| Gad2 | 2512 | 1.289 | 1.644 |
| Gad1 | 7678 | 0.872 | 0.866 |
| Slc32a1 | 10474 | 0.980 | 0.927 |
| Slc6a1 | 1229 | 0.683 | 0.791 |
| Slc6a11 | 2241 | 0.839 | 0.709 |
| Slc12a5 | 3266 | 0.891 | 0.741 |

[Same family and alternative models](supp392.tsv). Using coding TPM gives Slc6a1 relative to Slc32a1 of 0.708 and 0.849. P47T hippocampus gives 0.595 with a much smaller absolute Slc6a1 departure from control (0.882 on the deposited scale). [Ratios](gat392.tsv). [Cycle 218](transport218.md) already showed that the P17 pattern does not generalize to guide-labelled cortical inhibitory cells or human organoids. These are tissue-level leads. No increased GABA synthesis or diminished uptake flux has been established.

**Removal.** [PMID 20970472](https://pubmed.ncbi.nlm.nih.gov/20970472/), abstract. In adult rat isolated terminals after early hypoxia and seizures, pyruvate as the only substrate lowered and stabilized extracellular labelled GABA, alongside faster uptake. Different exposure from adding pyruvate at fixed glucose. [PMID 16624942](https://pmc.ncbi.nlm.nih.gov/articles/PMC6674013/), Fig 9E–H. Blocking GAT1 reduced the evoked peak to 65% while lengthening decay to 110% (nine cells). GABA-B antagonism before transporter block prevented the paired-pulse ratio change while leaving peak suppression to 69% (five cells). These are immature Cajal–Retzius cells with excitatory GABA. The direction of circuit benefit cannot be exported to PV contacts. The [Slc6a1 counterexample](transport218.md) also cautions against predicting evoked decay from uptake alone.

**Redox.** [PMID 20631883](https://pmc.ncbi.nlm.nih.gov/articles/PMC2902802/), Figs 2–4. In isolated rat cortical neurons with boutons, peroxide raised miniature event frequency to 267% of baseline (nine cells). The corresponding level with NAC pretreatment was 126% (five cells). The amplitudes were 131% and 128% respectively. Separate baselines and small groups prevent a secure amplitude interaction claim. This oxidant challenge does not identify a physiological change in precisely timed inhibitory output. [PMID 22864357](https://pubmed.ncbi.nlm.nih.gov/22864357/) reports opposite pyruvate effects on oxidant signals with NMDA versus kainate and a correlation of NAC responses with reduced stimulated labelled release. As a counterweight, [PMID 8201407](https://pubmed.ncbi.nlm.nih.gov/8201407/) reports a change in reversal potential without significant conductance change early in anoxia. These three assays concern different mechanisms.

**Interpretation.** A reduction of poorly timed or unstimulated release could coexist with improved recruitment on the next stimulus. Conversely, faster removal could lower the integrated extracellular signal without reducing release. Distinguish the peak and latency per verified spike, decay after the last spike, delayed events between commands, native chloride driving force, target suppression, and the next weak response. Keep no-cell peroxide and pH checks separate from substrate oxidation. Continue the [controlled component comparison](clue383.md). No direct exposure or efficacy result for the combination in WOREE. Both active rankings retain their positions.

**Replay.** Run balance392.py CACHE OUT with events280 and clock296. Each connection contrast uses minimum-cost maximum-cardinality pairing without replacement. Tight bounds are 120 seconds, 3 mV holding difference and half the median absolute first response (floor 0.1 mV) for each target's first and late outputs. Wide doubles each bound. Scaling divides each target by its mean first response across conditions with equal weights. No response after the gap enters matching. Run channel392.py OUT with the inputs of location388.py and supp392.py WORKBOOK_DIR OUT as in 391. The five study indices in gat392.tsv denote Syn, Nestin, global hippocampus, Syn cortex and P47T hippocampus. Omission columns there apply only to numerators. No human or mouse subject data exported. Selected article results and captions, supplementary rows and public abstracts only.

## Next four

1. Does a common cell population support the apparent Kv2, uptake and synthesis changes, or do they separate across PV, other inhibitory and glial cells?
2. Do activity markers or uptake transcripts help predict late responses at a fixed initial response in held-out mice?
3. Can the timing of the change in PV output be separated from a difference in the scale of the recipient response, with explicit negative controls?
4. Which observations would prioritize metabolic support over a vesicle or uptake explanation for the first failed response after a pause?
