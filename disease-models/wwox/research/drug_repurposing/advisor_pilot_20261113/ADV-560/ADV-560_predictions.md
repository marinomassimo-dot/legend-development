# ADV-560 predictions (SCI window, 2026-12-05)

**Timing, stated honestly.** Written AFTER the PMC body of PMID 43135548 was read, after the two
ClinVar rows of `WWOX_clinvar_all_variants.csv` were read and after the structural numbers
(AlphaFold position, ThermoMPNN row) were computed; BEFORE any ClinVar submitter record was
opened and before the ACMG recomputation was written. The predictions below therefore cover only
the two questions that were still open at that moment.

## Question 1. Is the ClinVar entry VCV001026733 independent of the Pakistani family A?

Facts already in hand: the paper's Table 1 says family A's variant is "Novel" and, on the next
row, "Present (Accession: VCV001026733.9)" in ClinVar. The held snapshot says the same VCV is
Uncertain significance, "criteria provided, multiple submitters, no conflicts", last evaluated
2025-08-03, i.e. before the paper (e-published 2026-12-03). The authors thank/fund the
"3 billion project", a genetic-testing company whose variant-interpretation tool they used.

- **H1 (independent):** the submissions behind the VCV come from other laboratories and other
  patients; the paper's "novel" means only "not in HGMD / PGMD / literature".
- **H2 (not independent):** at least one submission comes from the same company that
  interpreted this family, so the ClinVar entry is not a second family and may be the same case.

Predicted observable: the VCV submitter list names a laboratory other than the 3billion company
(H1), or names it (H2). Prediction fixed now: H2 is the more likely (about two in three), because
the paper cites the accession as its own and funding names the company.
Counterexample to H2: a complete submitter list without that company. Counterexample to H1: that
company present with a VUS and a DEE/ID phenotype.
Either way every submission is VUS (the aggregate has no conflicts), so the authors' "likely
pathogenic" would be a reclassification, not a confirmation.

## Question 2. Does the authors' evidence reach "likely pathogenic" under the ACMG combining rules?

Stated criteria: PM2, PP1, PP3, PP4 (one Moderate, three Supporting).
Prediction fixed now: under the 2015 combining table, one Moderate plus three Supporting does
not reach Likely pathogenic (that needs at least four Supporting with one Moderate); under the
points scheme (Supporting 1, Moderate 2) the total is 5, below the Likely-pathogenic threshold.
Counterexample: any reading of the paper in which PM2 or PP1 is stronger than the table says.
Separate check: PP1 requires segregation across several affected members; the paper's family A
has ONE affected individual (the sibling who is a carrier is unaffected, as expected for a
recessive allele). Prediction: PP1 is not applicable as written.
