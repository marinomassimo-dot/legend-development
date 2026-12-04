# Predictions fixed before any new search (ADV-450, SCI, 2026-12-04)

Written after reading only: the assignment, the ADV-446 map, the ADV-383 and ADV-382 results, the ADV-408 coded table (its 4 rows dated 2018 or later) and the missense-abundance census row for forebrain organoids. No PubMed or PMC query for this assignment had been run when this file was written (the first query batch is stamped later in `receipts/`).

## Two explanations of how the GENERIC capability is distributed

- **E1 (generic is broad, the specific preparation is narrow).** Each of the three capabilities is common as a method class (many groups, last 8 years), but the exact preparation a brief needs (spontaneous bursting in P13 to P17 genetic neocortical slices with an AMPAR arm; a systemic AMPAR block in P8 pups with stage counts; a patient-class WWOX variant in human neural cells with a functional readout) is published by at most two or three groups, so the "generic" half adds few real options.
- **E2 (generic is broad all the way down).** At least five independent groups have published each of the three preparations in a form close enough that the brief's methods would be a modest change of theirs, so the Wwox-specific line is the only bottleneck and decision 3 is not constrained by generic capability.

## Predicted observables (probability the stated outcome holds)

| # | Prediction | p |
|---|---|---|
| 1 | Capability A (immature rodent cortical slice, AMPAR-antagonist arm, 2018 to 2026): at least 10 distinct last-author groups found with method-term queries | 0.80 |
| 2 | Among them, groups whose methods state a P13 to P17 (or P12 to P18) neocortical preparation AND a spontaneous-burst readout AND an AMPAR antagonist arm: at most 3 | 0.70 |
| 3 | A slice paper in a genetic (not acute-pharmacological) model with a spontaneous burst under AMPAR block, 2018 to 2026: at most 2 groups (ADV-408 had 0 in its genetic stratum; only 4 of its 48 rows are dated 2018 or later) | 0.70 |
| 4 | Capability B (oligodendrocyte-lineage AMPAR, in vitro or slice, 2018 to 2026): at least 8 distinct groups | 0.75 |
| 5 | In vivo systemic AMPAR block in healthy developing pups with oligodendrocyte-stage counts (the brief's B4): 0 groups after broader queries (consistent with ADV-383) | 0.80 |
| 6 | Capability C (patient-variant human cell or organoid, functional readout, 2018 to 2026): at least 15 groups for other neurodevelopmental or epilepsy genes; WWOX patient-class variants with a functional readout in human neural cells: at most 2 groups, both already in ADV-446 (Aqeilan; Santer and Kortuem) | 0.75 |
| 7 | No published iPSC-neuron or organoid electrophysiology (patch or MEA) for a WWOX missense variant (P47T, G372R, Q230P) | 0.80 |
| 8 | The combined map (ADV-446 plus this) still offers two or three laboratory types for decision 3, and the generic capability adds no new type (it lengthens the lists within a type) | 0.60 |
| 9 | At least one fetched PMC or journal page returns a challenge, login or access failure | 0.35 |
| 10 | Fewer than half of the generic slice papers screened state the animal age as a P-day range in the abstract (methods needed to know) | 0.65 |

## Counterexamples named before searching

- **Against E1:** the brief's exact slice preparation (spontaneous bursts in immature neocortical slices of a genetic model with an AMPAR arm) found in at least five independent groups, 2018 to 2026; or an in vivo systemic AMPAR block with oligodendrocyte-stage counts in pups from at least two groups.
- **Against E2:** any one of the three capabilities with two or fewer groups after method-term queries.

## Rules for the table

Each entry is a lead on the public record, not a recommendation or an availability statement. Names only as authors of cited records; no contact detail. No dose, regimen, concentration or exposure figure of any compound. Every number carried from a record is labelled with figure or table or abstract, with species and unit (replicate unit). A negative carries date, query and corpus. Depth is stated per row: ABSTRACT, or METHODS (PMC full text opened) with the matched strings.
