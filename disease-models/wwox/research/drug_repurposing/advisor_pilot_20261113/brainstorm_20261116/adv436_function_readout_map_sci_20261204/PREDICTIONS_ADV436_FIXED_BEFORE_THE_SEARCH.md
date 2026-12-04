# ADV-436 predictions (SCI, 2026-12-04), fixed before any new literature search

Order: `assignments/ADV-436.md` (main 0c45b4d25). Hypothesis level. Not medical advice. Reference genotype class only.

**Order of events, stated honestly.** Before writing this file I had read: the ADV-436 order, the ADV-431 result, the ADV-428 result (sections 0 to 4), the experiment ledger entries -05 and -07, the first sections of `analysis/wwox_sdr_function_per_molecule_census_20260921.md`, sections 1 and 2 of `analysis/wwox_functional_readout_tractability_20260922.md`, and the head of `analysis/wwox_engagement_partner_adjudication_20260922.md`. So the duplicate check is already partly answered: a readout survey exists in the repository (the ADV host did not find it by RESULT-header grep). These predictions are fixed before (a) any new PubMed query, (b) reading the remaining held files (activity-sensor census, stability census, rescue-methodology census, lectin file, assessment of 2026-09-20) and (c) any delegate.

## Two explanations of why no readout is yet named in the brief

- **E1 (survey gap).** A usable per-molecule function readout exists in the literature for at least one of the three variant classes, but was never paired with the variant classes or with the interference design, so the brief says "none exists" by omission.
- **E2 (true absence).** No published readout satisfies all four of: a function (not a binding or localisation proxy), a variant that depresses it in the same experiment as the wild type and a dead control, a stated reproducibility, and output normalisable to protein amount. The held census already says so for the Q230P corpus.

## Predicted observables (each could be false)

1. The repository already holds, in at least four `analysis/` files, a readout inventory with a verdict; the new contribution is the pairing with the three classes and the positive-control question, not the inventory. (Tests the duplicate check.)
2. A new PubMed pass restricted to what the held files do not cover (variant-level functional studies of WWOX missense, Tyr33 readouts, mitochondrial and localisation readouts, anything dated after 2026-09-22) returns **at most 2** primary papers that report a graded function output for a patient-class WWOX missense, and **none** for G372R or Q230P.
3. For the **WW-domain class (P47T)** the only stand-in is a WW1 partner-binding readout; for the **SDR classes (G372R, Q230P)** no readout stands in on published data; a binding or localisation readout cannot stand in for SDR function (a WW1-competent, SDR-dead product passes it: ledger -05's trap).
4. The only published item that **depresses a WWOX readout in cells that still carry wild-type WWOX** is the engineered Y33R (and its "dominant-negative" companion), at abstract depth and with a matched-expression control missing in at least one of the papers. It is a candidate positive control for a Tyr33-dependent readout only.
5. The first readout to build on existing reagents is a recombinant or lysate-format kinase-inhibition or partner-binding assay already described in the held files, not a new cellular reporter; and it cannot be a per-molecule readout in a patient-class cell (denominator unreachable).
6. Decision outcome: the dominant-negative brief **can return GO only conditional on a qualification step** (the readout must first show a variant that depresses it, plus a dead control); until then it is carried as **NO-GO-capable only**. If the survey finds a published variant-depressing control for the WW1 class, the brief may name that readout for the P47T arm only.
7. A blind reader given only the map and cited lines will find at least three problems; the likeliest are an undefined comparator, a unit or replicate gap, and a depth label that overstates an abstract.

## Counterexample that would break E2 / prediction 2

A primary paper (any date) in which a patient-class WWOX missense, wild-type WWOX and a catalytic- or interaction-dead control were all run in one experiment with a graded function output (not binding alone), with replicates stated. Finding one moves the readout for that class from "none" to "candidate".

## Not predicted

Dynamic ranges (no held figure is assumed), and whether any group has published a positive control for the SDR classes.
