# ADV-602 — published antiseizure treatment in WWOX-related developmental and epileptic encephalopathy

Research use only. Not medical advice. No dose, regimen, weight-based amount, concentration or exposure figure of any drug appears in this folder. All rows are **published** cases under the paper's own labels; no person is matched between publications and nothing here refers to any individual outside those papers. Written 2026-12-08 by one fresh SCI window (no delegate, no outside contact, no spend, SCI_CODEX not touched).

Files: [`publications.tsv`](publications.tsv) (one row per publication: depth, case count, verbatim statement) · [`case_rows.tsv`](case_rows.tsv) (one row per described case that names a drug or the diet: drugs in printed order, outcome code, ages, response, development) · [`drug_counts.tsv`](drug_counts.tsv) · [`build.py`](build.py) (holds the rows and the code definitions) · [`prediction.md`](prediction.md) (fixed before the search).

## 0. The answer, plainly

**The published human record does not move any top candidate toward the foundation bar.** It supplies no robust analysis, no measured size of effect and no usable safety comparison for ethosuximide, memantine, clemastine, topiramate, levetiracetam or clobazam. No laboratory contact is justified by it.

- 57 publications screened in, with 203 printed WWOX case rows (50 of them one family questionnaire). **Only 58 rows (26 publications) name any drug or the diet**; 21 of those 58 only list drugs.
- No row has a comparator: no untreated period of matched length and no control. Seizures in this age group also change on their own.
- **No publication states a developmental gain attributed to a treatment** (searched in the case publications; see section 5).

## 1. Counts (rows, not persons; `drug_counts.tsv` has all drugs)

"By name" = the paper ties the outcome to that drug (alone or as the one stated addition). "Combination" = tied to a named set containing it; never read as that drug's own effect.

| Drug | Case rows / publications | Benefit by name | Benefit in combination | No benefit by name | No benefit in combination | Adverse | Listed only |
|---|---|---|---|---|---|---|---|
| levetiracetam | 24 / 10 | 2 | 2 | 3 | 0 | 0 | 17 |
| topiramate | 14 / 8 | 1 | 3 | 1 | 2 | 0 | 7 |
| ketogenic diet | 13 / 8 | 5 | 0 | 3 | 0 | 0 | 5 |
| clobazam | 12 / 7 | 1 | 1 | 1 | 2 | 0 | 7 |
| valproate | 18 / 8 | 1 | 2 | 1 | 2 | 0 | 12 |
| ethosuximide | **2 / 2** | 0 | 0 | 0 | 0 | 0 | 2 |
| memantine | 0 | – | – | – | – | – | – |
| clemastine | 0 | – | – | – | – | – | – |
| lithium | 0 | – | – | – | – | – | – |
| *for scale:* vigabatrin | 23 / 11 | 8 | 0 | 2 | 1 | 2 | 10 |
| *for scale:* phenobarbital | 20 / 12 | 3 | 3 | 2 | 1 | 1 | 10 |
| *for scale:* cannabidiol | 8 / 3 | 2 | 0 | 2 | 0 | 0 | 4 |

Zeros for memantine, clemastine and lithium mean: **not found after** the strings `memantine`, `clemastine`, `lithium` in the 38 case-type and 29 cohort publications at the depth of section 5, 2026-12-08 (a lithium mention and three memantine mentions exist; none concerns a WWOX case).

## 2. What the record can and cannot say about the six candidates

The published record can say that **levetiracetam, topiramate and clobazam are drugs these children actually receive**, and that each has both a favourable and an unfavourable sentence somewhere. It cannot say how often any of them works, for how long, or in which genotype. **Levetiracetam**: favourable by name in two publications from different groups (PMID 35792847 Patient 1.1, long-term control on it alone, in a case with onset at 6 months; PMID 30361190 Case 1, later seizure types "improved after adding" it) and unfavourable by name in three (PMID 27495153 Patient 1, PMID 35573960, PMID 42193054). **Topiramate**: one by-name observation, about three months without recurrence after it was added (PMID 39101447; the *earlier* three-month interval in the same child preceded topiramate, on levetiracetam with phenobarbital); the other favourable statements are combinations. **Clobazam**: one cessation of spasms after it was added to a fourth-line combination, followed for one month (PMID 42092735). **Ethosuximide**: two case rows, both heavily pretreated (PMID 36779245 Table 2 Patient 6, among fourteen drugs, not in the current set; PMID 39507621, adult, among seven with "no sustained positive effect" of the list); no outcome is tied to it, so it is **neither a human failure nor a human signal**. **Memantine and clemastine**: no published exposure in a WWOX case was found, so the record says nothing about their effect or their safety in this disease. For all six, **per-drug adverse effects are essentially not reported**, so the record does not establish safety either: silence is not tolerance.

