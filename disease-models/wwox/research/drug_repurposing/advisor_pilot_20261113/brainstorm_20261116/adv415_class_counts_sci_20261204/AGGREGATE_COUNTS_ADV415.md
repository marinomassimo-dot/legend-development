# AGGREGATE class counts, ADV-415 (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class and class-level counts only: no per-patient row, age, identifier, family or origin detail appears here or anywhere in this folder. No dose, regimen or exposure of any drug. Cell format `numerator/assessed`, `nr` = not reported (NA or blank). Replicate unit in every cell: **one patient** (siblings are separate patients and are not independent: OLI 13 patients, one sibling pair; ALB 9 patients from 6 families, three sibling pairs; PIA S1 20 patients from 18 families). Species: human. Every row of every series is in `SCRIPT_OUTPUT_ADV415_20261204.txt` (produced by `count_class_aggregates.py`; the ALB counts are hand-entered class tuples in that script, recounted by the delegate).

## Identity of the sources (PMID beside every DOI and PMC id)

| Code | Paper | PMID | DOI | PMC | Depth in this act | Locator of the per-patient table |
|---|---|---|---|---|---|---|
| OLI | Oliver 2023, Epilepsia | 36779245 | 10.1111/epi.17542 | PMC10952634 | full text, held PMC XML (`files/fulltext/PMID36779245_Oliver2023_PMC_r2.xml`) | Table 1 (genetics and examination, 13 patients in columns), Table 2 (epilepsy, EEG, MRI free text) |
| PIA | Piard 2019, Genet Med | 30356099 | 10.1038/s41436-018-0339-3 | PMC6752669 | Supplementary Table 1 (`41436_2018_339_MOESM1_ESM.xlsx`), read through the held text conversion and cross-checked by the delegate against the xlsx for four columns | Supplementary Table 1, 20 patients (18 with a genotype printed) |
| ALB | Al-Baradie 2022, Epileptic Disord | 35792847 | 10.1684/epd.2022.1444 | none (Europe PMC N) | held PDF (`PMID35792847_AlBaradie2022_JLE.pdf`), `pdftotext -layout` | Table 1 (clinical, 9 patients) and Table 2 (genetic results); Table 3 (literature, epilepsy only, no genotype) not used |

## Class rules (fixed before counting, stated again here)

- **OLI:** the authors' row "Genetic combination" (Table 1): M = missense/missense, N = null/null, X = missense/null. One cell of the "Genetics" rows has `colspan = 2` and covers two sibling patients: 12 printed cells, 13 patients; class denominators **M 2, N 7, X 4 patients** (genotype entries M 2, N 6, X 4; the authors' Table 3 percentages 50/33/17 are 6/12, 4/12, 2/12, that is entries, not patients).
- **ALB:** Table 2: all nine homozygous; M = "Missense", N = "Nonsense" or "Splice site"; **M 4, N 5, X 0**.
- **PIA S1** (my rule, the paper does not give one; fixed before outcome counting): allele missense = M; in-frame deletion or duplication = I; any other (splice site, frameshift, stop gained, out-of-frame deletion, deletion of exons 1-4) = T. Patient class: **M** both M; **N** both T; **X** one M and one T; **I** at least one in-frame allele (kept apart); **None** no genotype printed. Sizes: **M 5, N 4, X 3, I 6, None 2**. Sensitivity "I counted with N" (N+I = 10) is in the script output.
- The three classes are syntactic (variant type as coded), not measured function.

## The 15 cells of ADV-413 Table B, filled (pooled, patients)

Pooling is done only where the outcome definition is the same in the series that print it: OLI (13), PIA S1 strict classes (12 of 20; the 6 I and 2 None patients are left out), ALB (9). Duplicate check: see section "Duplicate cohorts" below: no patient counts twice.

| ADV-413 cell (domain: outcome as counted) | M | N | X | Series that contribute | Per-series (M / N / X) |
|---|---|---|---|---|---|
| D4 motor: not ambulant (OLI "Walking/ambulant" = No; PIA "Age of walking" = not able; ALB "Ambulation" = No) | 10/11 | 16/16 | 7/7 | OLI, PIA, ALB | OLI 2/2, 7/7, 4/4; PIA 5/5, 4/4, 3/3; ALB 3/4, 5/5, - |
| D5 language: no speech (OLI "Nonverbal"; PIA "not able to speak") | 7/7 | 10/11 | 6/7 | OLI, PIA | OLI 2/2, 6/7, 3/4; PIA 5/5, 4/4, 3/3 |
| D9 imaging: thin or hypoplastic or atrophic corpus callosum named in the free text (not named is not normal) | 5/11 | 14/15 (nr 1) | 6/7 | OLI, PIA, ALB | OLI 2/2, 7/7, 3/4; PIA 3/5, 3/4, 3/3; ALB 0/4, 4/4 (nr 1), - |
| D2 drug response: drug-resistant (status, not a treatment outcome) | 6/7 | 11/11 | 7/7 | OLI, PIA | OLI 1/2, 7/7, 4/4; PIA 5/5, 4/4, 3/3 |
| D6 vision: absent or poor eye contact (PIA text after the field label; OLI "Ophthalmologic features") | 5/7 | 10/11 | 6/7 | OLI, PIA | OLI 2/2, 7/7, 4/4; PIA 3/5, 3/4, 2/3 |
| D8 feeding: feeding tube | 4/7 | 9/10 (nr 1) | 5/7 | OLI, PIA | OLI 2/2, 6/7, 3/4; PIA 2/5, 3/3 (nr 1), 2/3 |

