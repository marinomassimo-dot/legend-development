# Riboflavin: source-reviewed wording of 2026-12-05

Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written here, and nothing here guides any individual. Cellular FAD amounts are expressed as a percentage of the control mean, not as amounts.

**Basis.** The card's lead paragraph and question were read cold by an independent reader (ADV-541, `advisor_pilot_20261113/ADV-541/ADV-541_result.md`, section 3.1: one factually unsupported phrase, three sentences without a referent). Each wording below was re-opened in its primary source in the repair window (ADV-542, 2026-12-05) before it was written. This is a dated addition: [flavins.md](flavins.md), [neurons.md](neurons.md), the tables and the dossier are not edited. The disposition (parked), the reopening condition and the next step are unchanged.

## 1 · Identifiers resolved on 2026-12-05 (PubMed identifier converter)

| Short name | PMID | PMC | DOI |
|---|---|---|---|
| Olsen et al. 2016, FLAD1 variants (Am J Hum Genet) | 27259049 | PMC4908180 | 10.1016/j.ajhg.2016.04.006 |
| Niceforo et al. 2021, riboflavin-transporter disorder iPSC motor neurons (Dis Model Mech) | 33468503 | PMC7927654 | 10.1242/dmm.046391 |

## 2 · Wording changed (old, new, source, depth)

| # | Card text before | Card text now | Source and locator (depth) |
|---|---|---|---|
| R1 | "Can new cofactor synthesis and functional recovery reveal a reversible bottleneck despite normal whole-cell FAD?" (programme table, row 11 of `continuous_compounds/README.md`) | "... even when whole-cell FAD sits within the control range, as in fibroblasts from a child with FLAD1 variants (PMID 27259049, Table 3)?" | Olsen, Results ("Analysis of flavin content in the same cell extracts and in blood from S4a and S4b ... FAD, FMN, and riboflavin amounts within the control range") and Table 3 (full text, held XML). **No FAD was measured in a WWOX preparation by this card's sources.** Correction to the ADV-541 template: Table 3 lists cellular FAD for **three** fibroblast lines with FLAD1 variants, not one: about 63% (S1a), 65% (S2) and 86% (S4a, the child) of the mean of the three control line means (recomputed from the printed line means); the Discussion says "within or slightly below the control range in all investigated subjects", and mitochondrial FAD is reduced only in S4a. The sentence therefore names the within-range case, the child, and does not call the pool normal for all. Replicate unit: two lysates per line (Table 3 footnote); one control set of three lines. |
| R2 | "The RNA signal failed independent adult transfer" | "The lower RNA of the riboflavin transporter SLC52A2 and of RFK and FLAD1, the enzymes that turn riboflavin into FAD, seen in juvenile Wwox-deficient mouse hippocampus and cortex and in a human knockout organoid, did not reproduce in adult Wwox P47T mouse hippocampus (GSE215425, five against five animals; two of the three rose)." | Own re-runs on the held GEO files, 2026-12-05 (`advisor_pilot_20261113/ADV-542/LOG_recompute_flavin_discovery.tsv`, `LOG_recompute_flavin_adult_rerun.txt`; the dossier's own loader for the first, ADV-541's independent code for the second). Differences are mean log2(1+value), mutant minus wild type. **Juvenile** (all nine contrasts negative, leave-one-library-out ranges stay negative): hippocampus (GSE158681, 2 wild-type against 3 mutant libraries) SLC52A2 -0.53, RFK -0.55, FLAD1 -1.07; cortex of neuronal deletion (GSE158682, 4 against 3 libraries) -0.46, -0.43, -0.65; organoid (GSE156243, 2 control against 4 knockout libraries) -0.45, -0.45, -0.24. **Adult** (GSE215425 hippocampus, 5 wild-type against 5 P47T knock-in animals; sexes split 2 female + 3 male against 3 female + 2 male; mean of the two sex differences) SLC52A2 +0.089, RFK +0.114, FLAD1 -0.132; omission ranges +0.02 to +0.16, +0.09 to +0.14, -0.32 to +0.05. Wording limit: age, allele, tissue and preparation vary together, and juvenile libraries are few, so "did not reproduce" says the transfer test failed, not that adults lack the change. |
| R3 | "compound-specific neural rescue was limited even in the positive-control disorder" | "In motor neurons from two people with a riboflavin-transporter disorder (PMID 33468503), riboflavin alone closed about one-sixth to one-third of the neurite-length gap (our reading of Fig. 6C); the paper's calcium response was to ionomycin, not evoked activity." | Niceforo, Fig. 6C and legend ("Data are mean +/- s.e.m. of three experiments"), Fig. 7 and legend, Results and Discussion (held HTML, full text). The percentages are the programme's digitisation of Fig. 6C (`neurites.tsv`: line 1 about 32%, line 2 about 17% of the gap between untreated patient and untreated control; control about 145 um on the 0-200 um axis), not printed in the paper; the paper's own words are "partially reversed" and, for calcium, "reaching Ctrl levels". "One-sixth" is 17% and replaces ADV-541's "a fifth", which the 17% does not fit. Two patient lines against one control line; the calcium assay followed ionomycin stimulation (Fig. 7 legend). The first, unattributed word "limited" is dropped because it was the programme's reading. |
| R4 | "Direct WWOX cofactor formation and neural recovery remain open." | removed from the paragraph | Duplicates the question box (cofactor synthesis and functional recovery). No absence sentence is entered in its place. |

## 3 · What this does not change

- The card's verdict (parked), the move-forward question's content and the dossier pages are unchanged; no link was edited.
- Nothing here measures FAD, FMN or riboflavin in a WWOX preparation. The only FAD data are in the FLAD1-variant fibroblasts of Olsen.
- The juvenile mouse tissues are bulk RNA tables with transcript names mapped by the dossier's loader; the RNA contrasts are not protein, enzyme activity or flux.

## 4 · Open, not entered

| Item | Missing |
|---|---|
| The statistics test behind the Fig. 6C bars (non-parametric ANOVA across the three experiments) for riboflavin alone against untreated patient neurons | The figure's asterisks were not read panel by panel here; the card says "our reading of Fig. 6C". |
| Juvenile single-nucleus and adult sex-split contrasts | Already in [flavins.md](flavins.md); not repeated. |

The numeric extractions and the interpretation are original notes. The underlying papers remain with their providers.
