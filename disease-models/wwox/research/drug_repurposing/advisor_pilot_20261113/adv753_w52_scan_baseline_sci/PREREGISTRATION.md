# ADV-753 pre-registration: the harmonisation rule, fixed before any outcome was read

Written 2026-12-21 about 00:50 Rome, Science seat (sci_xr_20261220), before the first baseline search was run.
Order of work: the baseline first (the pre-registered stop), the W52 scan second. Stated in advance so a headroom cut cannot hide which half was done.

## What counts as a baseline paper

A paper counts only if ALL of these hold, read from the abstract or text, not from a title:
1. It reports children with a **genetically confirmed developmental and epileptic encephalopathy (DEE) or early-onset epilepsy**, in one named gene or in a stated gene set.
2. The gene is **not an ion-channel gene** (excluded: SCN*, KCN*, HCN*, CACNA*, GABR*, GRIN*, CLCN*, and other channels). Reason: channel genes are not neutral for this drug class (ADV-691 section 2).
3. It states a **numerator and a denominator** for a drug-resistance label (n labelled / n evaluable). A percentage with no n is recorded but not used for the stop.
4. It is a cohort or series. Single case reports are excluded. A literature review is counted only as one "review of reports" row and flagged, because it inherits the severe-pole route by construction.

## Definition tiers (never pooled across tiers)

- **T1:** the ILAE 2010 definition: failure of two tolerated, appropriately chosen and used antiseizure schedules, as monotherapy or in combination, to achieve sustained seizure freedom. A paper counts as T1 only if it says so or cites the ILAE criterion.
- **T2:** another stated criterion (a different number of drugs, a seizure-frequency threshold, a duration).
- **T3:** the label with no definition given.

The baseline used for the stop is the **T1 value**. T2 and T3 values are reported beside it as a range and are **never** merged into it. A WWOX cohort whose definition is unknown (ADV-691 item 4) can be compared only with the tier it turns out to match.

## Ascertainment route (recorded for every paper)

Tertiary epilepsy or genetics centre; genetic-testing referral cohort; registry or multi-centre consortium; population or birth cohort; literature review of reported cases. The WWOX series is a "sequencing of a severe-epilepsy child" route, so the closest match is the first three, in that order. A population or birth cohort is **not** a match.

## Matching and what the number is allowed to do

- Per-gene fractions are reported **one gene at a time**. A pooled value, if given, is weighted by n, labelled as pooled, and not used alone for the stop.
- Following ADV's amendment of 2026-12-20: a value at or above 0.8 **retires 12 of 13 as positive support drawn from the overall label**. It does not prove ascertainment and does not exclude a selective effect on one mechanism.
- At or below 0.6, nothing is promoted and the class contrast is recorded as untestable at this resolution.
- Between 0.6 and 0.8, or a range that crosses either line, or an unmatched baseline, or a mixed definition, or no T1 value: **unresolved**, written as unresolved. No selection by numerical proximity to the stop.
- If no matched T1 baseline with n exists: **"not estimable"** is the result, and the brief says that bounds the strand.

## Scope limits kept from the brief

Public free routes. Abstract depth is allowed and is labelled per row. No PDF request. No individual-level data and no dose or regimen figure. Receipts: any full-text read by the normal route owes a `FULLTEXT_READ_RECEIPT`; I record the owed list in the result and do not write to the ledger in this window.

## The scan half

PubMed by entry date from 2026-12-18 (the end of ADV-666's window), query forms stated in the result. Each hit is checked against the repository by PMID, DOI and title with the routed tool, not by grepping the two large registries. The human-only WOX1 probe is a separate query and a separate table. Each hit is tested against the typed conditions of RP-062, RP-037 (delta check) and RP-008, quoted from the portfolio rows read on 2026-12-21.
