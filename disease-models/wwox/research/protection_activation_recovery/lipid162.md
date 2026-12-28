# Cycle 162 · The early and late effects of retrograde feedback can disagree

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Reject a general excess of 2-arachidonoylglycerol (2-AG) inferred from [161](basket161.md). A weaker initial suppression of inhibition can still last longer. The most useful distinction is between synaptic feedback and downstream vascular effects.

## 1 · Test the direction before invoking a lipid pool

**Transfer.** [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [code](lipid162.py), [inputs](lipid162.sha256), [matched profiles](lipid162.tsv) and [tissue](lipid162bulk.tsv). Run python lipid162.py CACHE AUTHOR_METADATA OUT with [160](anchor160.md) inputs. In hippocampal excitatory guide profiles Dagla is 0.935 (390 guide UMIs), Mgll 0.859 (133) and Abhd6 0.893 (109). Dagla/Mgll is 1.044 (one-litter omissions 0.922–1.201), 1.234 without the extra state indicators. In cortical excitatory profiles 0.891 becomes 0.977, and omitting guide 3 gives 1.007 with state matching. These group-level ratios cannot estimate turnover across cells.

**Region.** Coding DAGLA/MGLL is 1.316 in GSE158681 Syn hippocampus (single-library omissions 1.070–1.620), 0.825 in GSE158682 Syn cortex (0.796–0.870) and the human gene ratio 0.987 in GSE156243 (0.856–1.051). Relative to NEUR in [157](matched157.md), hippocampal Dagla is 0.736 and Mgll 0.559. An increased ratio in tissue can occur with less of both messages. Nuclear and bulk observations from the same P17 study family do not independently confirm a change in lipid supply.

## 2 · Depth and duration

**Termination.** [PMID 26212325](https://pmc.ncbi.nlm.nih.gov/articles/PMC4526356/), Figs 1–2. Selective neuronal or astroglial MAGL deletion prolonged depolarization-induced suppression of inhibition (DSI) in CA1, 13–15 cells from three mice per genotype. [PMID 19501632](https://pmc.ncbi.nlm.nih.gov/articles/PMC2728179/), Fig 9, an ABHD6 inhibitor prolonged half-recovery in fast hippocampal autapses, 35 to 52 seconds in five cells. [PMID 20657592](https://pmc.ncbi.nlm.nih.gov/articles/PMC2970523/), supplement 10, no corresponding decay effect detected in another cortical preparation. [PMID 16452670](https://pmc.ncbi.nlm.nih.gov/articles/PMC6675496/), Fig 2, presynaptic frequency itself changes the apparent recovery in connected pairs.

**Timing calculation.** [PMID 21940435](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371386/), Fig 2, global MAGL knockout and wild type, 9–10 cells from 3–5 mice. Suppression magnitude fell from 32.8% to 20.5% while the time constant rose from 9.5 to 25.6 seconds. [Scenario](window162.py), [table](window162.tsv), [sensitivity](interval162.py) and [corners](interval162.tsv). Run each script with OUT. Taking magnitude as the initial drop and assuming return to zero with a single exponential gives an instantaneous crossover at 7.10 seconds and an integrated crossover at 17.95 seconds. By 60 seconds the modeled deficits are 3.11 versus 4.74 equivalent seconds of fully suppressed baseline output. The 16 corners at one reported SEM either side of each parameter span 2.03–19.41 seconds and a 60-second area ratio of 0.80–2.83. No joint covariance, offset or raw traces were fitted. These are illustrative ranges, not confidence limits or WWOX predictions. Test first output, recovery and integral separately with matched firing.

## 3 · Feedback can end independently of energy

**Timing control.** [PMID 30355625](https://pmc.ncbi.nlm.nih.gov/articles/PMC6596253/), Figs 1–2 and 5–8. In mouse hypothalamus blocking mGlu5 prolonged DSI. A group I agonist preserved early suppression (61.4% of baseline) but left late IPSCs near baseline at 3–3.5 minutes (95.4%, six cells). Presynaptic localization is inferred. [PMID 11918654](https://pubmed.ncbi.nlm.nih.gov/11918654/), abstract, simultaneous group I stimulation enhanced DSI in hippocampal cultures. Separate induction and termination, measure local ATP and match presynaptic trains. This does not identify GRM2, GRM8 or a WWOX energy deficit.

## 4 · An adverse trade-off across time

**Challenge.** [PMID 26668358](https://pmc.ncbi.nlm.nih.gov/articles/PMC4711871/), Fig S9. Synthesis inhibitor DO34 abolished hippocampal DSI and also blocked suppression of excitation in cerebellum. [PMID 34352214](https://pmc.ncbi.nlm.nih.gov/articles/PMC8351909/), Figs 1 and 3. DO34 reduced hippocampal endocannabinoid signalling and prolonged evoked electrographic seizures while preventing severe subsequent tissue hypoxia. A separate hydrolysis inhibitor also reduced hypoxia. [PMID 33468648](https://pmc.ncbi.nlm.nih.gov/articles/PMC7848601/), Fig 4D, neutral CB1 antagonism increased recurrent pathway potentiation from 135% to 189%. Therefore no global blockade is justified by a stronger inhibitory readout alone. Track recurrent excitation, event duration, oxygen and later function together.

**Next four questions.** How strong is the human evidence for local postictal hypoxia? Can changing oxygen rescue function independently of event length? Which downstream comparator best separates perfusion from 2-AG signalling? Would a fuel pair still help when oxygen is limiting?
