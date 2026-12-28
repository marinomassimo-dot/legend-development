# Cycle 122 · What survives alignment and a changing baseline?

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** A substantial apparent restoration of late response after temporal alignment is reproduced by alignment before any pulse. Treat this as a failed rescue control. Timing across different neurons within a trial remains open. Ask whether a response still distinguishes relevant inputs after an intervening event.

## 1 · Compare the immediate and distant references

**Reference.** [Analysis plan](alignment_plan.md) and [results](localref.tsv). Same [public mouse data](https://doi.org/10.48324/dandi.000458/0.230317.0039) as [cycle 120](evoked.md), PMID 37358562. Four mice had 190 stationary trials per period after balancing. Comparing the final recovery third with the first awake third gave a paired median late difference of −348 squared microvolts. Against the last awake third the difference was −191. All four still had lower late signal. With movement judged before the stimulus, comparing final quarters or halves left only three of four decreases. The sign of the central estimate survived. Magnitude depends on the reference. Time and state order are confounded.

## 2 · Give alignment the same opportunity before stimulation

**Sham.** Build a 120–240 ms template from half the awake trials. Pick the best lag within 40 ms on alternate channels within each new trial. Measure signed projection on the other channels, scaled to the template. Swap channel sets and trial halves. [Results](align.tsv) for recovery versus quiet wake gave a median gain from alignment of 0.453 during recovery. Moving the search window 420 ms earlier produced 0.477. Median paired adjusted gain −0.033, positive for two of four, changed to +0.026 using prestimulus movement only. The six anesthetized recordings also had a small negative median adjusted gain. A shared field allows apparent alignment even on held-out channels. The comparison cannot exclude other forms of timing variability.

**Alternative.** [PMID 24748112](https://pubmed.ncbi.nlm.nih.gov/24748112/), Figures 2 and 4–5 and abstract. Layer 6 activation in mice reduces adaptation to repeated whisker input while shifting thalamic relay mode. Improved sustained transmission is not sufficient to predict better learning. [PMID 42581298](https://www.nature.com/articles/s41467-026-76581-6), Figure 6d–f. Reducing thalamic CaV3.1 delayed discrimination learning from 533 to 723 median trials. Systemic T-type inhibition reduced expert discrimination. This challenges any rule to maximize sustained firing at the expense of all bursts. It does not identify a WOREE intervention or a direct HCN2 effect.

## 3 · Can subtype sampling explain the difference?

**Support.** [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [replay](subsets.tsv). Adding subgroup 056 to 053 yielded a kinase ratio 0.640 versus 0.639. There were still only 33 guide profiles on support. The additional subgroup alone had no matched sample. Neither the PV nor SST comparison retained more than one predicted group within the analysis. The near-identical result adds no independent support and cannot demonstrate transfer to another SST subtype.

## 4 · A useful response can decline

**Return.** [PMID 39124100](https://pmc.ncbi.nlm.nih.gov/articles/PMC11314637/), Figures 7–11, auditory task in adults. Standard-tone ERP changed around a target without a matching significant electrodermal difference. Compare a repeated standard after a deviant with the same standard after an equal delay and no deviant. Preserve hits, false alarms and pre-event state. A monotone decrease alone cannot identify habituation.

**Reserve.** [PMID 12059977](https://pubmed.ncbi.nlm.nih.gov/12059977/) linked genetic B-CK loss to impaired habituation. [PMID 16457851](https://pubmed.ncbi.nlm.nih.gov/16457851/) reported protection by creatine in a different rat injury model. [PMID 22081291](https://pubmed.ncbi.nlm.nih.gov/22081291/) tested creatine and pyruvate together in 40 rats across four arms including a tryptophan challenge. Neither ingredient was isolated. Abstract-level evidence. Altered movement can change the endpoint. No incremental efficacy or validated WOREE exposure follows.

**Replay.** Run [alignment.py](alignment.py) on RAW and OUTPUT and [subsets.py](subsets.py) on CACHE and OUTPUT per [cycle 120](evoked.md). The last column of align.tsv compares states once per pair. Its two identical entries per mask are the same comparison.

**Next four questions.** Do the public burst-study tables confirm individual paired losses of discrimination? Can task rule and sensory input be distinguished? Does thalamic channel RNA support a relay hypothesis in a Wwox model? Does the combination literature separate habituation from altered baseline movement?
