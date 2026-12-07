# Pre-registration: where the newest decision note sits in portfolio rows (IT54, 2026-12-07)

Fixed before any offset was computed. Assigned by ADV on 2026-12-07 after the Atlas decision test
(`../../atlas_eval_20261207/RESULT_ATLAS_DECISION_TEST_20261207.md`): in D1 the decisive notes sit past
character 7,500 of the `RP-054` row and one arm never read that far. Read-only: the portfolio is not
edited.

## Object

`disease-models/wwox/research/drug_repurposing/research_portfolio.tsv` at `development/main` commit
`d54cdce11`: every data row (header excluded). The header lists, in order: `id theme opportunity
decision priority why_now next_action status sources mandate_id resume_when outcome updated_utc`.

## Definitions

* **Row text** = the row line with its fields joined by single tab characters, as stored. Offsets are
  0-based character counts into the row text (not bytes).
* **Row length** = length of the row text.
* **Dated token** = a match of `20\d\d-\d\d-\d\d` anywhere in the row text.
* **Latest dated token** = the token with the greatest calendar date. If several tokens carry that date,
  the one with the smallest offset (first occurrence) is used and the count of occurrences is reported.
  `updated_utc` is itself a dated token and is counted like any other.
* **Decision note** = a segment of the row text, split on ` || ` and on ` | `, that contains a dated token
  and the substring `ADV` or `decision` or `DECISION` or `Decision`. The **latest decision note** is the
  one holding the greatest calendar date; its offset is the offset of its first character.
  A row with no such segment is reported as `none`.
* **Field start offsets** = offset of the first character of each column in the row text, for `decision`,
  `status`, `next_action` and `resume_when`.
* **Beyond N** = offset greater than N. N takes the values 1,000, 3,000 and 7,500 (the last is the Atlas
  observation).

## Outputs

1. Per row: id, row length, offset of the latest dated token, offset of the latest decision note, start
   offsets of the four fields, which column holds the latest decision note.
2. Counts of rows with the latest decision note beyond each N, and of rows whose length exceeds each N.
3. The distribution of field start offsets of `decision`, `status`, `next_action` (min, median, max).

## Proposal rule

The proposal is ONE convention, chosen from existing columns before any new column is considered: a leading
sentence `CURRENT <date>:` carrying the latest decision, placed at the start of the existing column whose
start offset is at most 1,000 in every row (if more than one qualifies, the earliest in column order).
A new column is proposed only if no existing column qualifies. Before/after is shown for three rows: the
row with the greatest offset, the `RP-054` row, and one row whose latest note is already within 1,000.
The sentence is composed from the row's own latest decision note; nothing is added to it.

## Check

A reader that sees only this file and the TSV recounts the per-row table with its own method. Any
disagreement in a count is resolved by reading the row, and recorded here.

## Amendment 1 (2026-12-07, AFTER the as-fixed counts were computed)

The as-fixed rule was run first; its full output is `COUNTS_AS_PREREGISTERED.txt` (59 rows; latest decision
note beyond 1,000 / 3,000 / 7,500 characters: 28 / 16 / 11). It has two defects, both seen in that output:

1. Splitting only on ` || ` and ` | ` leaves a field boundary inside a segment, so for 26 rows the "note"
   starts at offset 0 (the id) and its offset says nothing about where the note sits.
2. Dates after the snapshot day (re-check and resume dates such as 2026-12-21) win "latest", although
   they are plans, not decisions.

Amended rule, used for the proposal and reported beside the as-fixed counts, never instead of them:
segments are split also on the tab character; dated tokens later than 2026-12-07 are ignored when choosing
the latest token or note. Everything else is unchanged.
