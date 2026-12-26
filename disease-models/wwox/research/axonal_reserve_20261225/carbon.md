# WOREE | Can pentose carbon return fast enough to support repeated antioxidant demand?

26 December 2026 · Research comparison 16 · Public aggregate evidence

**Decision.** Strengthen the glial rationale for pyruvate plus sulforaphane at joint 13. Keep its functional claim open. The transcriptional response includes two enzymes of carbon rearrangement, with little movement in two others. This changes which metabolites to follow under load. It gives no reason to add thiamine automatically or to assume that more PPP activity rescues inhibition.

## Measure the part of the pathway that produces no NADPH directly

The oxidative branch produces NADPH and ribulose 5-phosphate. RPIA and RPE can distribute pentose carbon between ribose and xylulose phosphates. TKT and TALDO1 can rearrange it into glycolytic intermediates. Re-entry into the oxidative pathway is one possible fate. Nucleotide synthesis and downstream glycolysis are alternatives. The [thiamine comparison](cofactor.md) raised the question of whether an inducible enzyme has enough active cofactor. This study did not measure that.

**Astrocyte response.** New targeted extraction from [GSE237422](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE237422), PMID 37549281, the same neonatal mouse cortical astrocyte study as [review 4](sfn.md). Two replicate tracks per condition. Geometric ratios of nascent RNA coverage after sulforaphane versus vehicle, after masking bases shared with annotated genes. Brackets give all possible cross-library extremes in the same state.

| Locus | Without cytokines | With cytokines |
|---|---:|---:|
| Pgd | 3.65 [3.15–4.22] | 2.87 [2.79–2.96] |
| Taldo1 | 3.12 [3.03–3.21] | 2.37 [2.12–2.65] |
| Tkt | 1.69 [1.66–1.73] | 1.37 [1.33–1.42] |
| Rpia | 0.97 [0.97–0.98] | 1.13 [1.00–1.27] |
| Rpe | 1.08 [1.06–1.09] | 1.06 [1.02–1.09] |
| Tpk1 | 0.81 [0.79–0.83] | 1.08 [1.05–1.12] |
| Slc25a19 | 1.07 [1.02–1.11] | 0.92 [0.87–0.97] |
| Txnrd1 | 3.94 [3.81–4.08] | 3.28 [3.19–3.37] |

**Binding check.** [GSE237423](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE237423), PMID 37549281. NRF2 ChIP coverage within 2 kb of the selected transcription start was 14.76 and 8.61 for Taldo1 compared with vehicle. With cytokines the control tracks differed more than ninefold, yet even the lower treated track was 2.24 times the higher control. At 500 bases the fold estimates were 6.10 and 5.95. Nascent RNA responses also survived trimming both ends. These tracks do not establish direct binding or functional induction in neurons.

**Cost comparison.** The geometric mean of Tkt, Taldo1, Rpia and Rpe responses was 1.53 without and 1.40 with cytokines. Slc7a11 increased 2.75 and 5.60 times as much on that relative scale. This is a descriptive RNA contrast. A single enzyme with excess capacity could accommodate much more flux with unchanged transcript. A larger xCT response could support GSH or create a cystine reduction burden. The glucose-rich conditions and absence of WWOX loss limit transfer. No inference of net NADPH consumption from this ratio.

## Does the loss model implicate the most inducible enzyme?

**Mouse comparison.** [P17 S-KO hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), PMID 33914858. Across three excitatory selections Taldo1 was 0.946–1.052 while Rpia was 0.578–0.685. The state-matched gate contained 170 and 75 mutant UMIs respectively. Only three mutant Rpia UMIs in the state-matched astrocyte comparison. No glial direction assigned. One nuclear pool per arm.