Other pooled rows (same rules): D3 profound developmental delay M 4/7, N 9/11, X 6/7 (PIA grades "profound" versus "severe" or "yes"; OLI all "profound"; the grade is categorical, no instrument); D4 axial hypotonia M 7/7, N 9/11, X 6/7; D9 atrophy named M 8/11, N 11/15 (nr 1), X 4/7. Not pooled (definitions differ between papers): microcephaly (OLI "acquired", PIA OFC at most -3 SD, ALB unspecified), optic atrophy (OLI on MRI text, PIA fundus, ALB clinical row), hypertonia, movement disorder, ERG/VEP, MRI descriptors other than the three above: each is in the script output by series.

**Exact 95% intervals (Clopper-Pearson), pooled cells with assessed at least 3:** D4 not ambulant M 91% [59, 100], N 100% [79, 100], X 100% [59, 100]; D5 no speech M 100% [59, 100], N 91% [59, 100], X 86% [42, 100]; D9 thin CC M 45% [17, 77], N 93% [68, 100], X 86% [42, 100]; D2 drug-resistant M 86% [42, 100], N 100% [72, 100], X 100% [59, 100]; D6 eye contact M 71% [29, 96], N 91% [59, 100], X 86% [42, 100]; D8 feeding tube M 57% [18, 90], N 90% [55, 100], X 71% [29, 96]; D3 profound M 57% [18, 90], N 82% [48, 98], X 86% [42, 100]. Series-level intervals for every cell with assessed at least 3: script output, last-but-one section.

## Contrast M versus N (two-sided Fisher exact, uncorrected; nine contrasts examined, Bonferroni threshold 0.0056)

D2 p = 0.389; D3 p = 0.326; D4 not ambulant p = 0.407; D4 hypotonia p = 0.497; D5 p = 1.000; D6 p = 0.528; D8 p = 0.250; D9 atrophy p = 1.000; **D9 thin CC p = 0.021**. The thin-CC contrast is carried by one series: OLI alone M 2/2 vs N 7/7 (p = 1.000), PIA alone M 3/5 vs N 3/4 (p = 1.000), ALB alone M 0/4 vs N 4/4 (p = 0.029); OLI plus PIA without ALB M 5/7 vs N 10/11 (p = 0.528); with ALB siblings counted as one unit per family (M 5/10 vs N 13/14) p = 0.050; with PIA's in-frame class counted as N (M 5/11 vs N 19/21) p = 0.010. Three of the four ALB M patients carry the same variant, and the ALB cohort is a single-centre series; heterogeneity between series, not a class effect, is an equal explanation.

## Duplicate cohorts (aggregate answer; checked by sex, origin or ethnicity, onset, age at last examination, death status and genotype)

- OLI (13 own patients) against PIA S1 (20): 3 OLI patients carry a genotype string identical to a PIA S1 patient's (the recurrent Q230P homozygous and one recurrent nonsense homozygous); on the strict joint reading (sex AND origin AND onset AND survival status) 0 of the 3 match. Probable duplicates: 0.
- ALB (9 patients) against OLI and PIA: one genotype in common with each series (the recurrent Q230P homozygous); 0 match on sex and origin. Probable duplicates: 0.
- Not checkable: the 62 OLI literature cases and the 61 ALB literature cases (their per-case rows are not retrievable: OLI Table S1 empty in the deposit; ALB Table 3 carries epilepsy fields without genotype); they are known to include published series (ALB's includes PIA's 20), so no sum of this table with those cohorts is made.
- The delegate's independent check agreed (3 genotype-only coincidences, 0 probable duplicates). A coincidence on a recurrent variant is the expected base rate; person identity cannot be proven from the printed fields, only excluded where a field differs.

## Recount of ADV-413 Table B (30 cells = 10 domains x M, N, X)

| Domain | Status in ADV-413 | Status after this act |
|---|---|---|
| D2 drug response | N: Q/C; M, X: C | M, N, X counted, pooled n 7 / 11 / 7 (resistance status only; no treatment outcome) |
| D3 development | Q/C | counted (categorical grade), pooled n 7 / 11 / 7 |
| D4 motor | C | counted, pooled n 11 / 16 / 7 |
| D5 language | C | counted, pooled n 7 / 11 / 7 |
| D6 vision | N: Q/C; M, X: C | counted (eye contact), pooled n 7 / 11 / 7 |
| D8 feeding and growth | N: Q/C; M, X: C | counted (feeding tube), pooled n 7 / 10 / 7 |
| D9 imaging | C | counted, pooled n 11 / 15 / 7 |
| D10 survival | T | OLI deceased at report M 1/2, N 1/7, X 1/4 (follow-up differs by patient, so not a rate); PIA "age of death printed" M 1/5, N 3/4, X 1/3 is a lower bound (NA is not "alive"); ALB death status not assigned; not pooled |
| D1 onset and seizure type | T (p = .65 printed) | not recounted here (numeric ages; cross-class test already printed) |
| D7 sleep | empty | still empty |

Cells with a per-class numerator and denominator from a printed per-patient table: **24 of 30** (D2 to D6, D8, D9: 21 cells; D10 3 cells, OLI-only or lower bound). Cells with none: 3 (D7). Cells printed only as a cross-class test and not recounted: 3 (D1). Of the asked 15 cells, **15 are filled and 15 have pooled n at least 3**; the pooled n of the M column is 7 to 11, never 0 to 2 as before.
