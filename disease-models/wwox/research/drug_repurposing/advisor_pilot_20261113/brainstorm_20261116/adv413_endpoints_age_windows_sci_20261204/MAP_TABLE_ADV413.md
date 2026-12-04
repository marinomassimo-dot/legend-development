# ADV-413 map table: published aggregate outcomes in WWOX-related disorders, by domain (SCI, 2026-12-04)

Hypothesis-level reading aid. Nothing here is medical advice. Aggregate counts and ranges as printed (or counted from a printed table; "counted" says so). No individual-level record. No dose, regimen or exposure of any drug.

## Sources, depth, identity (resolved; PMID beside every DOI)

| Code | Paper | PMID | DOI | Depth in this act | Cohort (unit: patients; families where stated) | Overlap warning |
|---|---|---|---|---|---|---|
| OLI | Oliver 2023, Epilepsia | 36779245 | 10.1111/epi.17542 | full text from the held PMC XML (`files/fulltext/PMID36779245_Oliver2023_PMC_r2.xml`), Tables 1-3 | 13 patients from 12 families + 62 literature cases (KM over 75: null/null 45, null/missense 15, missense/missense 15) | its 62 literature cases overlap PIA, MIG, others; per-case rows of the 62 not retrievable (Table S1 empty in the deposit) |
| PIA | Piard 2019, Genet Med | 30356099 | 10.1038/s41436-018-0339-3 | full text + Supplemental Table 4 xlsx (held, sha256 in the held dossier) | 20 patients/18 families new; S4: WOREE stratum 37 patients/27 families, SCAR12 stratum 6 patients/2 families | pooled counts include Abdel-Salam, Mignot and others |
| ALB | Al-Baradie 2022, Epileptic Disord | 35792847 | 10.1684/epd.2022.1444 | full text HTML (held); its Tables 1-3 are images/not in text | 9 own patients (6 families) + 61 literature patients = 70 | the 61 include PIA's 20; never add to PIA or OLI |
| MIG | Mignot 2015, J Med Genet | 25411445 | 10.1136/jmedgenet-2014-102748 | abstract only (PubMed, 2026-12-04) | 5 new patients/4 families; reasons about 7 IEE families: 4 patients with two predicted-null alleles, 2 siblings null+missense; plus the 8 SCAR12 patients of 2 families | overlap with PIA/OLI |
| ARG | Guevara 2026, Seizure 142:204-211 | 42721537 | 10.1016/j.seizure.2026.08.027 | abstract only (PubMed, 2026-12-04); not previously held | 7 patients, Argentina | one recurrent splice variant in 5 of 7 (class: splice donor, null-like) |
| IMG | Neuroimaging mini-review, Front Pediatr | 38161429 | (not resolved here) | abstract only | literature review | no new count |
| SINGLE | Riva 2022 (PMID 35573960), Sapuppo 2026 (42193054), Abdel-Salam 2014 (24456803), Teplyshova 2024 (39507621) | as listed | | held dossiers/audits | n = 1 each (Abdel-Salam: one genotyped child + one untested sibling) | not aggregates; Riva 2022 is n = 1 (the "54 patients" it cites are by citation only); only used for range ends and single-case flags |

## Table A: outcome by domain (cohort level). "n/N" printed unless "counted".

Format: value | cohort | classes separated by the paper | age window | depth | locator.

### D1 Seizure onset age and type
- Onset range 1 d to 10 m; median 5 wk; mean 9 wk | OLI cohort, N = 13 | classes: no per-class value printed (see class table) | birth to 10 m | full | OLI Table 3 "Seizure onset age".
- Onset range 1 d to 6 m; median 8.6 wk; mean 8 wk | OLI literature, N = 62 | none | birth to 6 m | full | OLI Table 3.
- Mean onset 1.6 months (day 1 to 7 months), 19 patients with a value | PIA new series | none | | full | PIA body and S1.
- Mean onset 1.9 months (WOREE stratum); "all < 2 years" (SCAR12 stratum, 6) | PIA S4 | phenotype strata, not genotype | | full | PIA S4 "Mean age of onset".
- 55 of 70 (78.6%) first seizure within 3 months | ALB, N = 70 | none | | full | ALB Discussion, first paragraph.
- Median onset 3 months (range 2 to 6) | ARG, N = 7 | none | | abstract | ARG abstract.
- Seizure types: epileptic spasms 50%, focal 40%, generalized tonic-clonic 26%, myoclonic 23% of 70 | ALB | none | | full | ALB Discussion. Status epilepticus: 8 of 70 (ALB); 4/17 (PIA S4). Hypsarrhythmia: 18 patients (ALB); 7/28 (PIA S4); 6/7 (ARG).
- Epilepsy syndrome labels (counted from OLI Table 2, N = 13): EIDEE 7; EIDEE then IESS 2; EIMFS 2; DEE then IESS 1; DEE 1. Epileptic spasms among seizure types at onset: 10 of 13 (counted, OLI Table 2). PIA S4: West syndrome 8/34, Lennox-Gastaut 5/34, any named syndrome 13/34.
- ARG: focal seizures evolving to IESS in 5 of 7; IESS at onset in 2 of 7.

