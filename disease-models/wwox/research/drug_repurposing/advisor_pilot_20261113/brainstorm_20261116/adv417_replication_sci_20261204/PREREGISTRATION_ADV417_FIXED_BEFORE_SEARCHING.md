# ADV-417 pre-registration (SCI, 2026-12-04), fixed before any new series was searched or opened

Order: `assignments/ADV-417.md` (main 39b6e68c9). Hypothesis level. Not medical advice. Reference genotype class and class-level counts only; no per-patient row, age, identifier, family or origin detail in any file of this folder; no dose, regimen or exposure of any drug.

What I had seen when writing this: the ADV-415 result and aggregate table (the three held series, all pooled cells), the ADV-415 script (the outcome rules), the names of three further papers that ADV-415 itself lists as not counted (Mignot 2015 PMID 25411445, Argentina 2026 PMID 42721537, Tabarki 2015 PMID 26345274, abstract depth) and a directory listing of held full-text file names (paper identifiers only). I had opened NO new series, seen NO outcome value of any new series, and run no PubMed or Europe PMC query for this act.

## 1. The contrast list (nine contrasts of ADV-415, M = missense/missense against N = null/null, pooled held-three counts, unit one patient, human)

Direction = sign of (M proportion minus N proportion) in the held three. "No direction" when the absolute difference is below 0.10 (a floor outcome or a tie carries no direction to replicate).

