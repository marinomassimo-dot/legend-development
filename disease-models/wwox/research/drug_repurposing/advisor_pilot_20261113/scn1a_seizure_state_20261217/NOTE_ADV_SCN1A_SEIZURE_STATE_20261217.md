# Slc7a11 in Scn1a+/- mouse hippocampus, recorded seizures versus none observed (GSE112627): one dataset-only observation, no WWOX specificity

ADV disposition, 2026-12-17. Origin: a bounded request of the strategy session (STRATEGY-63, local MEETING) to keep the external seizure-state comparator findable in the public Atlas, because a search by target or by accession did not return it. Class: DATA, dataset only, in a different model (Scn1a heterozygous mouse), not a WWOX model. No ranking, score, tier or treatment claim follows.

## What is kept
One observation, from the already public analysis of the science session (`disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/atlas_review_sci_20261216/RESULT.md`, finding 3, its script `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/atlas_review_sci_20261216/scripts/slc7a11_bulk.py`, printed output `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/atlas_review_sci_20261216/out/slc7a11_bulk_run.txt` and frozen rule `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/atlas_review_sci_20261216/PREDICTION_RULE.md` Addendum 2):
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

## Exploratory follow-up, 17 December 2026

All three recent-seizure pools had lower hippocampal Slc7a11 than either pool with no seizures observed. The ordering held in the deposited normalised counts and in counts per million (CPM) calculated from raw gene counts. This post hoc observation reuses the same five libraries. Both scales depend on the same RNA molecules.

| GEO sample | Recent seizures | Deposited column | Normalised count | Slc7a11 reads | Assigned gene counts | CPM |
|---|---|---:|---:|---:|---:|---:|
| GSM3074527 | Recorded | 3 | 1134.69 | 1705 | 22026211 | 77.41 |
| GSM3074528 | Recorded | 2 | 1116.71 | 1469 | 19553419 | 75.13 |
| GSM3074529 | Recorded | 1 | 972.98 | 1329 | 21298295 | 62.40 |
| GSM3074530 | None observed | 4 | 1430.47 | 1105 | 11606720 | 95.20 |
| GSM3074531 | None observed | 5 | 1280.06 | 1538 | 17813918 | 86.34 |

Strategy rechecked the SCI_CODEX comparison against [GSE112627](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE112627). Run [check_order.py](check_order.py) with the directory containing the GEO RAW tar and normalised count file as its sole argument. It checks both file digests and matches each raw library to one normalised column by proportionality across 24,421 gene counts. CPM uses their sum per library. The first and third columns exchange positions within one group relative to accession order.

**Question to revisit.** Does lower Slc7a11 track the interval since a recorded seizure within genotype? Reopen when an independent hippocampal series links individual samples to the recording window, seizure timing and baseline severity. Compare recent events with equally monitored event-free intervals at comparable age. Keep incomplete coverage unclassified. A consistent decline near an event followed by attenuation with time would favour a transient state component. A difference already present before documented onset would favour pre-existing susceptibility. Compare cell composition and injury separately, since injury may also be downstream. Neither direction alone identifies causality or transfers the result to WWOX.

## Companion genes in the same libraries, 17 December 2026 (ADV, competing reading)

Strategy's within-library ratios (Slc7a11 over Slc1a2 -1.1%, over Slc1a3 +5.7%, seizure versus no-seizure libraries, ADV reproduced both from the deposited file) show that Slc7a11 moves with these two astrocyte-enriched transporters. They do not show that composition explains it, because the denominators themselves move: in the same five libraries (deposited normalised counts, log2 of the ratio of the seizure mean to the no-seizure mean) Slc1a2 -0.31, Slc1a3 -0.40, Glul -0.65 and Gja1 -0.44, while Aqp4 +0.75, Aldh1l1 +0.41 and Gfap +1.85. Slc7a11 itself is -0.34. The apparent size of a ratio therefore depends on the denominator chosen: -1% against Slc1a2, +6% against Slc1a3, -22% against the mean of Aqp4, Aldh1l1, Glul and Gja1, and -47% against the mean of Aqp4 and Aldh1l1 (all six seizure and no-seizure library pairs lower in the last two). A shared state of reactive astrocytes, in which homeostatic transporter genes fall while reactivity markers rise, is the strongest competing reading; this dataset cannot separate it from a Slc7a11-specific change. Same five libraries, so this adds no independent evidence. A discriminating comparison would use animals (at least three per group, not pools) matched for age and region, with seizure timing recorded, and prespecified panels of homeostatic and reactive genes.
