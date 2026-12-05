# Tideglusib and GSK-3: reviewed corrections of 2026-12-04 (external report MDT_28)

Research use only. Not medical advice. No dose, concentration or exposure figure appears here, and nothing here is guidance for any individual.

**Basis.** An external exploratory report on GSK-3β, lithium and tideglusib was checked by Strategy Lead against its sources on 2026-12-04. This note records only the checked corrections and says which were already in the cards. It reads no primary full text of its own and carries no read receipt; the Fig. 7c values are the ones already recomputed in [ADV-325/326](../../advisor_pilot_20261113/brainstorm_20261116/adv325_gsk3_phosphosite_census_sci_20261128/COMPARISON_ADV326_ADV325_SCI_20261128.md). The full report stays private. The lithium side of this question is in [the lithium note](../lithium/reviewed_delta_20261204.md).

## Already in the cards (not re-written)

- Fig. 7c is one representative blot, pSer9 signal lower in Wwox-null than +/+ in the three regions, Ser9 an inhibitory site on GSK3B itself and not a substrate readout, age P20 in the legend against P14 in Methods (tideglusib checkpoint entry, 2026-11-28).
- Lithium's seizure effect is present in all three genotypes including wild type, so a missing wild-type arm is not the card's premise (same entry, Cheng 2020, PMID 32000863, Fig. 7d).

## Added by this check

| Item | Source line | What it shows | Limit |
|---|---|---|---|
| Fig. 7c ratios, mouse brain, one blot per genotype and region (P20 per legend) | Cheng 2020, PMID 32000863 (DOI 10.1186/s40478-020-0883-3), Fig. 7c; ADV-325/326 | Derived KO/WT of pSer9 over total GSK-3β: 0.441 cerebellum, 0.491 hippocampus, 0.542 cortex. Printed pSer9 and total values (KO/WT, in order cerebellum, hippocampus, cortex): pSer9 1.3/2.7, 2.0/3.6, 2.5/3.9; total 2.4/2.2, 2.6/2.3, 2.6/2.2. The β-actin denominator cancels in the ratio of ratios. The sign is lower in all three regions. | The ratio is derived, not printed. One lane per combination gives no between-animal or between-experiment variability, no absolute occupancy, no catalytic activity and no sign for any cell population. The 45% and the hypothetical denominators in the external report are examples, not measurements. |
| Fig. 7d group sizes (PTZ versus PTZ + LiCl, behavioural stage score) | Cheng 2020, Fig. 7d | WT 12/8, heterozygous 12/12, KO 6/7. The curves show lower scores in the controls too. | The figure alone does not give a reliable genotype × treatment interaction, GSK-3 engagement, WWOX specificity or an effect on spontaneous seizures. The rubidium reading across studies is a control hypothesis with no shown equivalence in one preparation. Sedation and hypothermia are compatible explanations to test, not measurements in the study. |
| Tideglusib and a second target | Primary paper PMID 42717869 | The primary work also characterises NatA as a pharmacological target. | This weakens an exclusive GSK-3 attribution and is set against the dossier's engagement note without assuming the off-target matters in WWOX. Tau, β-catenin, DVL, MYC and myelin signals come from different models and levels. The two directions by cell line are a testable hypothesis, not a verdict by counting signs. |
| Re-analysis and design hypothesis | external report | A percentage interaction on the log scale is a different estimand from an additive interaction. The model does not justify its coefficients of variation in the knockout, the effective power of repeated measures or independence from earlier challenges. | Agreement between two drugs would not by itself identify the molecular cause. These simulations support no outside commitment. |

## What this does to the decision, and what it does not change

- **Does:** where text says "ratio indeterminate in the published blot" or "wild-type arm absent", replace it by the derived ratios and the group sizes above, kept apart from any judgement on mechanism. NatA is recorded as an alternative explanation to discriminate. To update the priority later, look first for existing observations that measure the sign on a defined substrate in the same WWOX cell type and stage.
- **Does not change:** the tideglusib row's question (which way GSK3 activity needs to move) or its conditional status, the research slot or the decision to request an outside test. The current data change neither.
- **Not claimed:** that WWOX loss raises or lowers GSK-3 catalytic activity in any cell type; any exposure or regimen.

## Qualifier repairs applied to the public card, 2026-12-04 (ADV-481, from the blind read ADV-477)

Research use only. Not medical advice. No dose, concentration or exposure figure of any drug appears in this section.