| # | Outcome (ADV-415 cell) | Held three M | Held three N | Direction fixed now |
|---|---|---|---|---|
| C1 | D9 thin, hypoplastic, atrophic or absent corpus callosum named (the lead; reported first) | 5/11 | 14/15 | M below N (difference about -0.47) |
| C2 | D2 drug-resistant (stated status) | 6/7 | 11/11 | M below N (-0.14) |
| C3 | D3 profound developmental delay (authors' word "profound") | 4/7 | 9/11 | M below N (-0.25) |
| C4 | D4 not ambulant | 10/11 | 16/16 | M below N (-0.09): borderline, **no direction** (floor) |
| C5 | D4 axial hypotonia (any hypotonia named) | 7/7 | 9/11 | M above N (+0.18) |
| C6 | D5 no speech | 7/7 | 10/11 | M above N (+0.09): **no direction** (floor) |
| C7 | D6 absent or poor eye contact | 5/7 | 10/11 | M below N (-0.20) |
| C8 | D8 feeding tube | 4/7 | 9/10 | M below N (-0.33) |
| C9 | D9 atrophy named (any region) | 8/11 | 11/15 | M about equal to N (-0.006): **no direction** |

Held-three p values (two-sided Fisher, uncorrected; Bonferroni threshold for nine 0.0056): C1 0.021; C2 0.389; C3 0.326; C4 0.407; C5 0.497; C6 1.000; C7 0.528; C8 0.250; C9 1.000. Without ALB, C1: 5/7 against 10/11, p 0.53.

## 2. The class rule (the same as ADV-415, extended only where a new paper needs a case the three did not)

Per patient, by the two alleles as the authors code them: **M** both alleles missense; **N** both alleles null; **X** one missense and one null; **I** at least one in-frame deletion or duplication (kept apart, counted with N only in a sensitivity row); **None** genotype not printed or one allele unknown. Null = nonsense, frameshift, canonical splice site (plus or minus 1 or 2), start loss, out-of-frame exon deletion, whole-gene or multi-exon deletion. Non-canonical or deep intronic variants, synonymous variants and variants of uncertain type = **None** (not forced into a class). Classes are variant types as coded, not measured function. The primary comparison is M against N; X and I are carried in the table, not contrasted.

## 3. The series-eligibility rule

Published reports (PubMed and Europe PMC, publication dates 2007-01-01 to 2026-12-04, queries and hit counts written in the result) of patients with biallelic WWOX variants and a developmental or epileptic encephalopathy phenotype (WOREE, DEE28 or the wording of the authors), that print, in a table, a supplement or running text, the genotype AND at least one of the nine outcomes per patient (or per class). **Excluded as new series:** Oliver 2023, Piard 2019 Supplementary Table 1 and Al-Baradie 2022 Tables 1 to 2 (the three held ones); reviews and registries without printed per-patient rows; papers whose patients are all re-reports of an earlier paper (see section 4); papers whose only text is the abstract (listed as "abstract depth, not countable").
Two pools, fixed now:
- **Primary pool (series pool):** reports with at least 3 own patients that carry a class.
- **Secondary pool:** the primary pool plus reports of 1 or 2 patients (case reports). Case reports select for the unusual; the secondary pool is shown beside the primary and never replaces it.
Cell rule (as ADV-415): a finding counts only if the printed table or its free text names it; "not named" is not "normal" and is not counted as absent; NA and blank are not-reported (`nr`) and leave the denominator. Only own (first-reported) patients of a paper are counted.

## 4. The duplicate-cohort rule

A patient counts once across all series, the three held ones included. (a) A paper's own patients are those the paper does not mark as previously reported; patients a paper states were published before are not counted again there. (b) The earliest report takes the patient; the three held series are never dropped in favour of a new one. (c) For every pair of reports that could overlap (same genotype string, same or neighbouring centre or country, publication years close, or a clause "previously described"), the check is run in a scratch folder outside the repository (`$CLAUDE_JOB_DIR/tmp`): a pair of rows is a *probable duplicate* if the genotype string matches AND at least two of sex, origin or ethnicity, onset age band and last-examination age band match; a *genotype-only coincidence* is a match on genotype alone (expected for recurrent variants). Only the numbers of probable duplicates and of coincidences, by pair of reports and by class, are written to the repository; the scratch file is never committed. A report with more than half of its patients flagged is excluded as a re-report. A recurrent homozygous variant in a population with a founder variant is therefore a coincidence unless the other fields also match.

## 5. The replication criterion (per contrast, on the independent pool: the primary pool, then the secondary pool, always excluding the held three)

- **NOT ESTIMABLE:** fewer than 3 patients with the outcome assessed in the M class or in the N class of the independent pool.
- **NO DIRECTION (C4, C6, C9):** reported with counts and interval; scored "no direction to replicate". If the independent pool shows an absolute difference of 0.20 or more, that is reported as a new, unreplicated signal.
- For the other six: estimand = risk difference M minus N with its 95% interval (Newcombe hybrid-score interval from exact Clopper-Pearson limits per class) and two-sided Fisher exact p.
  - **REPLICATED, strong:** same sign as the held three AND the independent interval excludes zero.
  - **REPLICATED, direction only:** same sign (difference not zero) AND the interval includes zero (the independent pool is compatible with the held-three difference and with no difference; it does not confirm it alone).
  - **NOT REPLICATED:** opposite sign, or difference exactly zero, or the independent interval lies wholly on the opposite side of zero. An opposite sign with an interval that includes zero is still "not replicated" (it fails to show the direction) and is marked "inconclusive" if the interval also contains the held-three difference.
- **Pooled-all comparison** (for C1 and the others): the held three plus the independent pool, with (i) the crude Fisher exact, (ii) an exact test stratified by series (each report one stratum: the conditional exact test of the common odds ratio, computed by convolution of hypergeometric terms), (iii) leave-one-series-out (every report in turn), (iv) the estimate with and without the single series that carries most of the contrast. C1 "stands" only if it stays in the same direction in the independent pool AND the stratified pooled-all exact p is below 0.05 (uncorrected; the Bonferroni 0.0056 is stated beside it). Otherwise C1 "is not carried by independent series" and nothing cites it.

## 6. Rival explanations, predicted observables and counterexamples, for C1 (fixed before analysis)

(a) *A class effect*: missense/missense children keep the corpus callosum more often than null/null children. Predicted observable: the direction repeats in the independent pool and in most single series; the not-reported proportion of the CC cell does not differ by class. Counterexample: independent pool M at or above N, or a gap only inside one series again.
(b) *A reporting and series effect*: the CC is named in the MRI text of some centres and not others, ALB-type cohorts carry a repeated variant, and age at imaging differs by class (null children may be imaged older). Predicted observable: the gap disappears when ALB (or any one series) is removed, and the not-reported fraction differs by class. Counterexample: a gap in two independent series that name the CC for most patients.
Neither can be excluded by tables alone; the result says which the new counts favour.

## 7. Predictions (fixed now)

| # | Prediction | Counterexample that would refute it |
|---|---|---|
| P1 | Eligible new series (primary pool, at least 3 own patients with a class, countable text surface): **6** (range 3 to 10); further reports of 1 to 2 patients (secondary pool): 8 to 20. Several known papers are abstract depth only or are re-reports. | Fewer than 3 or more than 10 primary-pool series. |
| P2 | New patients with a class, primary pool after duplicate removal: **35** (range 15 to 60); M class **n of 6** (range 2 to 12), N class the largest. Missense/missense stays the smallest class. | M n above 12, or M larger than N. |
| P3 | **C1 does not replicate by the strong criterion** (probability of strong replication about 0.10; direction only about 0.30; not estimable in the primary pool about 0.45, because CC is named in the free text of few reports; not replicated about 0.15). The pooled-all stratified exact p of C1 stays above 0.0056 (probability 0.95) and above 0.05 (probability 0.70). | A strong replication, or a stratified pooled-all p below 0.0056. |
| P4 | Across the six directional contrasts, strong replications: **0** (range 0 to 1); direction only: **1** (range 0 to 3); not estimable in the primary pool: at least 3 of the nine (floor outcomes and rarely tabulated ones: eye contact, feeding tube, drug resistance, profound grade). | At least 2 strong replications, or fewer than 2 not estimable. |
| P5 | Duplicate rule: genotype-only coincidences are common (recurrent founder variants), probable duplicates among the three held and the new series are between 0 and 5 patients; at least one candidate paper turns out to be mostly a re-report. | More than 10 probable duplicates, or no candidate with a re-report clause. |
| P6 | Some candidate reports are not countable by class because they print the outcome per family or as a summary, not per patient: at least 2 of the screened papers. | All screened papers countable. |
| P7 | The M share of classified patients in the independent pool stays inside the held range of 15 to 44 percent (ascertainment and region, not rarity, as in ADV-415 P6). | M share outside 10 to 50 percent. |

## 8. Method fixed now

Counts by script from the held or retrieved text of the per-patient tables, never from memory; a new script `count_independent_series.py` for the independent pool, reusing the ADV-415 exact-interval and Fisher functions; an access failure, a 403 or a challenge page is a result and that route stops; one blind recount by one delegate (sonnet, medium) from the written aggregate table, class rules and locators, with counts withheld and person-level values redacted from its report; the result is written after the counts; no treatment guidance.
