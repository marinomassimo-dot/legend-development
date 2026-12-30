# Cycle 315 · A delayed inhibitory effect after excitation

**Working question.** A circuit could recover the ability to fire while inhibition remains elevated after the input subsides. A delayed component of this kind exists outside WWOX. Test the order of transmitter, conductance and useful response before adding a second metabolic intervention.

## 1 · How much can tissue composition hide?

**Bounded mixture.** [Analysis](bound315.py) and [results](bound315.tsv) use the seven [P47T cerebellar libraries](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425). Repeat six shared comparisons from [313](panel313.tsv) before fitting. Replace the cortical reference of [314](ambiguity314.md) with six broad cerebellar profiles. For each of five marker families take four genes. The six cell profiles include both Bergmann glia and other astrocytes. Keep a common scale equal to the geometric mean of the 20 marker folds. Require nonnegative reference weights with a floor of 0.0001, and bound the ratio of each RNA share between arms by B and its reciprocal. Use the same mixture for all fitted genes within an arm. The table shows the smallest worst discrepancy factor allowing such a fit, to bisection precision. All fits may be different.

| B | Markers only | With Nptn and Bsg |
|---:|---:|---:|
| 1 | 1.547 | 1.547 |
| 1.25 | 1.293 | 1.293 |
| 2 | 1.202 | 1.210 |
| 5 | 1.202 | 1.209 |

**Limiting family.** At B=2 dropping vascular markers reduces the marker-only factor most (1.202 to 1.168). With both targets, dropping the same markers takes 1.210 to 1.175. The target increment depends on the donor reference (1.174 to 1.175 versus 1.203 to 1.232). Neither the share bounds nor the fitted changes are measured biology. A poor fit can hide a discrepant target. This weakens a specific inference of neuronal compensation from bulk Bsg. It does not show that the neuronal program is intact.

## 2 · Two donors and three compartments

**Reference check.** [UCSC mouse nervous system, cerebellum](https://cells.ucsc.edu/mouse-nervous-system/cerebellum/), [pinned files](input315.sha256), [calculation](cells315.py), [reference](broad315.tsv) and [subsets](cell315.tsv). Reconciled all 12,276 cell IDs in order and all total counts over 27,998 rows. There are only two donor labels, confounded with age (P19, P25). Each has two samples. Exclude marked outliers and mixed subclass calls from the main comparison. Within vascular or neuronal labels require at least two panel markers and exclude cells also meeting the rival panel, e.g. Cldn5, Pecam1, Esam, Kdr versus Pdgfrb and Rgs5. These are enriched subsets. The inhibitory gate uses Gad1, Gad2 and Slc32a1. The granule panel uses Cbln1, Gabra6, Grm4 and Slc17a7. All comparisons below use means of cell CPM. One immune marker, Itgam, had duplicate symbols and was replaced with P2ry12 before fitting.

| Enriched cells | P19 / P25 cells | Bsg | Nptn | Atp2b2 |
|---|---:|---:|---:|---:|
| Endothelial | 143 / 113 | 25907 / 25991 | 76 / 58 | 0 / 51 |
| Granule | 703 / 1184 | 1031 / 742 | 153 / 130 | 208 / 372 |
| Inhibitory | 138 / 169 | 1365 / 670 | 434 / 210 | 1152 / 488 |

**Compartment separation.** Bsg is concentrated in the endothelial subset relative to granule cells (25.1 and 35.0-fold). The minimum across ages, relaxed detection, outlier retention and both pooled and mean CPM comparisons is 22.9. Inhibitory versus granule Nptn is higher in both donors (2.83 and 1.62), as is Atp2b2 (5.53 and 1.31). Bsg in those neuronal subsets changes direction. These patterns give distinct reasons to verify neurons and vessels separately. This healthy reference cannot assign a WWOX effect, identify Np65, establish colocalization or quantify calcium clearance. The granule and inhibitory groups can contain other types. No regional concentration or brain entry follows.

## 3 · Local competition for transmitter substrate

**Spatial control.** [PMID 19338018](https://pmc.ncbi.nlm.nih.gov/articles/PMC2810457/), rat CA1, Figs. 1C–F, 2 and 5. During coordinated local stimulation with astroglial uptake inhibited, median evoked quantal amplitude in the dendritic layer increased by 33% (five cells). Adding broad transporter inhibition left responses near control (98%, three cells). The gain did not generalize to spontaneous events in strontium. In the anatomical study, the tracer was found with GABA in putative dendritic inhibitory terminals under glial blockade and was not detected around the soma in GABA-positive varicosities. There is no matched perisomatic functional rescue here. Do not equate Pvalb identity with location.

**Time course.** [PMID 38154957](https://pmc.ncbi.nlm.nih.gov/articles/PMC10869154/), male mouse hypothalamic paraventricular nucleus, Figs. 5, 7 and 8. Inhibitory strengthening required uptake and synthesis in pharmacological contrasts. Local transmitter release driven by high potassium also strengthened evoked inhibition, an effect prevented by inhibition of vesicular glutamate transport. In a separate discharge experiment with bath glutamate, six cells averaged 2.58 Hz initially, 3.76 Hz during application and **1.32 Hz ten minutes after washout**. The late fall was absent with GABA-A blockade or broad uptake inhibition, and current injection mimicking excitation did not reproduce it. This directly supports a delayed effect in this circuit. The time-control comparison does not imply normal ATP, physiological glutamate levels, preserved stimulus discrimination or transfer to a pediatric WWOX network. The paraventricular nucleus abbreviation PVN does not identify a parvalbumin interneuron.

## 4 · Intervention comparison

**Trade-off.** Test the response to a second weak input while measuring residual extracellular glutamate, released GABA per arrival, effective native-chloride inhibition and local energy recovery. Distinguish the cost of greater spillover during the first input from delayed inhibitory gain after recovery. Keep somatic and dendritic readouts separate. If inhibition and weak responses normalize before energy, or direct depolarization reproduces the prolonged effect without extra GABA, other explanations take priority. Lower spontaneous firing alone is ambiguous.

**Decision.** Preserve the hold on NAC plus ceftriaxone (medicine). A faster clearance intervention might affect both excitation and the opportunity for local inhibitory strengthening. Neither a reverse effect of glial blockade nor general transfer of the hippocampal findings can be assumed. The prior [plasticity](excursion262.md) and [uptake controls](trade263.md) remain the same evidence. Require an initial clearance defect, an independent reason for NAC, lower net excitation and preserved later discrimination. An already enhanced late inhibitory effect would weaken the rationale for further strengthening by AUT00206 and OV350 (investigational). No new evidence of relevant coexposure.

To reproduce, run cells315.py with the pinned cache and output directory, then bound315.py on that directory from the repository root. All three tables reproduced byte for byte. Explore First connected the spatial control to a delayed consequence in a second circuit. The delivery assessment keeps endothelial RNA separate from exposure. Primary studies were read selectively at the indicated panels. Research comparisons only.

## Next four

1. Does delayed inhibitory strengthening appear in mammalian cortex or hippocampus with intact astrocyte uptake and physiological recruitment?
2. Can one separate an increase in vesicular GABA from a delayed receptor or chloride effect without treating an unchanged paired-pulse ratio as proof?
3. Which inhibitory populations have evidence for uptake capacity at the relevant terminals, and is there support in public WWOX mouse data?
4. Which discriminator separates this delayed mechanism from an adenosine brake and would change the priority of a pair?