| Card sentence changed | What it says now, and its source | Label |
|---|---|---|
| Wang 2012: Tau S396/S404 phosphorylation changing with WWOX "in SH-SY5Y cells only" | **Error corrected.** Wang 2012 (PMID 22193544, PMC3354054) Fig. 4b legend: GST-WWOX pre-incubated with recombinant His-GSK3β, Tau and ATP, reactions read by western blot of Tau, pTau S396 and S404; both sites fall as the amount of GST-WWOX rises (cell-free). Fig. 4c: WWOX overexpression in SH-SY5Y cells lowers S404 and S396, not S422. Fig. 1d (text): WWOX RNAi in SH-SY5Y cells raises pTau S396. Fig. 2e: binding in mouse brain extract by immunoprecipitation. A text search of the full text for mouse, mice and brain (2026-12-04, held PMC XML) found no Tau phosphorylation measurement in animal tissue. | DIFFERENT from the earlier card text |
| Fig. 7c ratios | "About 0.44, 0.49, 0.54" with the rounding range: printed values have one decimal, so the ratios may lie between 0.40 and 0.49, 0.45 and 0.53, 0.50 and 0.58 (recomputed from the printed values, KO over WT, pSer9 over total, per region; mouse brain, one lane per genotype and region). Only "lower in all three" is robust. Legend: postnatal day 20 and "representative of four independent experiments"; Methods: postnatal day 14. Both are re-read in the held PMC XML (PMID 32000863, Fig. 7 legend; Western blotting Methods) and left unreconciled. | numbers unchanged; qualifiers added |
| "The primary tideglusib study also characterises NatA" | "A 2026 biochemical study (Deng et al., PMID 42717869) reports tideglusib inhibiting NatA, in yeast enzyme and cells and in the human enzyme in vitro" (abstract level; it is not the primary GSK-3 study). | which paper |
| "An adult mouse study found no acute EEG improvement and more delayed injury after local exposure" | Engel et al. 2018 (PMID 30237424, held PDF and text; Fig. 4a and 4b captions re-read): adult male C57Bl/6 mice, status epilepticus provoked by intra-amygdala kainic acid; tideglusib (NP12) or a second GSK-3 inhibitor (NP103) given into the brain ventricle before the challenge; n = 10 per group; total seizure power over the 40-minute recording "similar" between vehicle and the two inhibitors (Fig. 4a); more neurodegeneration in the ipsilateral hippocampus at 24 h with either inhibitor (Fig. 4b). Injury counts read from a graph; free brain exposure not measured. | closed against the primary |
| "one lane per genotype and region" | Adds that the legend calls the blot representative of four experiments and that only this blot is quantified. | clarity |
| "defer pediatric WWOX trial priority", "Clinical position unchanged", "Research slot above ..." | "No clinical use or trial is proposed here"; the research order moved to a sentence that points to the internal decision note and says it is not about use. Codes ADV-322, IT44 and DisMech now carry a gloss. | recommendation reading replaced |

The corrections table above is unchanged.

## Second repair round, 2026-12-05 (ADV-492, from the second blind reading ADV-488)

Research use only. Not medical advice. No dose, concentration or exposure figure of any drug appears in this section.

| Item (ADV-488) | Status | What the card says now, and its source |
|---|---|---|
| T1 (first rank) | SETTLED against the primary | Engel 2018 (PMID 30237424, held PDF and text, Fig. 4a and 4b legends and Results re-read on 2026-12-05): tideglusib and, separately, a second GSK-3 inhibitor were given into the brain ventricle before the challenge; vehicle, tideglusib and second inhibitor, n = 10 per group (legend); total seizure power over the 40-minute recording similar to vehicle with either inhibitor (the text: "Neither Tideglusib nor NP103 had a significant effect on seizure severity"; the legend's Fig. 4a carries a "*p < 0.05" definition that the text does not use for a drug effect, so the text is followed); neurodegeneration in the ipsilateral hippocampus at 24 h higher with either (legend: *p < 0.05 and **p < 0.01, two-way ANOVA with Fisher's post hoc test); injury counts read from a graph; free brain exposure not measured. The first repair round had worded it as if the finding belonged to tideglusib alone. |
| T2 | APPLIED | The bare codes IT44 and ADV-481 left the card: "two earlier wordings were corrected after source checks on 2026-11-28 and 2026-12-04 … the corrections are in the linked reviewed note"; the second correction note uses "a source check on 2026-11-28". The codes stay here and in the section above. |
| T3 | APPLIED | Both cells now say that the figure prints pSer9 and total GSK3B each as a ratio to β-actin and that the pSer9-to-total ratio is derived (Fig. 7c legend: "the numbers depict the ratio of phosphorylated or total GSK3β to β-actin protein level"). |
| T4 | APPLIED | "dose-dependent" replaced by "falling as the amount of WWOX protein rises" (Fig. 4b legend, cell-free assay). |
| T5 | APPLIED | "the corrected human denominator and decision arithmetic" removed; the decision audit "places the measurement of basal GSK3 activity ahead of an experiment on steroid replacement (restoring a missing steroid)". The wording is the card's gloss of the audit, which was not re-read here. |
| T6 | APPLIED | "GSK3α and GSK3β" for "α/β"; "pentylenetetrazol (PTZ, a chemical convulsant)" glossed at its one remaining use. |
| T7 | SETTLED from the held ADV-214 preregistration and sweep script | Corpus: tabular files (.xlsx, .xls, .csv, .tsv, tabular .txt) under the held supplement, figure, reach-audit, deepening-download and proteome folders; strings: GSK3A, GSK3B, MAPT and upstream-regulator and substrate gene symbols, Tau and GSK3B phosphosite strings (for example S396, S404, Ser9, Tyr216), whole-token, case-insensitive; date 2026-11-24; 121 files with a hit across 37 studies and 3 non-study folders, every WWOX-deficient one opened by hand; the phospho-term token was too loose and was not relied on. The card carries the corpus, a short string list and the date; the full list stays in `advisor_pilot_20261113/brainstorm_20261116/adv214_gsk3b_tau_held_tables_sci_20261124/PREREG_ADV214_SCI_20261124.md`. Not re-run in this round. |

The Fig. 7c numbers (0.44, 0.49, 0.54 and their rounding ranges) and the Deng 2026 sentence were not changed; they reproduced in ADV-488 and in the earlier recompute (`ADV-481/LOG_fig7c_ratio_ranges.txt`).


## 2026-12-05 · internal clauses removed from the register line (ADV-546)

Research use only. Not medical advice. The public card printed two internal working-log clauses: "(internal decision note ADV-322)" and "the string list is in the internal ADV-214 record". Both were removed from the register line; the finding, its date and the search scope of the held-table negative (tabular files, symbols searched, 121 files with a hit across 37 studies, every WWOX-deficient one opened by hand; figures, PDFs and prose not searched) are unchanged. The generator now also removes such a clause by rule (`strip_internal_parentheses`). Earlier sections of this note are not edited.
