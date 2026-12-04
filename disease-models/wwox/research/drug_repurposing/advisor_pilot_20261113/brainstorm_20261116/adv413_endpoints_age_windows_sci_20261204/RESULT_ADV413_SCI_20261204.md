# RESULT ADV-413: published aggregate outcomes by age and class in WWOX-related disorders (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class and class-level counts only; no individual-level record; no dose, regimen or exposure of any drug anywhere in this folder. Codex dossiers not touched, SCI_CODEX not contacted, no mandate bound, no outside contact, no spend. Order: `assignments/ADV-413.md` (main 10d896aca). Cost: see the last line.

Files: `PREDICTIONS_ADV413_FIXED_BEFORE_EXTRACTION.md` (written before any outcome cell was extracted, after reading held-dossier prose, stated in its header), `MAP_TABLE_ADV413.md` (the map: sources, Table A by domain, Table B missing cells, Table C measurability, absence sentences), `DELEGATE_BRIEF_ADV413.md`, `DELEGATE_RECOMPUTE_ADV413_AS_DELIVERED.md` (blind recompute, one sonnet delegate, medium effort, as delivered).

## Decision first

1. **No consolidated map existed.** Duplicate check by content (section 0): the pieces are scattered, and none is an outcome-by-age-and-comorbidity map. So the map was built.
2. **The published record is rich in cohort-level counts and nearly empty in class-resolved ones.** Of ten outcome domains, nine have whole-cohort counts with a denominator (sleep has none). **No domain has per-class numerators and denominators printed (0 of 30 cells).** Printed class information of any kind exists in 6 domains and 12 of 30 cells; only 3 domains (onset, development, survival) separate two or more classes, and only as a p-value (onset), survival thresholds (survival) or prose with n of 4 versus 2 (development). The other 15 cells are filled only if a reader counts them from a per-patient table (n = 2 / 7 / 4 patients for missense / null / mixed), and 3 cells (sleep) are empty.
3. **What is measured in children and at which ages:** onset is reported from birth to 10 months (cohort median 5 weeks, literature median 8.6 weeks); survival and age at last report run from 0 days to 23 years 11 months (cohort median about 6.8 years, literature 2.5 years), with a single-case upper end of 40 years. Development, motor and language sit at a floor (all or almost all cohorts: 33 of 33 not walking, 33 of 33 not speaking, 31 of 32 not sitting), so a test whose readout is milestone acquisition will have no dynamic range in the great majority; seizure burden, EEG, head size and feeding, imaging, vision tests and survival are where a change could be seen.
4. **Published scales: none for the clinical outcomes.** No Bayley, Vineland, GMFCS or developmental quotient with scores for WWOX disease was found; the only named tests are EEG patterns, MRI descriptors, and ERG, VEP and fundus examination for vision.

## 0. Duplicate check by content (dated 2026-12-04)

Searched: content of tracked `.md` and `.tsv` files under `disease-models/wwox/` (not the two large registries, read through their own tools) for outcome-domain words in combination (seizure onset age, age at death, developmental level, sleep, feeding or dysphagia, vision or optic atrophy, language or speech, microcephaly or head circumference, mortality, MRI or myelination, hypotonia or motor): 206 files mention sleep; the ones with seven or more of the seven word groups in a single file were four, all registries or the discovery ledger (the registries are not a map). Read the heads of: ADV-213 result (a map of mechanistic phenotype classes against held dossiers, not outcomes by age), ADV-372 result (evidence by allele class for strategies), ADV-151 (design decisions), the `biomarker_endpoint/clinical_monitoring_endpoints_current.md` (a structure with "no endpoint populated yet"), `analysis/oliver2023_table1_independent_reconstruction_20260921.md`, `seizure_ascertainment_census_20260922.md` (rodent), `woree_phenotypic_approach_audit_20260921.md` (a single case), and the held dossiers of Oliver 2023, Piard 2019, Abdel-Salam 2014, Sapuppo 2026 and Teplyshova 2024. Result: each covers one paper, one domain or one mechanism; no file tabulates the domains by age and class. Not searched: ADV-285 and ADV-337 result bodies in full (assignment-named; not opened beyond folder listings, so their overlap on myelination and aggregates is assumed partial, not verified).

## 1. Predictions against outcomes (predictions file frozen before extraction)

