# Cycle 119 · Supply, release timing and the chloride gradient

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** None of seven prespecified marker contrasts gives a compelling deficit in this screen. Retain the temporal order of failure as the discriminator. An unexpected split between creatine kinase transcripts merits a separate test. No ranking movement from that exploratory observation.

## 1 · Test the predicted shortages

**Seven checks.** [Analysis note](supply_plan.md), [public guide screen](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), PMID 42039528. Same cortical groups and three-arm support as before. Ratios divide arm means and use equal weights for the two controls. The 4,999 within-stratum shuffles for each class preserve arm sizes. The last column is the two-sided absolute log-ratio exceedance fraction with add-one correction. It describes the screen assuming conditional exchangeability. The sevenfold sensitivity is 1.0 throughout. The prior selection of this family and cell-level dependence limit calibration.

| Group | Numerator relative to denominator | Fold | Shuffle fraction |
| --- | --- | ---: | ---: |
| PV, 98 | Slc38a1 / (Gad1 + Gad2) | 1.043 | 0.443 |
| PV | Slc6a8 / (Ckb + Ckmt1) | 1.097 | 0.222 |
| PV | Syt2 / Syt1 | 1.125 | 0.232 |
| SST, 33 | Slc38a1 / (Gad1 + Gad2) | 1.055 | 0.655 |
| SST | Slc6a8 / (Ckb + Ckmt1) | 1.072 | 0.673 |
| SST | Syt2 / Syt1 | 0.913 | 0.831 |
| Excitatory, 407 | Slc12a5 / Atp1a3 | 0.970 | 0.371 |

**Components.** [All arms and omissions](supply.tsv) and [shuffle results](supply_shuffle.tsv). PV Ckb and Ckmt1 are 1.008 and 0.893, versus 0.748 and 1.171 for SST. This contrast was observed after the panel analysis. PV Wwox itself is 0.763 and SST 1.005. Neither identifies protein loss. In excitatory profiles Slc12a5 is 0.981, or 0.992 against Snap25, while Slc12a2 is 1.081. The markers cannot measure a chloride gradient. Sparse detection is particularly relevant to SST Syt2 (11 of 33). No equivalence conclusion.

**Source check.** [Mouse Slc38a1 loss, Figs. 1 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7407890/), PMID 32668809, reduced labelled GABA from astroglial substrate and altered the terminal response to glutamine. The transporter's role is supported. A primary loss of this input is not evident in the Wwox marker contrast. [Creatine transporter deficiency](https://pmc.ncbi.nlm.nih.gov/articles/PMC9990224/), PMID 36882863, provides a distinct example of PV vulnerability, without demonstrating a transporter deficit here.

## 2 · Timing and refilling

**Precision.** [Basket to Purkinje synapses, Figs. 5–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC5276807/), PMID 28099850. Restoring Syt2 versus Syt1 gave recovery time constants of 2.17 vs 4.89 s (13 vs 12 pairs). [Combined recruitment in another preparation, Figs. 6–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC6596661/), PMID 28363983, supports overlapping functions. [Vesicular GABA study, Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC5035854/), PMID 27601664, infers filling over a longer interval from vesicular pH. These measurements do not order events within a WWOX cortical terminal. Separate first axonal spike failure, temporal dispersion of release, quantal size and return of usable vesicles.

## 3 · Extracellular action can outlast exposure

**Washout.** [Hippocampal cultures, Fig. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC3275587/), PMID 22347384. After exposure to 5 mM creatine for 18 hours and washout, an NMDA calcium response was strongly attenuated. The thapsigargin comparison argues against loss of every calcium response. A residual effect can still lower effective work. [Transport interference, Figs. 3–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC5231321/), PMID 26930002, also altered baseline tolerance to anoxia. Compare measured PCr loading, identical cumulative delivered output and recovery. Washout alone cannot attribute a benefit to PCr.

## 4 · When delivery of GABA fails to inhibit

**Shunt.** [Awake cortical recordings, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11913778/), PMID 37659408. Evoked GABA conductances were 11.4 nS awake and 11.04 nS under anesthesia with no detected difference, despite a shift toward shunting in awake cortex. A smaller voltage deflection can still reduce spike probability by lowering input resistance.

**Reversal.** [Afterdischarges, Figs. 3 and 6–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC4228130/), PMID 25392490, showed a 28.8 mV shift and a greater somatic than dendritic effect. PV suppression reduced afterdischarge frequency in that model. [Potassium coupling, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2876807/), PMID 20211979, warns that extrusion can accompany a potassium rise during intense inhibition. Reserve a chloride-directed comparison for direct failure to constrain target spikes at matched GABA input. Require native reversal relative to threshold, potassium recovery and useful performance. No evidence of benefit from OV350 plus creatine in WWOX.

**Replay.** Run `python3 supply.py CACHE OUTPUT` after cycle 116. [Code](supply.py) uses [23 verified columns](supply.sha256), NumPy seed 119 and an arithmetic control mean. W_detect counts positive numerator profiles. Denominator sums in the file include all genes following the slash. All results reuse the same public screen.

**Next four questions.** Does the kinase split persist relative to unrelated mitochondrial and neuronal markers? How does state affect inhibitory efficacy at similar conductance? Is the late evoked cortical response reproducible at fixed input in an independent public archive? Would apparent recovery instead reflect lower effective excitatory load?
