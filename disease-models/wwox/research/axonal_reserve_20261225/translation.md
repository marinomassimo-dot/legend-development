# WOREE | Two checks before moving a compound forward

## 1. Which SARM1 findings already reach human studies?

**Functional benchmark.** In mice exposed to a peripheral neurotoxic insult, the study-specific compound 10 preserved a reported 44.7 ± 12.9% of the lost sensory nerve action potential amplitude at day 9 and 23.1 ± 7.3% at day 15. Genetic Sarm1 heterozygosity and loss gave 33.2 ± 5.2% and 80.4 ± 6.4% protection at day 15 in the genetic comparison ([PMID 33964142, Fig. 5F](https://pmc.ncbi.nlm.nih.gov/articles/PMC8634121/)). These are protection estimates against separate controls, not absolute amplitudes or a measured time-by-treatment interaction. A genetic result can overstate pharmacological recovery. Peripheral conduction gives no estimate of preserved cortical inhibition during repeated activity.

**Why exposure history matters.** [PMID 42156967, Introduction and Fig. 4](https://www.nature.com/articles/s42004-026-02074-8) discusses LY3873862 and NB-4746 as base-exchange inhibitors. Neurite and NAD findings with specific experimental probes raise a concern about subinhibitory exposure. The adverse effect with RO-7529 in mice ([PMID 42380289, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13267061/)) supports checking the declining exposure phase explicitly. This does not assign that effect to a clinical molecule. NB-7, NB-4746 and NB-9402 are distinct designations. Require molecule-specific pharmacology, off-target controls and retained evoked output through recovery.

**Human exposure check, 25 December 2026.** Registry snapshots, a conference abstract and company statements have different evidential weight. No direct pediatric WWOX target engagement or efficacy was verified. The cited observations are context for selecting a mechanistic probe.

| Molecule | Public observation | Boundary |
|---|---|---|
| NB-4746 | [Sponsor](https://nurabio.com/news/nura-bio-completes-73-8m-series-b-financing-and-advances-pipeline-of-sarm1-inhibitors/) reports target plasma and CSF exposure in healthy volunteers. [NCT07369076](https://clinicaltrials.gov/study/NCT07369076) adult ALS, recruiting in the September record. | No quantitative CSF profile verified here. No trial results posted in this record. CSF alone cannot establish axonal inhibition. |
| NB-9402 | The same sponsor announces first human testing of a distinct covalent allosteric inhibitor. | No transferable NB-4746 exposure or efficacy claim. |
| LY3873862 | [NCT05492201](https://clinicaltrials.gov/study/NCT05492201) completed, 84 actual participants. [NCT07883590](https://clinicaltrials.gov/study/NCT07883590) is a separate ALS study, not yet recruiting in the November record. | Neither record had posted results. |
| SIR2501 | [SfN 2026, Sunday PM, pp. 189–190](https://www.sfn.org/-/media/SfN/Documents/NEW-SfN/Meetings/Neuroscience-2026/Abstracts-and-Sessions/Abstract-PDFs/SFN26_Abstracts-PDF-Posters_Sun_PM_final.pdf#page=190) reports 88 healthy participants and 12 treated in an open-label ALS study. | Early conference report. [NCT07765446](https://clinicaltrials.gov/study/NCT07765446) concerns peripheral neuropathy prevention during cancer treatment, a separate question. |
| TNV108 | [Sponsor](https://tenvie.com/news/nov2026-in-conversation-with-ubs-tenvie/) describes peripheral restriction. [European record](https://euclinicaltrials.eu/ctis-public/view/2025-524258-32-00?lang=en) lists early termination on 30 October by sponsor decision. | No inference on the clinical reason or other programs. Poor basis for a central comparator. |

ClinicalTrials.gov API v2 fields checked were overall status, enrollment type, minimum age, update date and hasResults. The [European structured record](https://euclinicaltrials.eu/ctis-public-api/retrieve/2025-524258-32-00) provides the termination reason. Dates reflect records consulted. Results can appear after registry updates.

**Carrier control.** The abstract of [PMID 42575457](https://pubmed.ncbi.nlm.nih.gov/42575457/) reports dissociation between basal NAD transport and resistance to a respiratory insult after binding-site perturbation. Pair the [expression check](decisions.md) with a requirement for direct uptake and function both before and after activity. A static carrier readout could miss the relevant failure. This does not validate any SLC25A51 drug.

## 2. Could creatine kinase affect the response to inhibition?

**Second explanation.** [PMID 16336223, abstract](https://pubmed.ncbi.nlm.nih.gov/16336223/) reports a change in chloride-dependent reversal with CKB manipulations in an expression system and a depolarizing change in GABA reversal after pharmacological CK inhibition in primary cortical neurons. A broad CK inhibitor cannot assign the neuronal effect to CKB alone. Changes in local ATP supply or pump function remain possible. Follow presynaptic work and postsynaptic native chloride separately.

**Prediction checked.** If higher cytosolic Ckb accompanied a coordinated rise in chloride extrusion machinery, Slc12a5 and Atp1a3 should increase in the same comparison. Mouse hippocampal excitatory nuclear data give the following relative RNA estimates. The P17 pattern differs from the mosaic. The small change in Slc12a5 also varies with matching within P17. The predicted common increase fails.

| Comparison | Ckb | Ckmt1 | Slc6a8 | Slc12a5 | Slc12a2 | Atp1a3 |
|---|---:|---:|---:|---:|---:|---:|
| P17 state-matched loss/control | 1.417 | 0.865 | 1.408 | 1.053 | 0.679 | 1.083 |
| Mosaic Wwox/non-targeting | 1.146 | 1.022 | 1.156 | 0.921 | 1.239 | 1.034 |
| Mosaic Wwox/safe | 1.074 | 0.955 | 1.118 | 0.949 | 1.288 | 1.014 |

**Context.** [P17, PMID 33914858](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) has one pooled nuclear matrix per arm. [Mosaic, PMID 42039528](https://cells.ucsc.edu/?ds=whole-brain-perturb) reuses the same 40 mice for both controls, weight 100. In the broader GABA group Ckb and Slc12a5 are 0.996 and 1.015 against non-targeting controls. [Mixed human organoids, PMID 34268881](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) give CKB 0.886 and SLC12A5 1.826, with different cell composition and maturational context. Mouse Ckmt1 cannot resolve human CKMT1A and CKMT1B. No inference about transporter localization, potassium gradients or GABA polarity from RNA.

**A quantitative challenge.** Retinas lacking CKB retained about 5% of control CK activity with little reported difference in flash electroretinograms, while mitochondrial CK was 38 ± 5% higher ([PMID 20445106, Fig. 1B and S9](https://pmc.ncbi.nlm.nih.gov/articles/PMC2889335/)). In the same study, CK inhibition impaired transmission in a different species and synaptic architecture. Mitochondrial location and adaptation could alter dependence. A lower enzyme signal alone fails to identify the relevant synaptic defect.

**A separate chemical candidate.** 20(S)-protopanaxadiol (PPD) bound and stimulated brain-type creatine kinase in vitro according to [PMID 36752334, abstract](https://pubmed.ncbi.nlm.nih.gov/36752334/). [PMID 38661058, abstract](https://pubmed.ncbi.nlm.nih.gov/38661058/) reports increased CK-BB activity and expression in a mouse stress model. Neither abstract establishes selectivity over mitochondrial CK or recovery of evoked transmission. If creatine enters but CK exchange remains deficient, PPD could be compared with creatine and vehicle as a research probe. Before testing a pair, require enzyme engagement, loss of effect with CKB-specific disruption and separate measurements of CKMT1. A response despite loss of CKB redirects to another mechanism.

**How to decide.** At matched axonal firing compare presynaptic ATP/ADP, PCr and inhibitory charge per delivered spike against recovery of postsynaptic GABA reversal and suppression of firing at comparable synaptic input. A recovered presynaptic energy signal with persistent depolarized GABA reversal redirects to postsynaptic chloride handling. A change in chloride with no change in presynaptic energy weakens a presynaptic explanation. Preserve early and late spike fidelity and monitor extracellular potassium. Increased spontaneous pathological discharges invalidate an interpretation of useful functional recovery.

## Replay

From the repository root with D set to this directory, reuse the [public cache](README.md) and the [pinned earlier GEO inputs](resilience.md). See [the table](chloride.tsv) and [input manifest](chloride.sha256). Omitted rows include unavailable or ambiguous gene labels. The omission columns remove one litter at a time in the mosaic only.

```bash
python3 -B "$D/chloride.py" /tmp/wo-mosaic-cache > "$OUT/chloride.sha256"
cmp "$D/chloride.sha256" "$OUT/chloride.sha256"
python3 -B "$D/chloride.py" /tmp/wo-mosaic-cache "$OUT"
cmp "$D/chloride.tsv" "$OUT/chloride.tsv"
```
