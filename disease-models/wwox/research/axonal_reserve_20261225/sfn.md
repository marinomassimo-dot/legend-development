# WOREE | Sulforaphane and pyruvate may help different cells

26 December 2026 · Research review 4 · [IDH1 alternatives](idh1.md) · [Research priorities](../resilience_combinations/README.md)

**Decision.** Strengthen the rationale for testing an astrocyte contribution from sulforaphane (SFN). Lower confidence in a direct neuronal PGD rescue. Pyruvate plus SFN remains conditional on metabolic recovery leaving a redox deficit. A new counterprediction is that the glial response could increase the demand for glutamate clearance, especially with cytokines. Compare all four conditions before interpreting any advantage. No clinical efficacy is inferred.

Lookup record · Atlas compound sulforaphane at revision 4803a01b4. Targeted results and figure checks below led to an independent extraction of two public tracks per condition. This is external mechanism evidence. The samples have no WWOX perturbation.

## 1. Does the astrocyte respond at the step of interest?

**Design.** Mouse primary cortical astrocytes derived from P1–3 pups, cultured in high glucose. The study compared vehicle and SFN with or without a subsequent cytokine challenge. The RNA series labels newly produced RNA during the final 30 minutes. We examined [GSE237422](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE237422) and the NRF2 subset of [GSE237423](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE237423), eight tracks per assay. [PMID 37549281](https://pmc.ncbi.nlm.nih.gov/articles/PMC10438385/), Figs. 3–4 and GEO sample metadata. Two labelled biological replicates per condition. These measurements share one study. Replicate numbering does not establish a paired donor design.

| Locus | SFN / vehicle without cytokines | SFN / vehicle with cytokines | What the comparison can address |
| --- | ---: | ---: | --- |
| Pgd | 3.65 | 2.87 | Inducibility of the second oxidative PPP step |
| Me1 | 2.00 | 1.94 | Another potential source of cytosolic NADPH |
| Idh1 | 0.82 | 0.98 | No matching early increase at this locus |
| Gclc | 3.28 | 2.90 | Glutathione synthesis |
| Gclm | 5.23 | 4.56 | Regulation of the first synthesis step |
| Gss | 2.17 | 2.44 | The second synthesis step |
| Gsr | 2.79 | 3.05 | Recycling of oxidized glutathione |
| Slc7a11 | 4.22 | 7.86 | Cystine uptake coupled to glutamate export |
| Slc1a2 | 1.06 | 0.94 | EAAT2 locus, no comparable increase |
| Slc1a3 | 0.93 | 1.16 | EAAT1 locus |
| Slc16a1 | 0.91 | 1.57 | Monocarboxylate transport, direction unresolved |

**PGD signal.** Values are geometric ratios of mean nascent RNA track coverage across gene spans. Every SFN library exceeded every matched-condition vehicle library for Pgd. The smallest cross-library ratios were 3.15 and 2.79. Excluding up to 2 kb at each end yielded 3.65–3.87 and 2.87–2.98. Dividing by the median response of three reference loci yielded 3.57 and 2.63. Nqo1, Hmox1 and Srxn1 increased in both states. The three reference loci vary, particularly Ppia under cytokines. These are sensitivity analyses with two replicates, not confidence intervals. [RNA values](sfn_rna.tsv) · [All ratios](sfn_rna_folds.tsv)

**Occupancy check.** NRF2 ChIP coverage within 2 kb either side of the Pgd start increased 5.06 and 3.77 times. Reference-locus adjustment gave 3.19 and 2.14. For Slc7a11 the unadjusted values were 13.59 and 12.33, adjusted 8.57 and 6.98. The directions survive 0.5 and 5 kb windows for both loci. The apparent Idh1 increase at 2 kb drops below one after reference adjustment. This is scaled local coverage, without an input-corrected peak call, binding-site disruption or measurement of catalysis. [ChIP values](sfn_chip.tsv) · [Sensitivity](sfn_chip_folds.tsv)

**Failed specificity check.** The G6pdx interval is entirely inside two alternative Ikbkg transcript spans on the opposite strand in this annotation. The unstranded tracks cannot support a clean PGD versus G6PD estimate. Slc1a2 and Me1 had partial overlaps. Removing them gave 1.05 and 0.94 for Slc1a2, 2.00 and 1.95 for Me1. No such curated overlaps were detected for Pgd or Slc7a11. Unannotated transcription remains possible. [Loci](sfn_loci.tsv) · [Mask check](sfn_mask.tsv)

## 2. The potential cost appears in a different branch

**Conditional divergence.** With cytokines, the SFN effect on Slc7a11 relative to Pgd rose from 1.16 to 2.74. The ratio of these responses was 2.37, with replicate-number comparisons of 2.62 and 2.14. This does not arise solely from a lower starting Slc7a11 signal. Cytokines raised Slc7a11 coverage 1.70 times in vehicle and 3.17 times with SFN. Conversely, Pgd coverage with SFN was similar across states (0.96). Slc7a11 relative to Gclm moved from 0.81 to 1.72. [Contrasts](sfn_balance.tsv)

**Clearance challenge.** Slc7a11 relative to Slc1a2 changed 4.00 times without cytokines and 8.32 times with them. Against Slc1a3 the changes were 4.56 and 6.75. These are changes in ratios of track signals. They do not measure extracellular glutamate, transporter kinetics or the balance of export and removal. In C6 astroglial cells SFN actually increased uptake and prevented an LPS-associated decrease ([PMID 33079284](https://pmc.ncbi.nlm.nih.gov/articles/PMC11441213/), Fig. 6c–d). EAAC1 predominates in that line. A further explanation is that better redox protection or ion gradient recovery improves uptake without large transcriptional changes.

## 3. Is the metabolic effect transferable?

**A functional distinction.** In independent rat cultures SFN approximately doubled the estimated astroglial pentose phosphate pathway (PPP) rate after 15 hours. The neuronal figure requires care. Both positional glucose oxidation signals decreased, but their difference, the PPP estimate, is marked non-significant. The text describes suppression. We use the plotted statistical comparison. [PMID 22300409](https://pmc.ncbi.nlm.nih.gov/articles/PMC3310304/), Fig. 7A and C, quadruplicate flasks. Near-zero subtraction limits sensitivity. Neither a neuronal decrease nor equivalence is established. The assay does not isolate PGD.

**Developmental boundary.** In 12-day-old rats with provoked status epilepticus, SFN pretreatment attenuated complex I impairment. Roughly 40–46% inhibition remained versus about 60% without pretreatment. The study did not detect a change in seizure behaviour ([PMID 36598650](https://pmc.ncbi.nlm.nih.gov/articles/PMC9984354/), Fig. 3B and Discussion). In another model, hippocampal GSH after kainate status rose from 4.8 to 16.2 nmol/mg protein with SFN ([PMID 34829573](https://pmc.ncbi.nlm.nih.gov/articles/PMC8615008/), Fig. 3B). Tissue GSH cannot tell whether neurons gained reducing power or inhibitory function.

**Why retain pyruvate?** In rat CA1 slices, pyruvate after NMDA washout improved excitatory response recovery at 90 minutes from 5.4% to 53.4% of baseline, five per group ([PMID 20452397](https://pmc.ncbi.nlm.nih.gov/articles/PMC2913700/), Fig. 3). This could also increase excitatory load. In a separate neuronal model adding pyruvate to glucose did not eliminate NMDA-driven oxidant formation ([PMID 19503084](https://pmc.ncbi.nlm.nih.gov/articles/PMC2746760/), Figs. 1–3). Neither study tested the pair.

## 4. Comparison that could remove either partner

**Testable pairing.** With glucose present, compare matched vehicle, SFN alone, pyruvate alone and both. Distinguish prior induction from recovery after activity. Measure neuronal versus glial cytosolic NADH/NAD⁺, NADPH recovery, PGD activity, 6-phosphogluconate, GSH synthesis and recycling. Include a cell-free peroxide control for pyruvate. Verify cellular localization with the astrocytic response intact or absent. Track ambient glutamate, the evoked peak and decay, clearance of a matched external pulse and ATP recovery at equal delivered work.

- If pyruvate restores energy and SFN adds glia-dependent redox recovery and late inhibition over both singles, the pairing advances even without neuronal transcriptional induction.
- If SFN raises ambient glutamate, prolongs clearance or increases pathological excitation, move it down despite higher GSH. A larger xCT RNA signal alone cannot justify that decision.
- If SFN alone yields the same useful recovery, remove pyruvate. If pyruvate alone suffices, remove SFN. Reconsider both if the first response or developmental maturation deteriorates.

In WWOX the [earlier mosaic](pgd.md) measured neurons, not neonatal astrocytes. This external response cannot be subtracted from a Wwox-guide effect to predict correction. The change in research priority reflects a more precise comparison, with no established joint effect or clinical recommendation.

## Reproduction

Python 3.10+ standard library. In this directory use an existing empty OUT and a local CACHE. Run [sfn_blocks.py](sfn_blocks.py) with arguments CACHE OUT and again with CACHE OUT --chip. Run [sfn.py](sfn.py) OUT and [sfn_check.py](sfn_check.py) CACHE OUT. Compare the nine tables including the [RNA](sfn_rna_inputs.tsv) and [ChIP](sfn_chip_inputs.tsv) range hashes. No full coverage tracks are needed. Inputs are the series matrices, 22 loci in [mm10 curated RefSeq](https://hgdownload.soe.ucsc.edu/goldenPath/mm10/database/ncbiRefSeqCurated.txt.gz) and selected indexed ranges from public GEO BigWigs. The reader checks the annotation and metadata hashes and caps each track at 6 MiB. Hashes cover byte offsets, lengths and data in request order.

Use the union span of curated coding transcript boundaries on the primary chromosome, the outermost annotated start for the ChIP windows, base-weighted unzoomed coverage and zero outside represented intervals. No pseudocount. A second reader (pyBigWig 0.3.30) checked all 1,048 region means on the cached byte ranges to within 0.000000001. The calculation is a targeted reanalysis of coverage, distinct from the original publication's count models. Replicate numbers are used for sensitivity only. Sources were checked at the indicated panels, passages and GEO records. Aggregate data only.
