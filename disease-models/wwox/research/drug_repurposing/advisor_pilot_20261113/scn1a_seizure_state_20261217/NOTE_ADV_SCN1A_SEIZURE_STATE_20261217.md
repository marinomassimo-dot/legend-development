# Slc7a11 in Scn1a+/- mouse hippocampus, recorded seizures versus none observed (GSE112627): one dataset-only observation, no WWOX specificity

ADV disposition, 2026-12-17. Origin: a bounded request of the strategy session (STRATEGY-63, local MEETING) to keep the external seizure-state comparator findable in the public Atlas, because a search by target or by accession did not return it. Class: DATA, dataset only, in a different model (Scn1a heterozygous mouse), not a WWOX model. No ranking, score, tier or treatment claim follows.

## What is kept
One observation, from the already public analysis of the science session (`../atlas_review_sci_20261216/RESULT.md`, finding 3, its script `scripts/slc7a11_bulk.py` and printed output `out/slc7a11_bulk_run.txt`, frozen rule `PREDICTION_RULE.md` Addendum 2):
- Deposit GSE112627 (GEO), bulk RNA of mouse hippocampus, strain [129S6/SvEvTac x C57BL/6]F1, Scn1a+/-, postnatal day 24. Deposited normalised counts, log2(count + 1). The original investigators are the depositors of GSE112627; this note credits them separately from the reanalysis.
- Same genotype, hippocampi from mice with recorded seizures (three pooled libraries, each pooled from 3-4 mice) against hippocampi from mice with no seizures observed (two pooled libraries, each pooled from 12-16 mice): difference of mean log2(normalised count + 1) for Slc7a11 = **-0.335**, Welch two-sided P = **0.069**.
- Other contrasts of the same deposit (same libraries, not independent observations): seizure group versus wild type (three libraries), difference -0.158, P 0.142, which missed the joint criterion fixed beforehand (difference at or below -0.15 and P below 0.05); all mutant libraries versus wild type (five versus three), difference -0.024, P 0.83. The reactive-astrocyte marker Gfap in the seizure group versus wild type moves +2.30 in the same libraries.
- The three recent-seizure libraries lie below both other mutant libraries in the deposited normalised counts (9.93, 10.13 and 10.15 against 10.48 and 10.32); this is a descriptive ordering across five pools, not an estimate of an individual seizure effect.
- The 129-strain columns of the deposit (postnatal day 24) are omitted by the frozen rule and were never analysed.

## Verified by ADV (2026-12-17, from the GEO deposit)
Downloaded `GSE112627_Normalized_counts_file_on_ALL_groups.tab.gz` (sha256 171e8d7fc3a800d0ab4451081d621d5a4dac580e1aa9a9324869f4c13b0f9df7); the Slc7a11 row reproduces the log2 values above, the differences -0.335, -0.158 and -0.024, and the Welch P values 0.069 and 0.142 (own Welch computation, degrees of freedom 2.42 and 3.29). The pool sizes were read from the GEO sample descriptions (pooled hippocampi from 3-4 mice for a seizure library; 12-16 mice for a library with no seizures). Not rerun by ADV: the Gfap value, the decile-matched percentile, the raw-derived CPM ordering, the other two comparator datasets of the same finding.

## Limits that bind any use
- Dataset only; no paper was read for this observation. One evidence origin across all contrasts: they share the same libraries and the two normalisations are not independent comparisons.
- Pools are small (two to three per group) and unequal (3-4 mice against 12-16); the allocation of mice to the seizure and no-seizure pools by recorded seizures may select for severity or other differences; the deposit does not identify the cause of any difference.
- Recorded seizures are an ascertainment, not a measure of injury; do not equate observation of seizures with measured injury.
- Bulk tissue: cell composition is not resolved. Mouse, different gene, different model: no WWOX specificity, no treatment effect, no ranking and no new replication follows. The result neither refutes nor supports the astrocytic Slc7a11 decline in the Wwox neuronal deletion; it keeps a seizure-state contribution of that order open for the hippocampal contrast of germline type (-0.30 in the science session's table).
- Check any comparator by its own accession (GSE112627) as well as by the target name.