### D2 Drug response (counts of resistance only; no efficacy outcome of any drug is printed in these papers)
- Drug-resistant 92% (cohort; counted 12 of 13 in OLI Table 2) and 97% (literature, N = 62) | OLI Table 3 and Table 2.
- Drug-resistant 19 of 20 (PIA new series) and 34 of 36 (94%) (PIA S4 WOREE stratum); SCAR12 stratum 2 of 4 (50%).
- ALB: seizures controlled with one anti-seizure medication in 5 of 70; "no specific single medication or combination is particularly effective".
- ARG: drug-resistant in 7 of 7.
- Treatments started (counted, OLI Table 2 list of trialled agents, N = 13): ketogenic diet 3; ACTH 2; prednisone/prednisolone 2; vigabatrin 8; cannabidiol 4. No efficacy outcome of any is printed; OLI body prints persistence only: ketogenic diet continued by 1 of the 3 who started it, cannabidiol continued by all 4 (OLI body, quoted by the blind recompute; dossier PMID36779245). Keep as a persistence/tolerability base rate only.

### D3 Developmental level
- Severe to profound intellectual disability 100% of 13 and 100% of 62 | OLI Table 3. PIA S4: 35 of 35 (WOREE stratum, "severe to profound"); 6 of 6 (SCAR12 stratum, "moderate"). ARG: developmental delay from birth (count not in abstract).
- Instrument: none named in OLI, PIA, ALB or the abstracts for ARG/MIG; categorical clinical grade only.

### D4 Motor
- Not able to walk: 33 of 33 (PIA S4 WOREE), 0 of 4 (SCAR12 stratum); not ambulant 13 of 13 (OLI Table 1, counted). Not able to sit: 31 of 32 (97%) (PIA S4).
- Axial hypotonia 100% (13) and 72% (62) (OLI Table 3); 20 of 29 (PIA S4). Spasticity/hypertonia 77% and 86% (OLI); 26 of 32 (PIA S4); 2 of 2 SCAR12. Movement disorder 85% and 64% (OLI); 6 of 18 (PIA S4). Ataxia 0 of 20 (WOREE stratum) versus 6 of 6 (SCAR12 stratum) (PIA S4).
- Scoliosis/kyphosis 69% and 71% (OLI); 13 of 20 (PIA S4). Instrument: none (no GMFCS or equivalent printed; search below).

### D5 Language
- Not able to speak: 33 of 33 (PIA S4 WOREE), 1 of 4 (SCAR12 stratum). OLI Table 1 (counted, N = 13): nonverbal 11; single word 2. Instrument: none.

### D6 Vision
- Absent or poor eye contact 100% (13) and 89% (62) (OLI Table 3); 27 of 34 (80%) (PIA S4).
- PIA S4: altered fundus 12 of 24; abnormal ERG/VEP 10 of 20 (50%); retinal anomalies 7 of 31; optic nerve anomalies 13 of 31 (42%).
- OLI Table 2 (counted from the MRI descriptions, N = 13): optic atrophy 7 of 13 (footnote: OA = optic atrophy). MIG: "possible retinal degeneration" in the null/null patients (prose). ARG: impaired visual attention (count not in abstract).
- Instruments printed: ERG and VEP electrodiagnostic tests (PIA S4); fundus exam. No visual-acuity scale or cortical visual impairment scale.

### D7 Sleep
- No outcome row for sleep in OLI Table 3, PIA S4, ALB, ARG or MIG abstracts. See absence sentence A3.

### D8 Feeding and growth (definitions differ: do not compare across papers)
- Feeding problems 85% (13) and 85% (62) (OLI Table 3); feeding tube 11 of 13 (counted, OLI Table 1); 13 of 19 (70%) (PIA S4).
- Microcephaly: "acquired microcephaly" 77% (cohort; counted 10 of 13 in OLI Table 1) and 70% (literature); PIA S4 microcephaly defined as <= -3 SD: 11 of 36 (31%), mean OFC -1.8 SD; growth retardation (<= -3 SD) 8 of 31 (26%), mean height -0.9 SD. OLI short stature (>= 3 SD below mean) 54% and 48%. ARG: acquired microcephaly (count not in abstract).

