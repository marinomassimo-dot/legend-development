# ADV-753 result: week 52 scan and the drug-resistance baseline

Seat: Science (sci_xr_20261220). Run 2026-12-21, about 00:30 to 01:30 Rome. The harmonisation rule was fixed first in `PREREGISTRATION.md` (same folder), before any outcome was read.
Order done: **baseline first, scan second.** Item (2) of the brief (control-gene response) was **not done** in this window; see "What was not done".
Depth: **PubMed abstract depth for every row except one**, labelled per row. Full text was read for one paper only: Oliver 2023, PMID 36779245, PMC10952634, via the PubMed full-text tool. A receipt is owed for that read and was **not** recorded by me (see "Receipts"). Nothing is medical advice; no dose or regimen figure appears.

## Answer first

1. **Does a baseline exist at all? No matched baseline was found, so the pre-registered stop does not fire.** None of the non-channel genetic DEE papers I reached states the ILAE definition (tier T1), so a T1 baseline is **not estimable** from what I reached. The values I could read (all tier T3, abstract depth) run from about 0.25 to about 0.82 across six genes or gene reviews. That range crosses both the 0.6 line and the 0.8 line, which the pre-registered rule calls **unresolved**, not a value.
2. **So the stop reads: neither branch.** The 0.8 branch (retire "12 of 13" as positive support drawn from the overall label) is not triggered. The 0.6 branch (record the class contrast as untestable at this resolution) is not triggered by a measured value, though the contrast is untestable on other grounds already in ADV-691 section 6.
3. **Item (4), the resistance definition of the 13-child table: none is stated.** The table is Oliver 2023 Table 2 (PMID 36779245). The Methods and the table legend give no definition of drug resistance. The text says the epilepsy "was resistant to antiseizure medications (ASMs) in all patients, except Patient 5", with drugs "used single or in combination". That is tier T3. 12 of 13 is 0.923 (the paper's Table 3 prints 92%, and 97% for the 62 published cases).
4. **Scan: zero new records by PubMed entry date since 2026-12-18, and the four since 2026-12-01 are the four ADV-666 already listed.** No hit meets a typed condition of RP-062, RP-037 or RP-008.

## Part 1: the baseline

### Rows read (non-channel genes only; no channel gene is in the table)

All fractions are as each abstract states them. "n not in abstract" means I recorded the percentage and did not use it for the stop, per the pre-registered rule.

| Gene or set | PMID (DOI) | Fraction labelled drug-resistant | Tier | Ascertainment route | Depth |
|---|---|---|---|---|---|
| SYNGAP1, 99 children, 68 with epilepsy | 41914539 ([DOI](https://doi.org/10.1111/cge.70168), Clin Genet 2026) | "approximately one-third"; n not in abstract (SH3 domain subgroup 2 of 13) | T3 | Retrospective hospital cohort, China | Abstract |
| SYNGAP1, adults, 14 | 38045990 ([DOI](https://doi.org/10.1212/NXG.0000000000200105), Neurol Genet 2023) | 10 of 14 = 0.714 | T3 | Recruited through physicians and patient-organisation groups; adults, median 21 years | Abstract |
| SYNGAP1, 11 caregivers surveyed | 38958060 ([DOI](https://doi.org/10.5664/jcsm.11246), J Clin Sleep Med 2024) | 77.8% of those with epilepsy (82% of 11); my arithmetic gives 7 of 9, not printed | T3 | Online caregiver survey | Abstract |
| STXBP1, 28 children (24 with DEE) | 42247924 ([DOI](https://doi.org/10.1016/j.seizure.2026.05.001), Seizure 2026) | 7 labelled drug-resistant; the abstract gives no denominator for the label (7 of 28 = 0.25, 7 of 24 = 0.29) | T3 | Single tertiary children's hospital, Beijing | Abstract |
| AFG2A (SPATA5), 51 individuals | 41933351 ([DOI](https://doi.org/10.1186/s13023-026-04204-w), Orphanet J Rare Dis 2026) | 82.35%; n for the label not in abstract | T3 | Systematic literature review (45) plus 6 own patients | Abstract |
| ALG13, 100 included | 42418860 ([DOI](https://doi.org/10.1016/j.seizure.2026.07.002), Seizure 2026) | 57.1% of cases with outcome data; n not in abstract | T3 | Systematic literature review and pooled analysis | Abstract |

Read and not usable as a baseline row: PCDH19 China (39146709, 30 patients, "seizures were successfully controlled in 15", no drug-resistant count); STXBP1 534 individuals (35190816, the abstract carries no resistance fraction); CDKL5 Italy 34 patients (38874638, "drug-resistant nature" asserted, no n); CDKL5 systematic review (40834685, "highly drug-resistant", no n). Cohorts selected for resistance (for example exome sequencing in drug-resistant epilepsy, 30868116) cannot give a baseline by construction and were not used.

### What the rows allow and forbid

- **The pre-registered tiers did their job.** Under the rule fixed in advance, no row is T1, so there is no value to compare with 0.8 or 0.6. The tempting move, taking the nearest number to a stop, is the one the amendment forbids.
- **The range is wide for a reason I can name only as a limit.** The six T3 values differ in gene, age, route (hospital cohort, volunteer registry, caregiver survey, literature review) and in what the denominator is. They are not matched to the WWOX series, which is early-infantile, sequenced because of severe epilepsy, and reported in the literature or by consortium centres.
- **The WWOX figure itself is a literature figure too.** Oliver 2023 reports 92% (12 of 13, its own cohort) and 97% (62 published cases, about 60 of 62 by my arithmetic) with no stated definition. A literature-review row for another gene (AFG2A 82%, ALG13 57%) inherits the same severe-pole route, so it is the nearer comparison, and those two sit on opposite sides of the line from each other.
- **Dated disagreement, offered not asserted:** a baseline from "other genes" is only informative if matched on route and phenotype. The brief's stop, as written, takes one number. On what I could read, the number depends mostly on which gene is picked. I think the stop is workable only with a matched early-infantile set that states the ILAE definition and n. I did not find one at abstract depth. A candidate worth a full-text look is the 2026 burst-suppression EIDEE cohort (PMID 42190144, Neurology, 110 patients, [DOI](https://doi.org/10.1212/WNL.0000000000218013)); its abstract carries no resistance fraction, so I cannot say whether it qualifies. That is a next target, not a finding.

### Item (3): later WWOX series with per-drug outcomes and denominators

None at abstract depth. The newer WWOX records (all already known to the repository by PMID) are:
- Argentina case series, 7 patients (42721537, Seizure Nov 2026, [DOI](https://doi.org/10.1016/j.seizure.2026.08.027)): "Epilepsy was drug-resistant in all"; no per-drug outcome in the abstract; full text not read.
- Vigabatrin MRI changes, 2 children (41442931, [DOI](https://doi.org/10.1016/j.pediatrneurol.2025.12.001)) and a single case with a literature review (42193054, [DOI](https://doi.org/10.3390/cimb48050449)): not per-drug efficacy series.
So the RP-016 reopening condition (about 50 or more exposed children with per-drug outcomes and denominators) is **not met** at this depth.

## Part 2: the week 52 scan

| Instrument | Result |
|---|---|
| PubMed, `WWOX`, entry date 2026-12-18 to 2026-12-21 | 0 records |
| PubMed, `WWOX`, entry date 2026-12-01 to 2026-12-21 | 4 records: 43115778, 43173287, 43135548, 43134343 |
| PubMed, `WOX1` probe (kept separate), entry date 2026-12-01 to 2026-12-21 | 1 record: 43199789 ([DOI](https://doi.org/10.1111/ppl.71210)), a plant WUSCHEL-related homeobox gene family study in sugar beet. It is not WWOX and not human, so it is excluded from the human-only probe. It mentions an interaction with an S-adenosylmethionine decarboxylase, which has no bearing on any WWOX row |

The four since 12-01 are exactly the four in ADV-666's table, which records each as already in the repository. I did not re-check them individually.

**Typed conditions, tested hit by hit:**
- **RP-062** (a new independent WWOX-system drug arm or gene-addition replication is published, or the operator answers): no hit is one. Not met.
- **RP-037** delta check (a replicate blot placing a cortex or midbrain survivor below 50 percent of WT, a measured WWOX fraction at a residue-matched stop with and without the matching suppressor tRNA, or a per-animal endpoint with its regional WWOX fraction): no hit is one. Not met.
- **RP-008** (a new investigation or open-question row names one of its sources, or the operator supplies files): no new hit does. Not met.
- **Nothing reopens RP-062 or RP-037.**

**Limits (the same as ADV-666's, stated again):** one instrument (PubMed entry date), a single query form, no preprint sweep, no second search engine. A record entering PubMed after this look, or an item published on a preprint server only, would not show. The result is "zero new by PubMed entry date since 2026-12-18", not "zero new by every route".

## What was not done

- **Item (2), control-gene sodium-channel-blocker response by seizure type: not searched.** I chose the baseline and the scan first, as ADV allowed, and stopped before this. It is not absent, it is unlooked-for.
- **No full-text read of the baseline rows.** Their definitions, denominators and ascertainment details could change several rows. Most are open access; none was opened. This is the single largest limit on part 1.
- **The Argentina WWOX series was not opened** past its abstract.
- **No preprint or conference sweep.** No classifier block occurred in this window.

## Receipts

- Owed: `FULLTEXT_READ_RECEIPT` for Oliver 2023, PMID 36779245, PMC10952634, read through the PubMed full-text tool for the definition question. The repository already references this PMID in many files, so a receipt may exist; I did not check the ledger and did not write to it, because recording one changes tracked state and costs a ranking regeneration. ADV to decide.

## Paste lines (dated 2026-12-21, SCI, ADV-753) for ADV to apply

- **RP-016:** W52 baseline look (abstract depth): no T1 (ILAE-defined) drug-resistance baseline with n found for non-channel genetic DEEs; six T3 values range 0.25 to 0.82 across routes (hospital cohorts, volunteer registry, caregiver survey, literature reviews), crossing both stop lines, so the pre-registered stop is UNRESOLVED, not fired; WWOX's own 12 of 13 (Oliver 2023 Table 2) carries no stated definition (T3); a matched early-infantile set with ILAE definition and n is the missing piece; item 2 (control-gene response) not searched; no per-drug WWOX series with denominators.
- **RP-062:** W52 scan (SCI, PubMed entry date since 2026-12-18: 0 records; since 2026-12-01 the same four as ADV-666): condition NOT met; limit one instrument, no preprint sweep.
- **RP-037:** W52 delta check: no hit measures a WWOX fraction at a residue-matched stop, a replicate blot or a per-animal regional WWOX fraction; condition NOT met.
- **RP-008:** W52: no new investigation row names a listed source and no files supplied; condition NOT met. The human-only WOX1 probe returned one record, a plant WOX gene paper, excluded.

## Files

`PREREGISTRATION.md` (rule fixed before outcomes), this `RESULT.md`. Working extracts stayed in the job temp directory and are not kept. No tracked file was edited, nothing was committed, no ranking or portfolio row was changed.
