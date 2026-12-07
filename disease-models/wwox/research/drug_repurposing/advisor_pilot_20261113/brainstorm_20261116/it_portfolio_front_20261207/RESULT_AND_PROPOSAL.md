# Portfolio rows: where the newest decision note sits, and one front convention (IT54, 2026-12-07)

> Public, disease-level. Read-only audit; `research_portfolio.tsv` was not edited.

Rule: `PREREGISTRATION.md` (Amendment 1 made after the as-fixed counts). Data: the portfolio at
`d54cdce11`, 59 rows. Counts: `COUNTS_AS_PREREGISTERED.txt` (rule as fixed) and `COUNTS_AMENDED.txt`.
Independent recount: a sonnet/medium reader with only the rule and the TSV (asked sonnet/medium, read back claude-sonnet-5-5 / medium, 4 turns;
its script and output are `RECOUNT_INDEPENDENT_OUTPUT.txt`). It reproduced every
as-fixed count and every per-row figure compared (RP-054, RP-042, RP-043).

## Counts

| Beyond N characters | latest decision note (as fixed) | latest decision note (amended) | rows longer than N |
|---:|---:|---:|---:|
| 1,000 | 28 | 34 | 56 of 59 |
| 3,000 | 16 | 16 | 31 |
| 7,500 | 11 | 11 | 19 |

* The longest rows are `RP-040` (66,625 characters, newest note at 35,897 in `outcome`), `RP-046` (42,550),
  `RP-017` (34,262) and `RP-054` (28,013, newest note at 23,639 in `next_action`).
* The column that holds the newest note is mostly `next_action` (33 rows, amended count) or `outcome`
  (10): the free-text columns grow at the end of the row, after the short fields.
* Start offsets of the fields a reader looks for: `decision` median 315, max 3,644; `next_action` median
  779, max 3,860; `status` median 2,060, max 30,320 (a status flag can sit past the point a shallow read
  stops); `resume_when` median 2,234, max 31,052.
* Eight rows have no dated decision note under the amended rule (their only dated tokens are plain dates).
* `RP-040`: `updated_utc` says 2026-12-04, its newest note is dated 2026-12-05: the date field lags.

## Proposal: one convention, no new column

Only `id`, `theme` and `opportunity` start within 1,000 characters in every row (largest start offsets 0, 7
and 226). The rule's tie-break (earliest column) would pick `id`, a join key, and `theme` is a grouping
label; both are rejected here as a judgement made after the counts. **Convention:** the `opportunity` field
begins with `CURRENT <date> (<ADV-id or actor>): <the row's latest decision, one or two clauses>.`, followed by
the existing text. Whoever appends a dated decision note replaces the CURRENT sentence in the same edit.

Before and after (opening of the row; the CURRENT sentence is composed from the row's own latest decision
note and adds nothing):

| Row | Before: where the newest note sits | After: what a reader meets in the first characters |
|---|---|---|
| `RP-040` | character 35,897 of 66,625, in `outcome`; the row opens with "Is the low cerebellar WWOX after neonatal ICV AAV9-hSynI a property of the platform ..." | `CURRENT 2026-12-05 (ADV-478): source-level review of the radiprodil and perampanel round claims: 15 of 22 rows reproduce, 1 fails as worded, 1 partly, 5 not checkable; radiprodil next-step conflict stands until a measurement.` then the existing question |
| `RP-054` | character 23,639 of 28,013, in `next_action`; the row opens with "One cheap discriminating readout: OPC stage ratio ..." | `CURRENT 2026-12-07 (ADV-591): the saracatinib pair names OPC markers but no unit, n or timing; the comparator (Knowles 2022, held full text) shows OPC proliferation and myelin up after absence seizures, so the stage direction after seizures is model-class dependent; no new template for the pup readout.` then the existing readout |
| `RP-007` | character 211 of 1,138, already near the front | `CURRENT 2026-11-17 (ADV, delivered by HE): scout W41-W47 triaged (10 + 32 rows: 27 WATCH, 7 REJECT, 6 TRIAL, 2 ADOPT).` then "Triage relevant older scouting signals as well as new ones". Short rows gain little; the convention is for rows past about 1,000 characters |

## Limits

* The convention goes stale if the writer forgets to replace the sentence; a small check could compare the
  CURRENT date with the newest note date. Not built and not proposed as a gate.
* A tool that prints the newest note per row at call time would help tool readers without any edit, but
  not a reader who opens the TSV directly, which is the case the Atlas test measured.
* Counts rest on a date-plus-keyword definition of a decision note; eight rows have none under it.