## 3. Prediction check

| Fixed in `prediction.md` | Result |
|---|---|
| Memantine and clemastine in no case | held |
| Ethosuximide in at most a few cases, none with attributed benefit | held (2) |
| A response tied to one named drug is printed for a minority of case rows | held (19 rows with a by-name benefit; 26 with a by-name benefit or failure; of 203 printed rows) |
| No top candidate has a by-name benefit in two publications from different groups | **broken for levetiracetam** (two, section 2) |

The break does not turn into a signal: the same drug has more by-name failures (3) than by-name benefits (2), one of the two benefits is the word "improved", and 17 rows only list it. E1 (the record lists and does not attribute) stays the better reading for the question that matters; its fourth observable was wrong.

## 4. What changes for the ADV-599 ranking (ADV decides; nothing was edited there)

1. **Order of the six: no change.** No candidate gains or loses on the human record.
2. **Correction of a fact:** ethosuximide appears in **two** published WWOX case rows, not one. ADV-599 section 0 ("the one adult case") and the [intervention census](../../../../analysis/downstream_wwox_independent_rescue_census_20260921.md) W2.5 ("Once, on the record") miss PMID 36779245 Table 2, Patient 6. Neither file was edited here.
3. **Precision:** ADV-599 row 4 (topiramate) reads as two intervals on topiramate; one of the two was.
4. **Axis A understated under ADV-599's own rule** ("human WWOX case or cohort listing the drug" = A2): cannabidiol (A1; 8 rows), lacosamide (A1; 3), lamotrigine (A0; 7), zonisamide (A0; 4), oxcarbazepine (A0; 3), brivaracetam (A0; 1). A2 by listing is weak support, so this widens the tie at ranks 4 to 8 and puts nothing nearer the bar.
5. **Not a candidate, but the clearest human pattern:** by-name benefit is most often printed for vigabatrin (8 rows, mostly spasms, where it is a standard drug irrespective of gene) and for the ketogenic diet (5 rows in 3 publications, against 3 failures). Vigabatrin also carries the one WWOX-specific safety report (PMID 41442931, abstract: MRI signal changes during treatment in two children). Neither observation is WWOX-specific efficacy.
6. **Cannabidiol** has the only gene-level group figure (PMID 40126049 Table 2: three WWOX patients, two with at least a halving of seizures, one add-on retrospective study) and one by-name failure (PMID 35573960).

## 5. Method, depth, limits

- **Search, 2026-12-08.** PubMed `WWOX AND (epilep* OR seizure* OR encephalopathy OR WOREE OR SCAR12 OR "West syndrome" OR "infantile spasms" OR "spinocerebellar ataxia")` (126 hits); a second PubMed query on WWOX with patient and variant words excluding cancer (73); Europe PMC full-text `"WWOX" AND (drug names OR "ketogenic diet" OR antiseizure OR antiepileptic)` (174). 268 distinct PMIDs; open full text for 185. WWOX references of seven case series and reviews were checked: no further case publication.
- **Depth.** Full-text entries are **targeted passages** (treatment sentences and table rows found by pattern, then read in context), not complete reads; no `FULLTEXT_READ_RECEIPT` was written and nothing here counts as one. Fifteen publications, **95 of the 203 case rows**, are at abstract depth. The largest, PMID 40875931 (50 individuals, questionnaire through the WWOX Foundation, Neurology), returned HTTP 403 at the publisher on 2026-12-08 and has no open copy found; **whether it tabulates medication is unknown**. It is the one source that could change these counts materially.
- **Not seen:** supplements of PMID 31618474 and 38374498 (not in the open bucket), of PMID 36537114 (held as retrieval chunks), and of cohorts not listed as fetched; figures were not read. A cohort that prints a drug only in an unfetched supplement, or never writes `WWOX` in open text, is missed.
- **Selection:** case reports favour severe, new-variant and early-onset cases; drug lists are mostly lifetime lists without order or ages. "Drug resistant" is the authors' word with differing definitions.
- **Overlap:** some publications state that they include previously published cases (PMID 36537114, 36779245, 29314763), and others may without saying so. Rows are not persons.
- **Excluded:** PMID 31353122 (one heterozygous multi-gene deletion that includes WWOX, not a biallelic case); literature re-tabulations inside PMID 30356099 and 35792847; reviews and model papers.
- **Not verified by a second reader.** The outcome codes are one reader's classification of sentences; the quoted sentences were string-checked against the sources (51 fragments; two failed only on a page break and on a supplement file, both read directly).
