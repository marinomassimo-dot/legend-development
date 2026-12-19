# F237L placement among held homozygous missense cases: result (IT, 2026-12-07)

> Public, disease-level. Reference genotype class only; hypothesis level; not medical advice. Consumes ADV-560 (Shah 2026, PMID 43135548, body text read, figures and supplement unopened).

**Verdict: UNRESOLVED.** F237L can be placed, but not as a milder class and not as an outlier. No class is claimed.

Files here: `PREDICTION.md` (hash `f4eb5646…076c`, committed as `6b6e61f12` before any source was read). The case-level table (25 rows, producer sonnet/medium) and its independent cell check (every one of six cells per row opened against its cited file, sonnet/medium, given sources and no verdict: 150 cells, 19 not MATCH, 11 rows) are **kept outside git** in `/home/desktop/legend_it55_f237l/` (mode 700) because the rows pair family relationships with exact alleles, which the public edition does not hold. sha256: producer table `5a5b4d23…56e1`, check `9a58bc16…bb83`, producer notes `036612a1…56ef`. This file carries the class-level reading only.

## What the table shows (cells already corrected by the independent check)

Held human homozygous missense cases reported past childhood:

| Case | Domain | Age at report | Course as the held source states it | Cell status |
|---|---|---|---|---|
| F237L (this paper) | SDR | adult, third decade | seizure onset 8 months, generalized tonic-clonic; moderate intellectual disability; no imaging or EEG; seizure frequency and treatment response not stated | MATCH |
| P47T, four affected in one family | WW | 17 to 26 years | childhood-onset cerebellar ataxia with generalized tonic-clonic epilepsy and intellectual disability (grade not stated) | age was missed by the producer, corrected by the check |
| Q230P, one patient | SDR | 23 y 11 m, alive | alive at 23 y 11 m (the oldest living patient on record in the held source, Oliver 2023, PMID 36779245: "the oldest living patient", as of that report, received 24 August 2022 and published 11 March 2023, so an age at the report and not a current status); this patient's own onset, drug response and intellectual grade not stated | MATCH |
| T12M, one patient | N-terminal | 40 years | seizures from 4 months, refractory to seven drugs, ventilatory support; homozygosity not confirmed (no parental genotypes) | MATCH |
| P252A with P282A, one patient | SDR | 35 years | no WWOX-related nervous system disease; died of cancer two years after diagnosis | course corrected by the check |

Reported only in childhood: Q230P (several rows, death at 3 to 8 years in the held rows), G372R (5 and 10 years; same family as another cohort's row), L239R (0 to 2 years), I136V (21 months; not a DEE case, splice effect untested), S304Y (died at 6 months), A141T (an adult without neurological disease, age not stated).

## Against the fixed prediction and rule

* Prediction (F237L at the mild end with at least one other held homozygous missense case past childhood): **half met.** Other past-childhood homozygous missense cases exist (P47T, Q230P, T12M, P252A with P282A), so F237L is not an outlier. The "mild end" half cannot be scored: F237L's own record has no seizure frequency, treatment response, imaging or EEG, and the adult cases differ in domain (P47T sits in the first WW domain and T12M in the N-terminal region; Q230P and F237L in the SDR domain) and in course (the Q230P adult has no stated grade; T12M is severe and unconfirmed).
* Verdict rule: MILDER_CLASS needs another past-childhood case with a non-severe course and no unaddressed hole at refuting observation (1). The one non-severe adult group (P47T, WW domain) is in another domain; the SDR-domain adults are Q230P (course not stated) and a cancer proband without nervous-system disease. Result: UNRESOLVED.

## Refuting observations, as they stand

1. No homozygosity-region or other-candidate filtering in a first-cousin family: stands, causality of F237L is open.
2. One affected person: stands.
3. No predicted stability value was used by either reader (ThermoMPNN ranking is inverted against the six measured variants in the census).
4. Not an outlier (see above), so this one does not apply.

## Limits

* Figures and supplement of the paper are unopened; the F237L row rests on ADV-560's body-text extraction. The conservation claim is FIGURE-ONLY and is not used.
* Several rows overlap or hold more than one person (the P47T row covers four affected people; the Johannsen row a pair; Q230P rows from three sources may overlap; one L239R case may be counted twice). Do not sum rows.
* 13 of 15 missense/missense patients of one large cohort are not tabulated because their alleles are not in any held passage; cases from sources not held are absent. The table is a placement aid, not a count.
* Grades of intellectual disability are mostly not stated, so severity is compared only where the source gives words.

## Consumer

RP-015 (`decision`: which variant-level premise justifies a functional-rescue hypothesis). **The premise sentence does not change**: ADV-560 already records that F237L adds no premise and the allele matrix is unchanged; this placement confirms it and adds only that adult survival among homozygous missense cases is already held for P47T (WW domain) and Q230P (SDR), so F237L's adult status is not by itself informative.