| Prediction | Outcome | Verdict |
|---|---|---|
| P1 class-resolved domains = 2 (range 1 to 3) | By the frozen definition (a source prints the outcome for at least two classes with a per-class denominator): 3 domains (onset, development, survival), none with numerators | **inside the stated range, at its upper edge; the two I named (D10 and D1/D2) were half right: D2 is not class-resolved; development (via an abstract) is** |
| P2 domains with a published scale or instrument at most 2 | Standardized scales 0. Named tests: EEG (D1), ERG, VEP and fundus (D6), MRI descriptors (D9) = 3 diagnostic tests, not scales | **holds for scales; 3 if tests are counted (one above)** |
| P3 whole-cohort numerator and denominator in 6 to 8 of 10 | 9 of 10 (all but sleep) | **refuted, in the direction of more** |
| P4 measurable in a 12 to 24 month window: onset, EEG, head size, imaging yes; milestones yes with floor; mortality no | Same, plus feeding tube and vision tests; floor confirmed numerically | **holds** |
| P5 at most 6 of 30 cells with a class-specific numerator and denominator | 0 printed; 15 countable from per-patient tables | **holds for printed (0 is below 6); the derivable number (15 plus 6 Q or T) shows the actual constraint is small n, not absence of rows** |
| P6 rival explanations | (a) small cohorts: supported (per-patient columns exist for 13 patients, class cells 2 / 7 / 4; 62 literature rows are in a supplement that is empty in the deposit); (b) authors test only seizures and survival: also supported (the only cross-class tests are onset and survival). They are not exclusive. Counterexample sought (per-class table of vision, head size, development) was not found | **both partly; counterexample not found** |

## 2. The map in brief (full table: `MAP_TABLE_ADV413.md`)

