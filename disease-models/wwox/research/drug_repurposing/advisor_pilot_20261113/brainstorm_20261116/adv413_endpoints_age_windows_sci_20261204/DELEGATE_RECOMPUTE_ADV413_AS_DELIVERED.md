# Blind recompute of MAP_TABLE_ADV413.md (delegate, 2026-12-04)

Nothing here is medical advice. Counts only, no individual-level record. Sources read: Oliver 2023 XML (Tables 1-3, body, footnotes), Piard 2019 S4 xlsx and body XML, Al-Baradie 2022 HTML, PubMed abstracts for PMID 25411445 and 42721537.

Patient mapping rule for Oliver Table 1: the genotype rows (variants, combination, country, family history, consanguinity, genetic studies) carry 12 entries; entry 9 is shared by Patients 9 and 10 (text: "brothers, Patients 9 and 10"); entries 10, 11, 12 map to Patients 11, 12, 13. Per-patient examination rows carry 13 columns. Class per patient: M = 2, 5; N = 3, 4, 7, 8, 9, 10, 13; X = 1, 6, 11, 12.

## Per-cell results

| cell | my value | table's value | status | rule used |
|---|---|---|---|---|
| Class entries M/N/X | 2/6/4 of 12 | implied | MATCH | count "Genetic combination" entries |
| Class denominators (patients) | 2/7/4 of 13 | 2/7/4 | MATCH | entry 9 counted twice |
| Table 3 genotype 50/33/17 on 12 | N 6/12 = 50.0, X 4/12 = 33.3, M 2/12 = 16.7 | 6/4/2 | MATCH | |
| Same on 13 patients | 7/13 = 53.8, 4/13 = 30.8, 2/13 = 15.4 | 54/31/15 | MATCH | |
| Deceased | 3 of 13 = 23.1% (Patients 5, 6, 8) | 3 of 13, 23% | MATCH | "(dec.)" in age row; body confirms |
| Deaths by class | M 1/2, N 1/7, X 1/4 | same | MATCH | Patient 5 = M, 6 = X, 8 = N |
| Acquired microcephaly | 10 of 13 = 76.9% | 10 of 13, 77% | MATCH | "Yes" in row |
| Microcephaly by class | M 2/2, N 5/7, X 3/4 | same | MATCH | |
| Feeding tube | 11 of 13 (body: "Eleven patients required a gastric tube") | 11 of 13 | MATCH | "Yes" in row |
| Feeding tube by class | M 2/2, N 6/7, X 3/4 | same | MATCH | |
| Feeding problems 85% | 11/13 = 84.6% | 85% | MATCH | |
| Nonverbal | 11 (Patients 6 and 10 single word) | 11; single word 2 | MATCH | string "Nonverbal" |
| Not ambulant | 13 of 13 | 13 of 13 | MATCH | |
| Severe-profound ID | 13 of 13 | 100% | MATCH | all "Profound" |
| Drug-resistant | 12 of 13 = 92.3% (Patient 5 "No") | 12 of 13, 92% | MATCH | |
| Epileptic spasms among seizure types | 10 of 13 (1, 2, 3, 4, 7, 8, 10, 11, 12, 13); body 77% | 10 of 13 | MATCH | token "ES" |
| Syndrome EIDEE | 7 (1, 2, 4, 5, 7, 8, 12) | 7 | MATCH | exact label |
| EIDEE then IESS | 2 (3, 11) | 2 | MATCH | |
| EIMFS | 2 (6, 9) | 2 | MATCH | |
| DEE then IESS | 1 (10) | 1 | MATCH | |
| DEE | 1 (13) | 1 | MATCH | |
| Ketogenic diet | 3 (7, 11, 12) | 3 | MATCH | token "KD"; body "1 of 3 who started" |
| ACTH | 2 (2, 7) | 2 | MATCH | |
| Prednisone/prednisolone | 2 (7, 11) | 2 | MATCH | token "PRED" |
| Vigabatrin | 8 (1, 3, 6, 7, 8, 10, 11, 13) | 8 | MATCH | token "VGB"; body "7 of 10 patients [with ES]" is a different denominator (Patient 6 has no ES) |
| Cannabidiol | 4 (6, 9, 10, 11) | 4 | MATCH | token "CBD"; body "all four ... continued" |
| Facial dysmorphism | 11 yes, 2 NA (Patients 8, 13) | 11 of 11, 2 NA | MATCH | |
| Consanguinity 23% | 3 of 13 patients = 23.1% (3 of 12 families = 25%) | 23% | MATCH | on patients |
| Male 46% (extra) | 6 of 13 = 46.2% | n/a | MATCH | |
| Short stature 54% | 7/13 = 53.8% | 54% | MATCH | |
| Scoliosis 69% | 9/13 | 69% | MATCH | |
| Spasticity 77% | 10/13 | 77% | MATCH | |
| Movement disorder 85% | 11/13 (body "Eleven of 13") | 85% | MATCH | |
| Hypotonia, eye contact 100% | 13/13 each | 100% | MATCH | |
| Age last known range | 1 y 1 m to 23 y 11 m | same | MATCH | |
| Age last known mean | 1272 months / 13 = 97.9 m = 8 y 2 m | 8 y 2 m | MATCH | |
| Age last known median | 6 y 10 m (7th of 13 sorted ages) | 6 y 9 m | MISMATCH (vs recompute; the map table copies Oliver's printed Table 3 and body "6 years 9 months", so the discrepancy is inside the paper) | sorted Table 1 ages |
| Seizure onset range | 1 d to 10 m | same | MATCH | Table 2 |
| Seizure onset median | 34 d = 4.9 wk | 5 wk | MATCH | |
| Seizure onset mean | 840 d / 13 = 64.6 d = 9.2 wk | 9 wk | MATCH | |
| MRI thin corpus callosum | 12 of 13 (all but Patient 6, "dysmorphic CC") | 12 of 13 | MATCH | string "thin CC". Alternatives: 13 if "dysmorphic CC" counted; 11 if "borderline thin CC" (Patient 12) excluded |
| MRI any atrophy | 12 of 13 (all but Patient 11, "very thin CC" only) | 12 of 13 | MATCH | string "atrophy" |
| MRI abnormal WM T2 signal | 10 of 13 (1, 2, 4, 5, 6, 7, 8, 9, 10, 13) | 10 of 13 | MATCH | descriptors "T2 change PVWM", "inc T2 WM", "abn T2 WM", "abn WM signal". Alternative 9 if Patient 10 ("WM inc T2 brainstem dentate nuclei") is excluded |
| MRI hippocampal small/atrophic | 7 of 13 (1, 3, 6, 7, 8, 10, 13) | 7 of 13 | MATCH | "small/tiny/atrophic HiC", "HiC atrophy", "HS" |
| MRI delayed/poor myelination | 6 of 13 (2, 3, 6, 7, 8, 10) | 6 of 13 | MATCH | |
| MRI restricted diffusion | 4 of 13 (1, 3, 6, 8) | 4 of 13 | MATCH | "res diff" |
| MRI cerebellar/vermis atrophy named | 1 of 13 (Patient 3 "mild vermis atrophy"); 2 of 13 name cerebellum or vermis (Patient 7 "abn T2 ... cerebellum" is signal) | 2 of 13 | MISMATCH (1 for "atrophy"; 2 only if the rule is "cerebellum named") | |
| MRI optic atrophy | 7 of 13 (2, 5, 6, 7, 8, 9, 13) | 7 of 13 | MATCH | token "OA"; footnote "OA, optic atrophy" |
| MRI scan age range "9 weeks to 8 years" | earliest scan 15 d (Patient 1), 19 d (Patient 7); latest 8 y | 9 weeks to 8 years | MISMATCH | 9 w is only Patient 12's scan |
| Table 3 literature deceased 38% and other literature percentages | printed values agree with Table 3 (70, 72, 86, 64, 89, 71, 66, 48, 42, 97, 85) | same | MATCH (transcription) | cannot be recomputed from case rows |
| Literature 62 per-case rows | not held | | CANNOT | Table S1 empty |
| KM groups 45+15+15 | 75 | 75 | MATCH | |
| KM thresholds, p = .0085, p = .65 | 5 y <50% vs >75%; 10 y 25% vs >60%; .0085; .65 | same | MATCH | body |
| S4 consanguinity 10/27; SCAR 2/2 | same | same | MATCH | |
| S4 growth 8/31 (26%); height -0.9; OFC -1.8; microcephaly 11/36 (31%) | same | same | MATCH | |
| S4 dysmorphism 15/26 (58%); scoliosis 13/20; feeding tube 13/19 (70%) | same | same | MATCH | printed scoliosis 65% (map table gives 13 of 20 only) |
| S4 not sit 31/32 (97%); walk 33/33, 0/4; speak 33/33, 1/4; delay 35/35, 6/6 | same | same | MATCH | |
| S4 hypotonia 20/29; spasticity 26/32, 2/2; movement 6/18; ataxia 0/20, 6/6 | same | same | MATCH | |
| S4 onset 1.9 months; SCAR "all < 2 years" | same | same | MATCH | |
| S4 resistance 34/36 (94%), 2/4 (50%) | same | same | MATCH | |
| S4 status epilepticus 4/17; hypsarrhythmia 7/28; West 8/34; LGS 5/34; any 13/34 | same | same | MATCH | |
| S4 eye contact 27/34 (80%); fundus 12/24; ERG/VEP 10/20; retinal 7/31; optic nerve 13/31 (42%) | same | same | MATCH | |
| S4 MRI abnormal 27/33, CC 21/33, atrophy 20/33, WM 3/33, cerebellar hypoplasia 0/33, myelination 2/34, polymicrogyria 2/32; SCAR cerebellar hypoplasia 2/2 | same | same | MATCH | row label broader than "atrophy": "Subarachnoid spaces enlargement/cerebral atrophy/wm atrophy" |
| S4 deceased 20/37 (54%); before 3 y 16/20 (80%) | same | same | MATCH | |
| S4 strata 6 patients/2 families; 37/27 | same | same | MATCH | |
| Piard body drug resistance | 19 of 20 (95%) | 19 of 20 | MATCH | |
| Piard body onset 1.6 months, day 1 to 7 months | same | same | MATCH | |
| Piard 20 patients/18 families | same | same | MATCH | |
| Piard premature death 8 of 20 (40%), mean 40 m, 6 m to 8 y 11 m | same | same | MATCH | |
| Piard "19 patients with a value" for onset | not stated in the body | 19 | CANNOT | S1 not among sources |
| Piard S1 nine ages at death, five under 36 months | not held | | CANNOT | |
| ALB 55 of 70 | 78.57% | 78.6% | MATCH | |
| ALB seizure types 50/40/26/23%; SE 8; hypsarrhythmia 18; controlled on one ASM 5 | same | same | MATCH | "of 70" is inferred for the counts |
| ALB quote "no specific single medication or combination is particularly effective" | source: "no specific single medication or combination of ASMs is particularly effective" | quote | MATCH (words "of ASMs" dropped) | |
| ALB 9 + 61 = 70 | same | same | MATCH | |
| ALB 6 families | not in the text | 6 families | CANNOT | tables are images |
| ALB "the 61 include PIA's 20" | Piard rows appear in its Table 3; count not visible | | CANNOT | |
| MIG abstract numbers (5 patients/4 families, 7 families, 4 null, 2 siblings, 8 SCAR12 of 2 families) | same | same | MATCH | |
| ARG abstract (median 3 m, 2-6; 5 focal to IESS, 2 IESS at onset; resistant all; hypsarrhythmia 6; MRI abnormal all; myelination 1; splice variant 5 patients) | same | same | MATCH | |
| "3 of 30 cells" are P | 10 x 3 = 30; D10 row has P in M, N, X = 3 | 3 of 30 | MATCH as written | see code audit on whether D10 meets the P definition |

## Code audit, Table B

- Count of P cells follows from the rows: 3 of 30.
- P is defined as "per-class numerators and denominators printed". Oliver prints per-class denominators (45/15/15) and survival thresholds ("<50%", ">75%", "25%", ">60%"), not numerators. By the table's own definition D10 is nearer Q/T; the deaths-by-class counts (1/2, 1/7, 1/4) come from the 13-patient cohort, not the 75 KM cases. P is overstated.
- D6: the M cell reads "Q (null/null only: possible retinal degeneration)", which describes N; X is "-". Oliver Tables 1-2 carry per-patient ophthalmologic features and OA, so D6 is countable (C) in all three classes under the table's own definition.
- D1 (onset, Table 2), D2 (drug-resistant row, Table 2) and D3 (ID row, Table 1) are also countable per class and could be C; the table gives T/Q.
- D2 M and X "Q": the M text is a phenotype stratum, not a genotype class; the MIG abstract states pharmacoresistance for null/null only, nothing for null/missense, so X "Q" is unsupported by the cited abstract.
- Table B note says "two classes' denominators are 2, 7, 4": three denominators listed (cosmetic).

## Statements the cited source does not support (source words quoted)

1. D9 "age 9 weeks to 8 years": Table 2 lists "15 d: mild perisylvian atrophy" (Patient 1) and "19 d: Fr-Te atrophy" (Patient 7).
2. D9 "cerebellar/vermis atrophy named 2 of 13": Patient 7 reads "abn T2 BG, cerebellum, peduncles, brainstem" (signal); only Patient 3 reads "mild vermis atrophy".
3. D2 "No outcome of any is printed": Oliver body prints continuation counts: "Only 1 of 3 individuals who started the ketogenic diet continued it. In contrast, all four patients who had cannabidiol continued that ASM." Not an efficacy outcome, but a printed persistence fact the table omits.
4. D10 age last known median "6 y 9 m": copies the printed value; Table 1 ages give 6 y 10 m.
5. Table B D10 "P": Oliver words "Probability of survival to the age of 5 years for the double null group was <50%; by comparison, it was >75% for the other two" give thresholds, not numerators and denominators.
6. Table B D2 X "Q": MIG abstract "the phenotype in two siblings carrying a null allele and a missense mutation was intermediate" has no drug-response statement.
7. Table B D6 M "Q (null/null only ...)" is placed in the wrong class column relative to the MIG abstract ("four patients carrying two predicted null alleles ... possible retinal degeneration").
