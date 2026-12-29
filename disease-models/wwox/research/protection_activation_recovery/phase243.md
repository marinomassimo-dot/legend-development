# Which part of the extracellular pH response persists?

**Decision.** Place the first weak test input near the end of the evoked response and the next in early recovery. Include a later control. The evidence for a long, uniform acid shift has weakened. A better initial response can also coexist with impaired late transmission. [Plan](plan243.md) · [Earlier check](state242.md)

## 1. Timing in the original recordings

**Early interval.** [Theparambil et al., PMID 33033238, Fig. 7f and source table](https://pmc.ncbi.nlm.nih.gov/articles/PMC7545092/). These are recording seconds. Stimulation occupies approximately seconds 10–30. At 30–50 s all 14 induced animals have a negative average relative to their first eight seconds, compared with two of seven controls. The group mean difference is −0.02146 pH units. Even deleting the two most negative induced records and the two most positive controls leaves −0.01468. The strongest 10 s or longer contrast starts at 26 s and ends at 36 s. Selection on the same curves precludes a prospective claim for that exact window.

**Late interval.** At 70–90 s there are 10/14 versus 5/7 negative averages, identical proportions. The group mean difference is −0.01132. After the same adverse deletions it is −0.00274. The centering choice alone does not remove the mean difference. The distributions overlap and drift cannot be separated from prolonged recovery. [Subset analysis](subset243.tsv)

**Time search.** Of 116,280 label allocations, the fractions whose largest absolute difference equals or exceeds the observed contrast are 0.0082 for the 30–50 s observation and 0.3524 for 70–90 s. Each maximum spans 13,041 candidate windows at least 10 s long and all four baseline choices. This is a label-exchangeability sensitivity, exploratory and post hoc. It does not account for treatment-related variance differences or the choice of study. The latter window cannot establish absence of an effect. [Time search](time243.tsv)

## 2. ATP production can rise as oxygen use falls

**Supply signal.** [Fernández-Moncada et al., PMID 29378955, Figs. 1B–H, 2F–H and 3A–B](https://pmc.ncbi.nlm.nih.gov/articles/PMC5816174/). In astrocytes K elevation increased the ATP signal with reported half-saturation at 3.6 mM. Glutamate produced an opposite signal. The K effect persisted under mitochondrial ATP synthase blockade but depended on glycolysis and was reduced after NBCe1 loss. Oxygen consumption fell in stimulated cultured astrocytes. In slices the oxygen response changed direction with spike blockade, which also changes work. This extends the same research line as PMID 21976511 in [242](state242.md). An isolated rise in either ATP or local oxygen cannot quantify usable neuronal energy. Compare actual extracellular K and glutamate input, sodium cost and cell-specific energy trajectory.

## 3. An opening effect can differ between soma, axon and late output

**Voltage contrast.** [PMID 16840518, Figs. 1A–B and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC1995637/). At 2.5 mM K, retigabine (former antiseizure drug) had no detected effect on the presynaptic volley. At 10.5 and 11.5 mM it increased the volley during synaptic blockade (five observations per condition). At 11.5 mM, with postsynaptic potassium conductance suppressed by internal cesium, the EPSP rose from 2.4 to 4.5 mV with retigabine (n = 6) and fell from 2.2 to 0.68 mV with XE991 (experimental blocker, n = 4). Different concentrations and cohorts. Somatic excitability cannot be read from either response.

**Stress comparison.** [PMID 17024175, Figs. 6 and 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC1618113/). Peroxide shifted the current threshold in sympathetic neurons from 29 to 40 pA and reduced firing at 100 pA from 8.6 to 5.1 spikes/s. In separate hippocampal deprivation assays at 24 h, normalized propidium iodide uptake was 0.48 vs 0.64 with blockade (13/15 slices) and 0.33 vs 0.22 with opener (11/13). Preserve the two control groups. Protection from injury, ordinary threshold and firing fidelity can differ.

**Late failures.** [PMID 35256530, Fig. 8A–H](https://pmc.ncbi.nlm.nih.gov/articles/PMC9034779/). At the auditory calyx, blocking Kv7 increased initial currents but reduced mean evoked current for responses 301–400 from 266 to 202 pA (n = 5). Postsynaptic failures increased after stimulus 251 (n = 7) at 333 Hz. [PMID 31044170, Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC6486593/) instead places a release constraint at mossy fiber boutons with short trains. Do not equate loss of paired-pulse facilitation with long-train failure. Include both short and sustained inputs. The calyx frequency is a stress case, not a pediatric target.

## 4. Two sources of misleading rescue

**Reporter control.** [PMID 24096541, Figs. 3C–E and 4A–C](https://pmc.ncbi.nlm.nih.gov/articles/PMC3852917/). Simultaneous pHRed calibration removed an apparent PercevalHR ATP/ADP change during mitochondrial inhibition in an example astrocyte. Other cells retained changes. In cultured neurons, occupancy shifts after electrical stimulation were around 5% vs about 50% after glutamate. These are sensor responses. Figures 5–6 show KATP opening before extreme depletion in engineered cells. An intracellular pH control and an independent extracellular pH measurement answer different questions.

**Fuel and firing.** [PMID 42574076, §§2.4 and 3.2–3.5, Figs. 2, 4 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC13768888/). In mouse dentate granule cells with 4 mM ATP in the pipette, 3 mM BHB changed AP threshold from −32.13 to −29.21 mV. With the KATP blocker glibenclamide the spike count fell from 69.8 to 59.9 (14 cells/5 mice). With the GIRK blocker tertiapin-Q it went from 61.1 to 58.5 (10 cells/7 mice, three-condition test p = .534). The blocker arms are separate. A significant effect in one arm and an undetected effect in another do not prove an interaction. This raises an alternative to both Kv7 and KATP.

**Paired decision.** BHB plus creatine weakens specifically as a low-input activation comparison and retains its reserve question. The slice concentration is about 11–15 times the brain BHB range measured in the separate monoester MRS [study](https://pubmed.ncbi.nlm.nih.gov/42465365/). This comparison of different compartments and routes cannot set an exposure threshold. Retigabine plus BHB stays on hold. Require a second response beyond both singles, early recruitment and distal conduction at equal input, plus independent proof of energy recovery at equal actual work.

## Reproduction and limits

Use Python 3.11+, NumPy and the [pinned workbook in cycle 242](replay242.md). From root run `python3 disease-models/wwox/research/protection_activation_recovery/window243.py "$WORKBOOK" "$OUT"` with an existing empty output folder. [Algorithm](window243.py) uses 0.5 s sample spacing, all starts from second 10 onward, half-open intervals through second 100, uncentered data or first 5, 8 or 10 s as reference. Reallocate whole traces, never individual samples. Same animal-level means and article as 242. The article figure and column labels were checked. No independent replication, full-paper claim, intervention in WWOX or direct therapeutic inference. Selected primary results and methods only. Remote Atlas retrieval at 011279535 lacked the cycle 242 node. Its local entry was checked against the paired orders.

## Next four

1. Is bicarbonate handling selectively altered after adjusting for shared cell programs across regions?
2. Which conditions change the direction of the glial response to potassium versus glutamate in the same tissue?
3. Is the dentate ketone effect attributable to GIRK, KATP, Kv7 or another site when fuel use and pH are held apart?
4. Which comparison can test metabolic improvement without mistaking reduced output for preserved energy?