### D9 Imaging (myelination, corpus callosum, atrophy)
- OLI Table 2 (counted, N = 13; scans from 15 days to 8 years; correction after the blind recompute): thin corpus callosum 12 of 13 (11 or 13 under alternative readings of "borderline", "dysmorphic" and "very thin"); any atrophy 12 of 13; abnormal white-matter T2 signal 10 of 13 (9 if a brainstem/dentate descriptor is excluded); hippocampal small or atrophic 7 of 13; delayed or poor myelination named 6 of 13; restricted diffusion 4 of 13; cerebellar or vermis involvement named 2 of 13 (atrophy in 1, signal change only in the other).
- PIA S4 (WOREE stratum): MRI abnormal 27 of 33 (82%); thin/hypoplastic CC 21 of 33 (64%); atrophy 20 of 33 (61%); WM hypersignal 3 of 33 (9%); cerebellar hypoplasia 0 of 33; delayed myelination 2 of 34 (6%); polymicrogyria 2 of 32. SCAR12 stratum (2 patients): cerebellar hypoplasia 2 of 2.
- ARG: MRI abnormal 7 of 7; delayed myelination 1 of 7 (abstract). IMG abstract: "all affected patients showed brain anomalies".
- Instrument: qualitative radiology descriptors; no volumetric or myelination score printed.

### D10 Mortality and age at death
- Deceased 23% of 13 (counted 3 of 13) and 38% of 62 (OLI Table 3). Age last known: cohort range 1 y 1 m to 23 y 11 m, median 6 y 9 m, mean 8 y 2 m; literature range 0 d to 19 y, median 2 y 6 m, mean 3 y 4 m (the median of the 13 Table 1 ages is 6 y 10 m: a one-month discrepancy inside the paper, printed value kept).
- Kaplan-Meier over 75 (OLI): 5-year survival below 50% in null/null versus above 75% in the other two groups; 10-year 25% versus above 60%; log-rank p = 0.0085 for double-null versus at least one missense (pooled).
- PIA: deceased 20 of 37 (54%); 16 of 20 deaths before 3 years (80%) (S4). Body: "premature death (before 3 years) in 8 of 20 (40%), mean age at death 40 months (6 months to 8 years 11 months)"; the PIA supplementary S1 lists nine ages at death (mean 40.0 months), of which five under 36 months (see the Piard dossier).
- Upper end of the reported survival range: 40 years (one single-case report, TEP).

### D11 Other comorbidities as published
- Facial dysmorphism 100% (11 of 11 with data, counted: 2 NA) and 66% (OLI Table 3); 15 of 26 (58%) (PIA S4). Scoliosis: see D4. Consanguinity 23% and 42% (OLI); 10 of 27 families (37%) (PIA S4).
- Respiratory: cause of death in OLI (3 deaths: respiratory complications, possible SUDEP after respiratory infection, unknown), counts only.
- Metabolic, cardiac, autonomic, endocrine, tumour surveillance: no aggregate row in any source above (see absence sentence A5).

## Table B: genotype-class resolution, by domain (the missing-cell table; recoded after the blind recompute's code audit)

Classes: M = missense/missense (hypomorph by prediction), N = null/null (nonsense, frameshift, splice acceptor/donor, deletion as coded by the authors), X = mixed (null + missense). Cell codes, strongest first: **P** = per-class numerators and denominators printed in the paper; **T** = a comparison across classes printed (a p-value or survival thresholds, with per-class denominators or none), without per-class numerators; **Q** = per-class description in prose with n per class (abstract level for MIG); **C** = not printed but countable by SCI from the printed per-patient columns of OLI Tables 1-2 (n = 2 / 7 / 4 patients per M / N / X, class coding by the authors; derived, never a published class result); **-** = no class-specific information. A cell may carry the printed code and, after a slash, the derivable one.

| Domain | M | N | X | Source of the printed cell |
|---|---|---|---|---|
| D1 onset and seizure type | T / C | T / C | T / C | OLI body "no difference between the three genetic groups (p = .65)"; onset per patient in OLI Table 2 |
| D2 drug response | C | Q / C | C | MIG: pharmacoresistant epilepsy in the null/null patients (no statement for null/missense); OLI Table 2 drug-resistant row (12 of 13 yes) |
| D3 development | Q / C | Q / C | Q / C | MIG: "little if any psychomotor acquisitions" in null/null, SCAR12 (hypomorphic alleles) less severe, null/missense intermediate; OLI Table 1 (profound ID 13 of 13) |
| D4 motor | C | C | C | OLI Table 1 |
| D5 language | C | C | C | OLI Table 1 |
| D6 vision | C | Q / C | C | MIG: absent eye contact from birth and "possible retinal degeneration" in null/null (4 patients); OLI Tables 1-2 (eye contact; optic atrophy on MRI) |
| D7 sleep | - | - | - | none |
| D8 feeding and growth | C | Q / C | C | MIG: acquired microcephaly in null/null; OLI Table 1 (counts below) |
| D9 imaging | C | C | C | OLI Table 2 |
| D10 survival | T | T | T | OLI Figure 4A and text: 5-year survival below 50% (N) vs above 75% (others); 10-year 25% vs above 60%; denominators 45/15/15; no per-class numerators; deaths by class countable in Table 1; MIG: premature death in null/null |