Denominators differ by paper and overlap: Oliver 2023 (13 patients + 62 literature cases), Piard 2019 (20 new; supplement S4 strata of 37 and 6), Al-Baradie 2022 (9 + 61 literature = 70; its literature includes Piard's), Argentina 2026 abstract (7), Mignot 2015 abstract. They are never summed. Single-case papers (Riva 2022, Sapuppo 2026, Teplyshova 2024, Abdel-Salam 2014) are not aggregates; Riva's "54 patients" are by citation only.

| Domain | Headline printed value (cohort; source) | Instrument |
|---|---|---|
| Onset and seizure type | onset 1 d to 10 m, median 5 wk (13); epileptic spasms at onset 10 of 13 (counted); spasms 50%, focal 40% of 70 | EEG patterns, ILAE syndrome labels |
| Drug response | resistant 12 of 13, 97% of 62, 34 of 36 (PIA S4); no efficacy outcome of any drug printed | resistant or not |
| Development | severe to profound in 13 of 13 and 35 of 35; SCAR12 stratum "moderate" (6) | none |
| Motor | not walking 33 of 33; not sitting 31 of 32; hypotonia 13 of 13 | none |
| Language | not speaking 33 of 33 (SCAR12 stratum 1 of 4) | none |
| Vision | poor or absent eye contact 13 of 13, 27 of 34; ERG or VEP abnormal 10 of 20; optic nerve anomalies 13 of 31 | ERG, VEP, fundus |
| Sleep | none | none |
| Feeding and growth | feeding tube 11 of 13 and 13 of 19; acquired microcephaly 10 of 13 but 11 of 36 at less than or equal to minus 3 SD (definitions differ) | SD scores |
| Imaging | thin corpus callosum 12 of 13 and 21 of 33; delayed myelination 6 of 13 but 2 of 34 and 1 of 7 | MRI descriptors |
| Mortality | deceased 3 of 13, 38% of 62; 20 of 37 (PIA); 5-year survival below 50% (null/null) vs above 75% | Kaplan-Meier, ages |

Two disagreements between papers worth a line each: (i) **delayed myelination is 6 of 13 in the Oliver MRI descriptors, 2 of 34 in Piard S4 and 1 of 7 in the Argentina abstract**: a descriptor-and-age effect (Oliver reports serial scans from 15 days, so "delayed myelination" is named when scans are early) is one explanation and a different reading rule is the other; the predicted observable is that the proportion rises with the earliest scan age in a per-patient table; counterexample: a cohort with all scans after 2 years still naming delay. Not testable from the held tables (Piard S1 is per patient but individual-level and not reproduced here). (ii) **microcephaly 77% (acquired) vs 31% (less than or equal to minus 3 SD)**: definitional; comparing them would be an error.

## 3. Which domains are measurable in an infant or child in a plausible trial window

Seizure burden over a window, EEG, head circumference, feeding-tube need and weight, MRI, ERG/VEP and fundus (if the child can be tested), and mortality only in a natural-history sense (events too few for a 12 to 24 month window: 3 deaths in 13 over a median follow-up of about 7 years). Development, motor and language are measurable but have almost no dynamic range at entry; sleep has no published baseline at all. Whether a validated scale (for example a motor or developmental scale used in other severe pediatric encephalopathies) could be applied is not a held fact: not found in this literature, and recommending one would be outside the table.

## 4. The missing-cell table (Table B of the map)

Zero printed per-class cells. Summary of the cells: printed T or Q in 12 of 30 (onset, development, survival fully; drug response, vision and growth for the null/null class only); countable but unprinted in 15 (motor, language, imaging all classes; drug response, vision and growth for missense and mixed); empty in 3 (sleep). The M cells rest on 2 patients in Oliver and on 2 SCAR12 families (6 patients, phenotype stratum, not a genotype class) in Piard S4; **the missense class is the thinnest column in every row**, and it is the class that the programme's Q230P and G137E lines concern.

## 5. How each domain connects to the four briefs (inference, not a finding)

- **Rank 1, RNA of c.410G>A (G137E).** The class assignment of a child (null-like if exon skipping, missense if not) is the only class-resolved outcome that exists in print: survival (below 50% vs above 75% at 5 years). So the RNA result would predict a class, and class predicts survival thresholds; it does not predict onset (printed p = .65) and nothing else is class-resolved. The clinic-facing readout is therefore survival-class membership, not a seizure or developmental endpoint.
- **Rank 2, P13 to P17 slice panel with the AMPAR arm.** It models network excitability, mapped to seizure burden and EEG (D1, D2). Printed human drug-response data are resistance counts only (92 to 97%) with no efficacy outcome, so a slice result has no published clinical comparator beyond "resistant": it could predict a change in seizure frequency, for which no baseline distribution is printed.
- **Rank 3, pre-seizure pup cohort.** It maps to the onset window; in humans onset ranges from 1 day to 10 months with median about 5 to 9 weeks and is class-independent (p = .65), which supports using one pre-seizure window for all classes, but the pup window (P9 in the neuron-specific line, unbounded below in the null) has no stated human counterpart.
- **Perampanel myelin Stage 1.** It maps to imaging myelination (D9) and, indirectly, development. The published human readout is a descriptor ("delayed myelination": 6 of 13, 2 of 34, 1 of 7) with no quantitative score and a reading-rule problem (section 2), so a laboratory myelin change has no established clinical counterpart; the measurable human proxy is serial MRI with a stated rule, and development is at floor.

## 6. Blind recompute (one sonnet delegate, medium)

80 rows checked: 72 MATCH, 3 MISMATCH, 5 CANNOT (report as delivered in the folder). Mismatches corrected in `MAP_TABLE_ADV413.md`: MRI scans start at 15 days not 9 weeks; cerebellar or vermis involvement 2 of 13 but atrophy in 1; median age last known recomputes to 6 y 10 m from Table 1 against the printed 6 y 9 m (paper-internal). CANNOT: the 62 literature rows (Table S1 empty), Piard's "19 patients with a value", Piard S1's nine death ages, Al-Baradie's "6 families" and its overlap with Piard. Code audit adopted in full: P was overstated for survival (Oliver prints denominators and thresholds, not numerators), one MIG cell had the wrong class, three domains were countable per class, one mixed-class drug-response cell lacked support. The corrected counts are those in section 4.

## 7. Absence sentences (query, corpus, date)

A1. No per-class numerator-and-denominator table for any outcome in Oliver, Piard S4 or Al-Baradie text, or the Mignot and Argentina abstracts (read 2026-12-04).
A2. No Bayley, Vineland, GMFCS or developmental-quotient score for WWOX disease: PubMed `WWOX (Vineland OR Bayley OR GMFCS OR "developmental quotient" OR "sleep" OR polysomnography)` returned 8 records on 2026-12-04, screened by title and abstract length only, none a clinical-outcome paper.
A3. No sleep outcome in any cohort table read; sleep appears only as sleep-activated EEG in one adult single-case report and as unanalysed polygraphy channels in one figure of Oliver.
A4. No aggregate metabolic, cardiac, autonomic, endocrine or tumour-surveillance row in Oliver, Piard S4 or Al-Baradie.
A5. Not retrieved: Oliver Table S1 (empty in the deposit), Al-Baradie Tables 1 to 3 (images), Argentina and Mignot full texts (abstract depth only), the neuroimaging mini-review (abstract). No reading receipt is claimed; all depth labels are in the map. No full text was requested from the operator.

## Limits

Abstract-level for two sources; Piard S4 is a spreadsheet surface with no machine-verified locator; the three-way class coding is the authors' (syntactic, not measured function); papers overlap and are not additive; the 13-patient cohort is the only per-patient table read; the map is one day's PubMed and held-file search, not a systematic review.
