# Does feedback limit persistence, and does it preserve later function?

[Protection, Activation and Recovery Sequencing](README.md) · 27 December 2026 · Translational research · Public data only

**Decision.** Measure persistence and subsequent function separately. A feedback mechanism can shorten activation. Showing that it prevents damage or preserves the next response requires another comparison. Retain central noradrenergic regulation as a mechanistic question. The evidence does not justify choosing an adrenergic drug, a combination or a treatment order.

## An active limit can resemble poor endurance

**Arousal under continued input.** Silverman et al. ([PMID 39823324](https://pmc.ncbi.nlm.nih.gov/articles/PMC11740930/), Results and Figs. 1C–G, 2 and 4) reported that in mice the increase in wake probability 60 seconds into two minutes of locus coeruleus (LC) activation averaged 0.25 ± 0.06 of its peak (SEM, eight mice). In the minute after the input ended, mean wake probability was 0.11 below baseline. These are aggregate probabilities. They cannot estimate the time an individual remains responsive or the quality of performance. The other populations with ratios above 0.9 came from earlier experiments, including one with a different duration.

**Feedback evidence.** With repeated activation, noradrenaline release declined. Reducing Adra2a expression in LC noradrenergic neurons attenuated this decline in LC and medial prefrontal cortex and prolonged the waking effect (Fig. 4B–H). The waking contrast used 8 control and 16 knockdown mice, a different stimulation pattern from Fig. 1C and a control from Fig. S1C. Release comparisons had different sample sizes. The study supports partial autoinhibition in mice without Wwox manipulation. It does not show benefit from longer waking or prevention of injury by this feedback. A separate [mouse study, PMID 21037585](https://pubmed.ncbi.nlm.nih.gov/21037585/) also found reversible behavioral arrest under strong sustained activation. Neither paradigm can identify a clinical event.

**Circuit location changes the prediction.** In mice the direction of seizure susceptibility differed between two alpha-2 agonists, with both effects lost after alpha-2A deletion ([PMID 15183527](https://pubmed.ncbi.nlm.nih.gov/15183527/)). Cortical recovery could also depend on a second process. Astrocyte Adra1a loss enhanced arousal-related activity while disrupting resynchronization in mouse visual cortex ([PMID 36997759](https://pubmed.ncbi.nlm.nih.gov/36997759/)). A separate study found an astrocyte-dependent route from noradrenaline to ATP-derived adenosine and presynaptic A1 suppression ([PMID 40373122](https://pubmed.ncbi.nlm.nih.gov/40373122/)). In another region, A2A signaling contributed to wake promotion ([PMID 39419462](https://pubmed.ncbi.nlm.nih.gov/39419462/)). These experiments do not establish a single sequence, or that adenosine implies energy exhaustion. Rapid A1 suppression aided later synaptic recovery in hypoxic mouse hippocampus ([PMID 15837119](https://pubmed.ncbi.nlm.nih.gov/15837119/)). Transfer of that protective effect to ordinary activity or alpha-2A feedback remains open.

**Alternative input.** Restoring orexin receptor signaling in LC reduced wake fragmentation in receptor-deficient mice ([PMID 24382351](https://pubmed.ncbi.nlm.nih.gov/24382351/)). A separate model lacking H1 and orexin receptor 1 retained broadly normal basal sleep and wake patterns ([PMID 19694625](https://pubmed.ncbi.nlm.nih.gov/19694625/)). A rescue in a deficient background cannot establish that partial loss of that route alone would shorten waking.

## Does Wwox loss support a general change in receptor abundance?

**Bulk sensitivity.** Loss/control geometric folds below show unadjusted expression followed by expression relative to the within-library geometric mean of SYN1, SNAP25, SYT1 and MAP2. Reference choice tests sensitivity to tissue composition. It cannot isolate expression in a specific cell.

| Public system, control / loss libraries | ADRA2A | ADRA1A | ADORA1 | HCRTR1 |
| --- | --- | --- | --- | --- |
| [P17 neuronal deletion, hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), 2 / 3 | 1.018 → 1.193 | 0.839 → 0.983 | 0.702 → 0.823 | 0.561 → 0.658 |
| [P17 neuronal deletion, cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), 4 / 3 | 0.918 → 0.905 | 0.790 → 0.778 | 0.810 → 0.798 | 0.633 → 0.624 |
| [Human cerebral organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), 2 / 4 | 0.775 → 1.115 | 2.338 → 3.363 | 0.691 → 0.993 | 0.751 → 1.081 |

**Countercheck.** The range after omitting each single library in turn spans 1 for unadjusted ADRA2A in all three contrasts. The human HCRTR1 and ADORA1 decreases largely disappear or reverse relative to the neuronal panel. HCRTR1 is low in organoids (mean 0.59 vs 0.48 CPM). These systems do not sample LC cell bodies as an identified population. Nothing here resolves autoreceptor abundance or activity in that population.

**Nuclear sensitivity.** In [P17 hippocampal nuclei](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), after matching excitatory-enriched profiles by depth, identity and state, Adora1 was 0.523-fold and Hcrtr1 was 2.098-fold. A stricter identity gate gave 0.460 and 1.746. For Hcrtr1 only 23 and 47 UMIs were observed across all eligible profiles before balancing with the broader gate. For Adra2a the corresponding counts were 6 and 5. Hcrtr1 therefore changes direction across bulk and nuclei with sparse support. Adora1 abundance provides no support for a generalized transcriptional increase of that brake. Ligand availability, receptor localization and feedback strength remain unmeasured.

**Limits.** One pool per genotype for nuclei. The tissue and nuclear mouse comparisons share a study family, and organoids come from one human line. A library omission tests sensitivity, without estimating biological replication. The additional gates are exploratory. Changes in cell sampling, subtype and nuclear versus cytoplasmic transcript capture remain viable explanations.

## The discriminating comparison

| Pattern in a Wwox model against matched controls | Interpretation and decision |
| --- | --- |
| Same time course under comparable initial activation, vigilance and input | Drop the Wwox-specific persistence claim for that condition. |
| Central noradrenaline falls first, late alert performance improves when feedback is reduced, later recovery holds | Supports a limiting feedback contribution. Evidence for protection still needs a damage or recovery endpoint. |
| Longer activation costs later performance or increases injury at comparable cumulative work, and restoring feedback reverses the cost | Supports a protective contribution. Separate effects of altered sleep and pathological network activity. |
| Performance decays with accumulated work, local energy decline comes first, and metabolic correction preserves later output | Favors a resource limitation. Check whether reduced initial work explains the gain. |
| Alertness persists but selective responses fail | Return to [cortical inhibition and signal selection](cortical_gain.md). Separate motor and sensory constraints from the state itself. |

Compare absolute peaks, late output, unassisted recovery and a subsequent response. Analyze natural re-entry separately from uninterrupted maintenance. Match prior sleep opportunity and quantify both total work and the work-matched comparison. Shortening activity can spare resources without an additional protective mechanism. A repeatable time course alone cannot distinguish these possibilities.

## Reproduction and scope

[Script](feedback.py) · [Bulk results](feedback_bulk.tsv) · [Pooled nuclei](feedback_nuclei.tsv) · [Pinned inputs](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv). From the repository root with these public files in place, run `python3 -B disease-models/wwox/research/protection_activation_recovery/feedback.py /tmp/feedback-replay`. Mouse protein-coding TPM uses Ensembl release 92. Human counts are CPM scaled. No pseudocount. Zero-dependent geometric comparisons are unavailable. Other mouse arms and reference panels are sensitivities.

Nuclei require at least 500 UMIs and two or three detected class markers, excluding profiles with two or more markers in a second class. Excitatory markers are Slc17a7, Camk2a, Satb2 and Rbfox3. Match on pooled within-class depth deciles and exact class marker detections. Add Dcx-or-Sox11, Calb1, Prox1, Wfs1 and Grik4 detection indicators for the excitatory sensitivity. Weight stratum means of per-nucleus counts per million by the smaller arm size, giving total overlap weights 790 and 570. Counts and eligible sizes precede matching. No individual-level material or clinical inference.

Atlas revision 44f9548b8, par-persistence and par-gain, separated entry, maintenance and selection. PMID 39823324 provides a feedback precedent while the public RNA test limits transfer. Targeted results and legends for Silverman, abstracts for other experiments, and public matrix reanalysis. No complete new article read. Existing combination priorities remain unchanged.
