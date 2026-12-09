# Domain by age band among held homozygous missense alleles: result (IT, 2026-12-07)

> Public, disease-level; reference genotype class only; hypothesis level; not medical advice. Row RP-061, approved by ADV on 2026-12-07.

**Result: the two groups cannot be told apart in the held table (n small, report age is censored).** No class is claimed and none is excluded. This is the prediction written first (`PREDICTION.md`, sha256 `4ab63c95…30b2`, commit `18628278c`).

## Counts (one per allele; main stratum only)

Group A = at least one case of the allele reported at 15 years or older. Group B = every reported case younger than 15 years. Region rule as fixed in `PREDICTION.md`.

| Region | Group A | Group B |
|---|---|---|
| WW region (1-110) | 2 (P47T, T12M) | 0 |
| SDR core (121-330) | 2 (Q230P, F237L) | 2 (L239R, S304Y) |
| C-terminal tail (331-414) | 0 | 1 (G372R) |
| Linker (111-120) | 0 | 0 |
| **Total** | **4** | **3** |

Outside the main stratum, not counted: three alleles from reports with no seizure disorder or no neurological disease (all in the SDR core by the repository's range). One unnamed missense allele is excluded.

Read of the table: the two WW-region alleles are both in group A, which is the direction one might have hoped for, but with 2 of 4 against 0 of 3 the chance of that arrangement under no association is 6 in 21 (one-sided exact, about 0.29), and the tail allele in group B is outside the SDR core as well, so "outside the SDR core" is 2 of 4 against 1 of 3.

## Why the table cannot carry more

* Q230P, in the SDR core, already has both early deaths and a case reported past 23 years: one allele sits in both groups when the rule is applied to the case rather than to the allele, so a domain cannot separate the groups.
* Most group B alleles are infants at report. The age is the age at the report or last examination, which is censoring by publication, not survival.
* Ascertainment differs: the WW-region alleles were reported through ataxia or adult settings, the group B alleles mostly through infant epileptic-encephalopathy cohorts.
* Three domain placements are the repository's range, not the papers' (residue 12, residue 237 and the SDR alleles generally). **Dated correction 2026-12-09 (IT56, ADV-610 check):** a fourth is G372R. "C-terminal tail (331-414)" is the repository's own region rule, not a source label: Mallaret 2014 (PMID 24369382) places residue 372 in "the C-terminal part of the dehydrogenase/reductase domain"; Piard 2019 Supplemental Table 2 lists it as "No" known functional domain (its SRD label stops before residue 358). Counted in the SDR domain, the G372R cell moves to SDR core group B 3 and tail 0 and 0; "outside the SDR core" reads 2 of 4 against 0 of 3 (6 in 21, the arrangement probability already given for the WW region). The result is unchanged: the groups cannot be told apart in the held table.
* Group A counts only four alleles; one of them (T12M) has homozygosity not confirmed.

## Method and checks

Allele table built from the case table of the F237L placement, then checked cell by cell by an independent sonnet/medium reader given the rules and the sources and no conclusion (each cell for 11 lines; 4 cells corrected: one citation, three status cells that said more than the source). The reader's own application of the rules reproduced the counts above. The allele-level table pairs alleles with report ages and is kept outside git (`/home/desktop/legend_it55_f237l/`, mode 700; sha256 in `SHA256.txt` there).

## Consumer

RP-015 (`decision`: which variant-level premise justifies a functional-rescue hypothesis). Dated line added there: domain alone cannot be told apart between adult-reported and early-reported missense homozygotes in the held table (n small, report age is censored). **The premise sentence does not change**: the premise stays "unmeasured"; no domain-based rescue premise may be built on this table.

## Limits

Figures and supplement of the F237L paper unopened; held sources only; no new data; case overlaps between reports are not fully resolved; the numbers are a placement aid, not rates.