Counted per class, OLI Table 1 (13 patients; denominators M 2, N 7, X 4; one genotype entry is shared by two siblings): acquired microcephaly M 2 of 2, N 5 of 7, X 3 of 4; feeding tube M 2 of 2, N 6 of 7, X 3 of 4; deaths M 1 of 2, N 1 of 7, X 1 of 4. The blind recompute reproduced these (class denominators 2/7/4 patients; 2/6/4 genotype entries).
Class percentages in OLI Table 3 (50/33/17 for the cohort) reproduce on 12 (6/4/2), the number of families; as patients (7/4/2 of 13) they would read 54/31/15 (blind recompute: MATCH).

Count of cells (30 = 10 domains x 3 classes):
- P (per-class numerators and denominators printed): **0 of 30.**
- T printed (D1 and D10, all three classes): 6 of 30; Q printed (D3 all three, plus N for D2, D6, D8): 6 of 30.
- Printed class information of any kind (T or Q): 12 of 30, in 6 domains (D1, D2 [N only], D3, D6 [N only], D8 [N only], D10), of which 3 (D1, D3, D10) separate at least two classes.
- Derivable (C) only, nothing printed: D4, D5, D9 (9 cells) plus the M and X cells of D2, D6, D8 (6 cells) = 15 of 30.
- Empty: D7 (3 cells).

## Table C: measurability in an infant or child, and instruments

| Domain | Measurable in a 12 to 24 month window? | Published scale or instrument in these sources | Reported by class? |
|---|---|---|---|
| D1 seizure onset/type | onset is retrospective at entry; seizure frequency over a window yes | seizure counts, EEG patterns (hypsarrhythmia); no frequency scale printed | T (onset) |
| D2 drug response | resistance is a status at entry; response needs a defined treatment | resistant/not (ILAE definition implied; not quoted in these sources) | Q |
| D3 development | yes, with floor effect (100% severe-to-profound) | none named | Q |
| D4 motor | yes; floor (not sitting 31 of 32) | none named | C |
| D5 language | floor (nonverbal 33 of 33) | none | C |
| D6 vision | yes if tested | ERG, VEP, fundus | Q |
| D7 sleep | would be new data | none | - |
| D8 feeding/growth | yes (tube placement, head circumference) | SD scores with differing cut-offs | C |
| D9 imaging | yes | radiology descriptors | C |
| D10 survival | no (event rate low; KM needs years) | KM; ages | P |

## Absence sentences (query, corpus, date)
A1. No per-class table of any outcome other than survival was found in OLI, PIA, ALB, ARG or MIG abstracts: read tables and text of OLI, PIA S4 and ALB body; abstracts of ARG and MIG; 2026-12-04.
A2. No standardized developmental, motor or language scale (Bayley, Vineland, GMFCS, developmental quotient) with scores for WWOX-related disease: PubMed query `WWOX (Vineland OR Bayley OR GMFCS OR "developmental quotient" OR "sleep" OR polysomnography)` returned 8 records on 2026-12-04, titles read: none is a clinical-outcome paper (lung injury, Alzheimer model, sleep-duration and sleep-apnoea association studies, genetic epilepsy cohorts without the terms in the title); the 8 abstracts were screened by title and abstract length only, so this is a negative at title level, not a full-text one.
A3. No sleep outcome row in the held cohort tables; in the held full texts the word appears only for sleep-activated EEG in a single adult case (TEP dossier) and polygraphy channels unanalysed in OLI Figure 1 (OLI dossier). Searched by the query in A2 and the held dossiers by grep `sleep`.
A4. No class-resolved vision, growth or development table: see Table B ("-" and "Q" cells).
A5. No aggregate row for metabolic, cardiac, autonomic or tumour surveillance in OLI, PIA S4, ALB; held dossiers (OLI, TEP) say the same: "no glucose, lactate, ketone, lipid or endocrine value anywhere".
A6. Searched and not retrieved: OLI Table S1 (62 literature rows, empty in the deposit); ALB Tables 1-3 (not in the text surface); PIA S1-S3 were read as xlsx but are individual-level and are not reproduced here.

## Link to the four briefs (inference, hypothesis level)
Stated in the result file, section 5.
