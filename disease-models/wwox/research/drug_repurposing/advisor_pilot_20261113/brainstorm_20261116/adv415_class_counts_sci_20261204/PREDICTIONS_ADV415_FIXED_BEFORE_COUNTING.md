# ADV-415 predictions (SCI, 2026-12-04), fixed before any outcome count

Order: `assignments/ADV-415.md` (main 6911f26af). Hypothesis level; not medical advice; reference genotype class, aggregate counts only.

What I had seen when writing this: the ADV-413 map and result (Table B, the 15 "countable" cells; OLI class denominators 2 / 7 / 4), the list of row labels of Piard Supplementary Table 1 (S1) and that its genotype rows exist for 18 of 20 patients, and the type strings of those 18 genotypes (so my predictions about the PIA class sizes are not blind to the genotype column). I had seen NO outcome value (no eye contact, feeding, walking, imaging, drug-resistance entry) of any per-patient table in this act.

## Definitions fixed now

- Cell: one of the 15 ADV-413 cells (D4, D5, D9 for M, N, X; D2, D6, D8 for M and X).
- "Filled": a per-class numerator and denominator counted from a printed per-patient table, with the number not reported counted separately.
- "Estimable": denominator >= 3 in both classes of the comparison AND some variation in the outcome (not 100% or 0% in all classes).

## Predictions

| # | Prediction | Counterexample that would refute it |
|---|---|---|
| P1 | 15 of 15 cells filled (the OLI Tables 1-2 columns are enough, per ADV-413). Cells with n >= 3 in the M class after pooling OLI and PIA S1: 9 of 15 (range 6 to 12): the D4, D5, D2, D6, D8 cells, not D9 (PIA S1 does not carry the MRI descriptors per patient: imaging stays OLI-only, M n = 2). | D9 M n >= 3 from a PIA S1 row; or fewer than 6 cells with M n >= 3. |
| P2 | PIA S1 class sizes with the rule stated in the result: N (both truncating) is the largest class; M (both missense) the smallest or equal-smallest; in-frame deletions or duplications are a sizeable group (at least 4 of 18 genotyped patients carry one) and force a rule choice. | M larger than N in S1. |
| P3 | Al-Baradie 2022 adds 0 cells (its Tables 1-3 are images in the held HTML; the held PDF may carry text, to be checked once; if image only, the route is stopped and recorded). | A text-extractable per-patient table. |
| P4 | Duplicate cohorts: 0 shared patients between OLI (13 own patients) and PIA S1 (20 new patients); OLI literature (62) and ALB literature (61) overlap PIA, but those rows are not retrievable and are not counted. | Any genotype in OLI Table 1 identical to a PIA S1 genotype with matching sex or onset window. |
| P5 | Estimable class-by-outcome comparisons: at most 2 of the domain-outcomes with n >= 3 (floor outcomes at 100% in all classes carry no variation: not walking, not speaking, profound ID). Expected estimable candidates: feeding tube, drug resistance, eye contact. No comparison reaches exact p < 0.05 (two-sided Fisher) at these sizes. | A comparison with p < 0.05, or more than 2 estimable. |
| P6 | Rival explanations for "the M column is thin": (a) M/M is rare in DEE cohorts because hypomorphic missense/missense children present as a milder phenotype (SCAR12) and are filed elsewhere; predicted observable: M share of genotyped DEE patients <= 25% in both OLI and PIA S1; counterexample: a series with M share >= 35%. (b) Ascertainment in tertiary epilepsy series. They are not exclusive; a table cannot separate them: only a series ascertained by genotype could. | M share >= 35% in one series. |
| P7 | The not-reported count is >= 1 for the genotype column in PIA S1 (2 of 20 without genotype) and for several outcome rows (NA entries); outcome rows with the same text pattern as "NA" or "not available" are counted as not reported, not as absent. | No NA entry at all. |

## Method fixed now

Counts by script from the held text of the per-patient columns, never from memory; one blind recompute by one delegate (sonnet, medium) from the written aggregate table and the cited locators; no per-patient row is written in any file of the repository, only counts by class, the paper and the table or supplement locator.
