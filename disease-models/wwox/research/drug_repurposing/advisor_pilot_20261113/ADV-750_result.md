# ADV-750 result: the briefs clip the waiting conditions they schedule (2026-12-20)

Reproduced on the existing path, then fixed on the **reader** side. No generator change, no CI call, no API budget used.

## 1. The reviewer's count reproduces exactly
`python3 framework/scripts/scientific_graph.py --json brief <RP-id>` for each of the 37 `waiting` rows of `research_portfolio.tsv`, compared with the row's own `resume_when`:
* **15 of 37 are clipped** (marked `… [excerpt]`); 22 are shown whole. Full lengths of the 15: 276 to 605 characters.
* **6 of the 15 lose at least one date** (ISO date or "5 December 2026" form): RP-004, RP-017, RP-037, RP-042, RP-043, RP-045. My count is the reviewer's, 15 and 6. (RP-056 at 262 to 281 characters is the edge case: shown whole.)
* The cut is **270 characters plus the marker**, so a clipped field is 281 long. The reviewer's "260" is the same cut seen from ADV's own print; the brief's is 270.

## 2. The three cases, before and after
| row | before (shown ends at) | what was hidden | after |
|---|---|---|---|
| RP-043 | "...Re-check 2026-12-21: a date to" | "look, not a delivery date and not proof of arrival (BioStudies returned 403 on 2026-12-06); SCI X and ADV-146 are consumed (aligned 2026-12-14 after STRATEGY-31)": the date is kept, its meaning ("a date to look, not a delivery date") and two later dates are cut | whole, 455 characters, identical to the row |
| RP-045 | "...(iv) " | "the Aqeilan per-line week-16 table becomes public (...). Re-check 2026-12-06 and 2026-12-21. The circuit pilot starts only on (i) to (iii) AND a built structural rival re-fitted to the held numbers": condition (iv), both dates and the pilot condition are gone | whole, 502 characters, identical to the row |
| RP-042 (lost four dates) | "...EEG measure with n, treated model and comparator" | "s; re-check dates 2026-12-21, 2027-03-06 (2026-12-06 done on 2026-12-07)": every re-check date | whole, 342 characters, identical to the row |

After the fix, **37 of 37** waiting rows' briefs show the row's `resume_when` whole (checked by string equality with the row). Total bytes of the 37 briefs: 68,426 after; the extra is the 15 restored tails.

## 3. What was already there, and where the clipping lives
* **The clipping is in the generator** (`brief_rows`, `short(d[field], 270)`, which stores the cut text in the brief index). I did not change it.
* **Field handling already present, which I reused instead of adding a second truncation rule:** the marker itself ("labels marked as excerpts", `framework/manuals/scientific_graph.md` line 20); `brief()`'s own `--note` branch, which already re-reads the full portfolio row with `git show <commit>:<portfolio>` when a seat asks for dated notes; and `correction_pointers`, which by design copies no hidden text for `why_now`, `next_action` and `outcome`, only a field and an offset (a test enforces that no withdrawn wording is copied).
* **What the marker did not carry:** the full length, the row, or any sign that a date had been cut. A seat could see "[excerpt]" and still schedule from the visible half.

## 4. The change (reader side, `framework/scripts/scientific_graph.py`)
* `brief()`: for a research-portfolio node whose `resume_when` ends with the excerpt marker, the field is replaced by the row's text at **the same commit**, and `restored_in_full: ["resume_when"]` says so. The row loader was lifted out of the `--note` branch into `portfolio_row()`; the marker is now one constant, `EXCERPT_MARK`.
* **Deliberately not restored: `decision` and `outcome`.** A first version restored all three and failed an existing test: `outcome` is shown to a preview with offset pointers on purpose, and restoring it would copy hidden tails that may carry withdrawn wording. `resume_when` is the one field that decides when work is due. I checked the hidden part of all 15 clipped conditions for correction, withdrawn or retract words: none. `decision` is also clipped (RP-043's is 314 characters); it does not schedule, so it stays an excerpt; that is a decision, not an oversight.
* Test added: `test_a_clipped_waiting_condition_is_restored_from_the_row_at_the_commit` (stored brief is clipped and lacks the date; the read brief equals the row; a whole condition is untouched and carries no `restored_in_full`). Suites: test_scientific_graph 24 OK, test_pages OK, test_curator OK, test_tool_routing OK, legend_lint WARN with no BLOCK.

## 5. The question underneath
A seat that reads a brief through `scientific_graph.py brief` now sees the condition that decides when the work is due, for all 37 waiting rows. A seat that prints portfolio rows another way (ADV's 260-character cut per field, `debt_report.py` which cuts `resume_when` to 110 characters, `strategic_advisor.py portfolio`) is unaffected: those are separate print paths I did not change. The lesson of ADV-748 stands for them: print the whole field, or open the row.

## 6. Labelled inferred, not measured
* That the clipped text in the stored index is the only place a brief is cut for the seats that read it; the atlas MCP tools were not checked.
* That 15 and 6 stay true: they are the state of the portfolio at `development/main` on 2026-12-20; a row edited tomorrow changes both.
* The unrestored `decision` field: not measured for how often it hides something that schedules work.
