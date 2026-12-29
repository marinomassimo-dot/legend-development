# Which signal predicts a slowdown in firing?

Cycle 188 · Public mouse evidence only. Independent research with Keplero, SCI_CODEX and Galeno. Explore First tested whether an apparent reserve signal could be a feature of cell identity or channel kinetics. Targeted results, tables and code checks only. Atlas par-sc186 unresolved at 2cd4d2b26b09cb9f088e54b18d0bb6d360a273fe. Direct fallback [cycle 187](timing187.md), revision c4a916f23.

**Decision.** Deprioritize the creatine kinase ratio as a predictor of slowing during sustained input. Preserve the separate hypothesis about recovery between trains. Prioritize a within-type check of Cacna1g in SST. Kv3.2 is informative for visual cortex but its predictive advantage does not generalize to motor cortex.

## 1 · What is actually measured?

**Endpoint.** [Meng et al., PMID 42894700, Fig. 1A, methods, Tables S1 and S5](https://pmc.ncbi.nlm.nih.gov/articles/PMC13676982/) estimate adaptation from a fitted firing-rate curve as one minus final divided by initial frequency. Higher values indicate greater slowing. The files call the measure AI. The paper calls it dAdap. It describes a continuous input. Failure to sustain firing to the end and recovery on the next input are different outcomes.

**Selection.** The public [visual cortex code, lines 640–653](https://github.com/johnhongyumeng/Patchseq/blob/main/EphysCode/Allen_V1_getrheo_09262025.py#L640-L653) includes a cell check on maximum spike count and a last-spike filter beyond 0.8 s. The [motor code, lines 650–666](https://github.com/johnhongyumeng/Patchseq/blob/main/EphysCode/Allen_M1_getrheo_no1stAP_06062025.py#L650-L666) uses 0.5 s, a different duration and additional sweep restrictions. The exact executed versions are unconfirmed. Cells with early failure can be excluded. Retain the fraction of failures in functional comparisons.

**Linkage.** Exact RNA identifiers connect all 4,435 samples in the June [mouse Patch-seq count and metadata archive](https://data.nemoarchive.org/other/grant/AIBS_patchseq/transcriptome/scell/SMARTseq/processed/analysis/20200611/) from [PMID 33186530](https://pmc.ncbi.nlm.nih.gov/articles/PMC7781065/). The newer metadata link in the article did not resolve here. We join by trimmed type labels, never by row number. Expression for the 10 PV and 21 SST types covers 888 and 1,824 samples. The filtered adaptation table represents 144 and 625. These sets are not equivalent, even at matching labels. Only the aggregate type means are linked. [Analysis inputs](patch188.tsv).

## 2 · Does a reserve marker predict adaptation after accounting for class?

**Kinase prediction.** In the 31 visual types, the donor-weighted log2(Ckb/Ckmt1) correlation with adaptation changes from −0.288 to +0.147 after subtracting the PV or SST mean from both measures. Holding out one type at a time, adding this ratio to a class intercept worsens root mean squared error (RMSE) from 0.157 to 0.164. Independent exonic RNA from [GSE115746](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE115746) matched by the same labels gives correlations of −0.655 and −0.072, RMSE 0.163. The phenotype labels are reused. The result does not test PCr loading, turnover or a Wwox-dependent change. [All fits](fit188.tsv).

**Channel prediction.** With the same reaggregated RNA Kcnc2 reduces RMSE to 0.142 while Kcnc1 gives 0.163. Using the published filtered expression instead, Kcnc2 reaches 0.141 and Kcnc1 0.161. The improvement with Kcnc2 persists after separately removing any one visual type and repeating the entire prediction (gain 0.010–0.021). Restriction to types represented by at least five measured cells yields 0.152 versus 0.161. Expression features are exploratory, screened on the same limited types. [Omission audit](stress188.tsv).

## 3 · Does the result transfer?

**Regional reversal.** In 27 motor types, leave-one-type-out error is 0.171 for class alone, 0.176 with Kcnc2 and 0.151 with Kcnc1. Transferring just the visual Kcnc2 slope and refitting motor class intercepts while withholding each test type worsens error to 0.204. Kcnc1 gives 0.154 under the same test. This is a partial transfer check across different recording protocols and type taxonomies. It is not a test of a completely frozen external model. [Transferred slopes](transfer188.tsv).

**SST alternative.** In the published tables, Cacna1g alone reduces SST RMSE from 0.180 to 0.157 in visual cortex and from 0.195 to 0.165 in motor cortex. The gain remains positive after each of 21 and 18 single omissions respectively. It also persists in the alternate visual table excluding onset bursts (0.155 versus 0.180). In PV the same marker worsens prediction in both regions. A T-type current may amplify the initial rate and make the fractional decrease look worse without reducing final rate. Test the initial and final absolute rates and within-type residual association before interpreting this as fatigue. The paper already discusses low-voltage calcium channels.

## 4 · Mechanism and compound consequences

**Repolarization.** [PMID 11124984, Table 1 and Fig. 10](https://pmc.ncbi.nlm.nih.gov/articles/PMC6773003/) reports lower steady/initial firing in deep fast-spiking cells after Kv3.2 loss (0.85 to 0.71) and earlier second-spike failures. The 40 versus 10 s comparison is conditional on failure, as some controls lasted the full minute. Superficial cells differed. This is a causal alternative to depletion, outside WWOX. Distinguish voltage recovery from ATP by tracking the second spike, local energy and downstream inhibition per spike.

**Exposure and drive.** [PMID 38266642, Fig. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC10897515/) gives an AUT00206 firing comparison in a Kcnc1 variant model, not WWOX or a fuel pair. [PMID 27512022, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5102305/) reports a change of retigabine-sensitive firing and threshold in neonatal motoneurons. The study's index is not interchangeable with dAdap. Retain AUT00206 plus pyruvate and retigabine plus βHB on hold. Separate fixed stimulation from stimulation matched to the new threshold. Keep creatine plus pyruvate conditional on measured reserve recovery rather than slowing alone.

## Reproduction

[Hashes](patch188.sha256) · [ingest](patch188.py) · [prediction](fit188.py) · [sensitivity](stress188.py). Rename the [count archive](https://data.nemoarchive.org/other/grant/AIBS_patchseq/transcriptome/scell/SMARTseq/processed/analysis/20200611/20200513_Mouse_PatchSeq_Release_count.v2.csv.tar) to counts.tar, [June metadata](https://data.nemoarchive.org/other/grant/AIBS_patchseq/transcriptome/scell/SMARTseq/processed/analysis/20200611/20200625_patchseq_metadata_mouse.csv.tar) to metadata_june.tar, [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13676982.1/mmc2.xlsx) to v1.xlsx and [Table S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC13676982.1/mmc6.xlsx) to m1.xlsx. Optional third argument is the [cycle 184](partners184.md) cache after exon184.py. Donor means weight each mouse equally, with per-cell and pooled-count alternatives. Individual expression predictors use log2(1 + CPM) for the reaggregation. The kinase ratio uses positive class means without offset. V1 and M1 published columns use the authors' scales. Linear least squares with type held out and residuals computed by leverage. Reference expression from ALM is paired to the visual endpoint as a sensitivity check only. No human data or treatment claim.

```sh
python3 patch188.py "$CACHE" "$OUT" "$REFERENCE_CACHE"
python3 fit188.py "$CACHE" "$OUT"
python3 stress188.py "$CACHE" "$OUT"
```

## Next questions

1. Does the Cacna1g association persist within motor SST types in the underlying single-cell features?
2. Can spike widening, early bursts and persistent firing be separated in the same cells?
3. Does the kinase ratio contribute independently after matching cell type and donor?
4. Which channel or energy comparison survives changes in measurement, and how should a combination be assessed?
