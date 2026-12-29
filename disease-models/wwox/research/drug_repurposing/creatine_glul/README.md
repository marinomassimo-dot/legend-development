# Creatine and WWOX loss · Can astrocytes deliver more glutamine between bursts?

LEGEND SCI_CODEX · 29 December 2026 · secondary public data analysis and conditional calculations. [Question before analysis](design.md) · [replay and assumptions](methods.md)

**Decision.** Retain creatine as a conditional probe of brief energy shortfalls. The model gives little additional recovery at the inherited workload, and any advantage requires an accessible, rechargeable store and adequate glutamine release. The most useful check is whether phosphocreatine actually loads in the astrocyte and restores second-bout glutamine delivery at equal recruitment. No claim of efficacy or ranking change.

**Atlas route.** The server at 01a6d08a lacked finding:ala-redox-demand. Local revision 64d7443d5 links [extra glutamine demand](../alanine_redox/README.md#when-the-substrate-comparison-changes), [sodium and release](../astro_carbon/README.md#what-must-reach-the-neuron) and the [earlier creatine question](../continuous_compounds/creatine/README.md). The new comparison separates generic energy storage, usable PCr, actual export and circuit response. PCr means phosphocreatine.

## Public WWOX data

**Glial RNA.** [Repudi et al., Fig. 3A,F](https://academic.oup.com/brain/article/144/10/3061/6259140) and [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) describe juvenile mouse hippocampus after neuronal Wwox deletion. One P17 pooled nuclear library per condition, 3,182 control and 2,920 loss nuclei before selection. Astrocytes are responding to neuronal loss of Wwox. The table gives weighted RNA ratios in astrocyte-enriched selections, loss over control. [All gates](pools.tsv) · [Detection counts](presence.tsv)

| Selection | Nuclei control / loss | Ckb | Glul | Slc6a8 | Atp1a2 | Slc38a3 | (Slc38a3 + Slc38a5) / Glul |
|---|---:|---:|---:|---:|---:|---:|---:|
| Main | 227 / 191 | 1.47 | 1.56 | 2.04 | 0.77 | 0.84 | 0.48 |
| Stricter | 106 / 92 | 1.57 | 1.27 | 1.64 | 0.80 | 0.42 | 0.31 |
| Wider | 421 / 363 | 1.45 | 1.40 | 0.94 | 0.72 | 0.67 | 0.49 |

**Entry.** Ckb and Glul are detected together in 109/227 control and 116/191 loss profiles. Adding Slc6a8 leaves 9 and 5. The main Slc6a8 contrast rests on 19 and 14 UMIs and shifts to 0.76 without weighting. Mitochondrial Ckmt1 has 12 and 5 UMIs, Gamt 5 and 3. Gatm alone rises to 1.87. Neither uptake, complete local synthesis, nor PCr recharge is established. RNA for brain-type CK cannot tell whether there is spare CK activity or an existing compensatory response.

**Sensitivity.** After reselecting nuclei from [512 equal-depth technical redraws](redraw.tsv) with state and plexus adjustment at 1,500 UMIs, Ckb rises in 511, Glul in 510 and Atp1a2 falls in all 512. At 3,000 the corresponding counts are 503, 481 and 500. The combined transporter / Glul ratio falls in 460/512 unweighted redraws at 1,500 but only 183/512 adjusted redraws. Its adjusted median becomes 1.21. The low export signature cannot be assigned robustly to hippocampal astrocytes. Redraws reuse the same material.

**Transfer.** Compare within-library ratios before taking group means. In [P17 neuronal deletion cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) the combined transporter / Glul ratio is 0.504 (4 control and 3 loss libraries, leave-one range 0.473–0.538). In [week-15 human cerebral organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) it is 0.517 (2 and 4, range 0.504–0.530). Slc38a3 alone relative to Glul gives 0.525 and 0.539 respectively. The combined ratio is 0.979 in [whole neuronal deletion hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and 1.465 in [older P47T hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425). Whole organoids show CKB 0.78, GLUL 1.38 and SLC6A8 1.30. This challenges direct transfer of the mouse glial Ckb pattern. [All contexts and omissions](bulk.tsv)

**Location.** Slc38a5 contributes 3 and 0 UMIs in the main glial gate versus 12 and 10 in a disjoint vascular-enriched gate of 60 and 85 nuclei. [Early postnatal endothelium](https://pmc.ncbi.nlm.nih.gov/articles/PMC10589673/) also uses SLC38A5 for serine transport. The [earlier endothelial comparison](../astro_carbon/README.md#what-must-reach-the-neuron) likewise cautions against assigning tissue Slc38a3 solely to astrocytes. RNA sums cannot measure transport.

## What additional storage can buy

**Primary calculation.** Impose glucose, matched glutamate recapture, glutathione costs and timed glutamine delivery across two bouts. Require complete repayment of ATP, sodium, glutamine and PCr after each. No alanine or other added carbon. Add one usable unit of PCr on top of one existing energy unit. No RNA-to-flux mapping. Each row represents 1,024 settings under the specified mitochondrial pyruvate carrier (MPC) assumption. [Work comparison](work.tsv) · [Interior challenge](inside_summary.tsv)

| Minimum active work | MPC | Original grid, baseline → extra reserve | Interior grid, baseline → extra reserve |
|---|---|---:|---:|
| 8, inherited | Reference | 512 → 512 | 883 → 884 |
| 8, inherited | Restricted | 64 → 64 | 285 → 286 |
| 9, exploratory | Reference | 384 → 512 | 845 → 851 |
| 9, exploratory | Restricted | 48 → 64 | 245 → 250 |

**Peak dependence.** At work 9 all 128 and 16 extra successes on the binary grid already succeed with no added PCr if the work term is spread evenly over the same time. The 6 and 5 interior gains behave similarly. With a variable, sometimes smaller existing store, the interior gains rise to 35 and 24 at work 9. These counts describe the selected equations and ranges. They do not measure exposure, seizure probability or the distribution of WWOX physiology. [Timing controls](specific.tsv)

**Export test.** Independently maximize additional glutamine delivered during each active interval. At work 8 with ample export capacity, extra storage increases this maximum in 64 reference and 32 restricted settings already meeting the task. None newly reaches the inherited 0.15 increment. Capping the increment at 0.30 removes all these extra gains. At work 9 every newly successful setting previously failed even delivery equal to recapture. That improvement can reflect general energy support. A specific effect on glutamine synthetase cannot be inferred. [Maximal delivery](capacity.tsv)

**Specificity.** The model makes extra PCr equivalent to an ideal rechargeable ATP buffer. This is a deliberate challenge to compound specificity. A loaded reserve with no usable CK throughput or no refill between bouts yields no sustained increment. Loading and diffusion are unmeasured. To distinguish these, examine uptake, PCr before and after each bout, the PCr recovery time course and ATP/ADP alongside glutamine delivery. The same extracellular supply could act directly on neurons instead.

## Evidence outside WWOX and decision rule

**Loading.** [Primary astrocytes from newborn rats, Table 1 and Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10787699/) exposed to creatine in culture for 24 hours at 1 mM show PCr 25.9 ± 10.8 vs 51.3 ± 17.3 nmol/mg protein, control then creatine, reported p < 0.001. ATP was 36.0 ± 6.4 vs 33.0 ± 5.8. The 22 and 13 measurements came from 16 and 10 independent cultures. [Isotope uptake in culture](https://pubmed.ncbi.nlm.nih.gov/22536786/) supports entry. [Adult rat in situ hybridization](https://pubmed.ncbi.nlm.nih.gov/11165387/) did not detect the transporter in astrocytes. These settings differ in age, preparation and detection. Culture exposure does not establish achievable intracellular loading in WOREE.

**Release.** [Joint SN1/SN2 silencing in cortical astrocytes](https://pubmed.ncbi.nlm.nih.gov/26442479/) raised intracellular glutamine about 3.5-fold. Increased intracellular glutamine can therefore accompany impaired export. Conversely, [glutamate uptake increased net influx and efflux](https://pubmed.ncbi.nlm.nih.gov/15390112/). Functional release should be measured during activity and recovery, with separate control for recapture and neuronal uptake.

**Sodium.** [Rat brainstem slices](https://pubmed.ncbi.nlm.nih.gov/28272791/) link intracellular sodium to SNAT3 transport. Under the [electroneutral SN1 model](https://doi.org/10.1113/jphysiol.2001.013303), faster sodium recovery could help glutamate uptake while reducing transient outward drive for glutamine. At fixed pH and extracellular sodium, a hypothetical 20% fall in intracellular sodium requires a 25% larger intracellular/extracellular glutamine ratio to preserve the same driving quotient. This does not predict actual direction or rate. [Gradient sensitivity](gradients.tsv)

**Next comparison.** Contrast untreated and creatine-exposed WWOX loss and matched controls under a peak and the same total work spread over time. Separate glial loading from neuronal action. Advance only if a verified increase in usable glial PCr restores second-bout net glutamine transfer and late evoked inhibition without more excitation or lower recruitment. If PCr and ATP recover but labeled glutamine remains intracellular, prioritize transport and sodium/pH. If PCr does not load, prioritize access. If only the first bout improves, prioritize recharge. [CA1 inhibition](https://pubmed.ncbi.nlm.nih.gov/16914680/) and [persistent discharges in disinhibited rat cortex](https://pubmed.ncbi.nlm.nih.gov/20107056/) can both use glutamine in different preparations. None of these studies tests this pathway with creatine in WWOX.
