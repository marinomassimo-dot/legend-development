# ADV-751 result: the two other prints of a waiting condition (2026-12-20)

## 1. The check you asked for first
Neither `framework/scripts/debt_report.py` nor `framework/scripts/strategic_advisor.py` has a commit since ADV-750 (`7607a3097`); `git log 7607a3097^..development/main -- <both files>` is empty. ADV-750 and my checkpoint amendment (`7cb1a2e8d`) touched neither. Confirmed.

## 2. The two paths
| path | prints `resume_when`? | what it does | change |
|---|---|---|---|
| `debt_report.py`, `portfolio_block` | **yes, for the oldest waiting row only** | cut it at 110 characters with **no marker**: nothing on the line says it was cut | **fixed: printed whole** |
| `strategic_advisor.py portfolio` (text brief, `portfolio_brief`) | **no**: the line is id, priority, state, execution, opportunity and `next_action`; the `resume_when` hits in its output are `next_action` prose that mentions the word | the condition is not shown at all | **none, as you said: not changed to be safe** |
| `strategic_advisor.py portfolio --id RP-042` and `--json` | yes | whole row, 342 characters for RP-042, no cut | none needed |

So the two outputs are not alike. The strategic-advisor brief does not mislead, because it never offers a clipped condition: it offers none. A seat scheduling from that text brief gets no condition at all and must open the row or call `--id`; that is a different gap (an omission, announced by nothing), and I did not widen the brief to fill it.

## 3. The change (`debt_report.py`, one line)
`resume_when` of the oldest waiting row is printed whole, whitespace folded to one line. I chose "whole" over "announced clip": the row is already in memory (no row access problem), the report prints one such line, and a whole field cannot be mistaken for anything. The restoration code of ADV-750 (`restored_in_full`, `portfolio_row`) is not needed here and not reused: that was for a stored, already-cut brief; this path cuts the live row itself. No other field touched; no `outcome`, no `decision`.
Test added: `test_a_long_resume_when_is_printed_whole_never_cut` (a 300-character condition is the end of the printed line). `test_debt_report.py`: 20 OK.

## 4. Before and after, the two rows with most to lose
The old function (`git show` of the file at `development/main`) and the new one, each fed the real row of the portfolio as the oldest waiting row:
| row | before | after |
|---|---|---|
| RP-042 | 110 of 342 characters, ending "...on 5 Dec 2026 or its virtual gallery, SfN NANO11.01 slides " (no marker; all four re-check dates are in the hidden part) | 342 of 342, equal to the row, ending "...dates 2026-12-21, 2027-03-06 (2026-12-06 done on 2026-12-07)" |
| RP-045 | 110 of 502, ending "...(ii) per-animal EEG with cell identity and age in public m" | 502 of 502, equal to the row, ending "...AND a built structural rival re-fitted to the held numbers" |
Today the real report prints RP-003 as the oldest waiting row (updated 2026-11-22), whole.

## 5. Labelled inferred, not measured
* That no other print of `resume_when` exists: I searched `framework/` for the field name (`debt_report.py`, `strategic_advisor.py`, `scientific_graph.py`, the debt tests) and found these; other scripts that print portfolio rows by other names were not read.
* That `outcome`'s `resume_when` (a different field, in a saved evaluation's Outcome block, printed at `strategic_advisor.py` lines 1762 to 1766 with its own cuts on neighbouring fields) is out of scope: it is not the portfolio row's field, and I did not change it.