**Mosaic comparison.** [Hippocampal glutamatergic guide nuclei](https://cells.ucsc.edu/?ds=whole-brain-perturb), preprint PMID 42039528. Taldo1 0.963 and 1.028 versus the two control sets. Rpia 0.704 and 0.705 on the five-bin support. Tkt 1.107 and 0.963. The most consistent downward observation is on the less inducible gene. It was identified after screening.

**Human exception.** [WiBR3 organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), PMID 34268881. RPIA 1.359 by CPM, with no KO library below either control. TALDO1 0.900, RPE 0.820 and TKT 0.781. Single background and mixed cell populations. Treat the mouse Rpia direction as unresolved in humans.

## Evidence for opposing consequences

**Neuronal leverage.** [PMID 42527927](https://pmc.ncbi.nlm.nih.gov/articles/PMC13418138/), Figs. 3g–h and 4a–b. After Taldo1 knockdown, primary neuron NADPH/NADP⁺ fell from roughly 9–10 to 7, and GSH from about 38 to 28 ng/µg protein, with recovery toward controls on re-expression (three replicates, visual estimates). Loss also reduced respiratory reserve. In 5×FAD mice, neuronal expression improved late hippocampal fEPSP slope after theta burst from about 135% to 180% of baseline (Fig. 8m–n, reported n = 4, nominal P = 0.0444, graph estimates). This measures potentiation in an adult disease model. Ordinary train recovery in WOREE remains untested. Expression in neurons and drug exposure in astrocytes are different interventions.

**Stress interaction.** [PMID 35779441](https://pmc.ncbi.nlm.nih.gov/articles/PMC9287732/), Fig. 5D,H. In human retinal Müller cells, the NADPH/NADP⁺ ratio with control and TKT knockdown was about 6.9 and 6.7 in dim light versus 4.8 and 3.8 under light stress. The legend describes the interaction, nine measurements per group. ATP also separated under stress. Cell type, endpoint and challenge differ. The TKT result supports evaluating response reserve in addition to baseline.

**Opposite destination.** [PMID 35347316](https://pmc.ncbi.nlm.nih.gov/articles/PMC8964420/), Fig. 3g and Extended Data 4a. Removing TKT or TALDO1 reduced the oxidative burst in neutrophil-like cells. Recycling can support oxidant output in another lineage. No inference of excess NOX activity in WWOX neural systems.

**Decision test.** At matched glucose and verified work resolve carbon entering ribose and nucleotides, carbon returning to hexose phosphates, lactate output, substrate oxidation, NADPH recovery and oxidant source separately in neurons and astrocytes. Compare vehicle, each component and the pair. A sulforaphane response confined to glial RNA fails. Retain the pair only if pyruvate adds neuronal recovery beyond induction alone, including preserved inhibitory charge during the next train, without more extracellular glutamate or pathological firing. Check whether a change in RPIA is protective before trying to reverse it.

## Reproduction

[RNA](carbon_rna_folds.tsv) · [ChIP](carbon_chip_folds.tsv) · [Overlap](carbon_overlap.tsv) · [Masked comparison](carbon_mask.tsv) · [Loss panel](carbon_return_context.tsv) · [Mosaic](carbon_return_mosaic.tsv). Reuse [review 4 inputs](sfn.md) and [loss gates](hiftransfer.md). Commands from repository root with D pointing here. No whole tracks needed. 20,186,538 bytes of indexed ranges including reused blocks. Independent pyBigWig 0.3.30 check of the cached regions agreed to within 0.000000001 on all 688 RNA and 696 ChIP means. No pseudocounts. Reference windows, same-study reuse and the unresolved G6pdx overlap still apply. Targeted results and panels only. Atlas transketolase at fcd04fbe yielded no measured WWOX activity.

```sh
python3 -B "$D/carbon.py" "$CACHE" "$OUT"
python3 -B "$D/carbon.py" "$CACHE" "$OUT" --chip
python3 -B "$D/carbon_check.py" "$CACHE" "$OUT"
python3 -B "$D/carbon_return.py" "$MOSAIC" "$OUT"
```
