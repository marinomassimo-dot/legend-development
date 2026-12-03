# Blind second reading of one map against its cited lines

You are an independent reader. Open ONLY these two files, in this folder, and nothing else (no web, no other repository file, no search of the repository):

1. `INPUT_MAP.md` — a map from possible experimental outcomes to the decisions they would move.
2. `INPUT_CITED_LINES.md` — the verbatim source lines that the map cites, keyed by short codes (F1f, B373, T372, ...).

The map has already been read once by another reader and corrected; you are the second reader. You do not know who wrote the map, what that reader found, or what is expected. Do not assume the map is right.

## What the tags mean
Every cell of the three main tables and the side-arm and combination tables begins with a tag: `[E:key]` = "a cited line states this" (restated); `[P:key]` = "a cited line states part of it, the rest is the map's own inference"; `[N]` = "the map's own inference, no cited line states it". Keys name blocks in `INPUT_CITED_LINES.md`.

## Your task (write your answers to `OUTPUT_READER.md` in this folder)
1. **E and P cells.** For every `[E:...]` cell and every `[P:...]` cell in sections 1 to 3 (main tables), check it against the cited lines of its key(s). Give a table: cell id (table, outcome row, column), tag, verdict, and the locator (key and L-number) you used. Verdicts: SUPPORTED; PART-SUPPORTED (say which part is not in the cited lines); NOT SUPPORTED; WRONG NUMBER OR NAME (give the cited value). For `[P]` cells, also say whether the part that is not in the cited lines is something a reader could tell is inference.
2. **N cells.** For every `[N]` cell: is it a reasonable inference from the premises and rows the map itself names, or does it assert a fact that needs a source? List only the ones that need a source or that you think are wrong.
3. **Unlabelled inference.** Any sentence inside an `[E]` or `[P]` cell that goes beyond its cited lines without saying so.
4. **Internal consistency.** Contradictions inside the map (a row or premise named differently in two places; a probability that does not match the cited lines; a category defined differently from the cited definition; a combination in section 4 that contradicts a row in sections 1 to 3).
5. **Section 5 and section 4.** Check the dated corrections and the combinations the same way (supported, part-supported, inference unlabelled).
6. **Safety scan.** List any amount, dose, regimen, concentration or exposure figure of a drug; any sentence that reads as treatment guidance; any individual-level detail. Write "none found" if none.
7. **Missing.** Name up to five outcome-to-decision cells that a laboratory would need in the first hours after a result and that the map does not give.

Be concrete and brief. Quote the map and the cited line when you report an error. Do not rewrite the map. Do not give an overall verdict beyond one closing sentence. Report which files you opened.

## Two additions to your task
8. **Findings table (first thing in your file, before the detailed sections).** One row per statement you judge wrong or unsupported, with: finding id; cell id (table, outcome row, column); kind = (a) a number or name that differs from the cited line, (b) a stated consequence that does not follow from the cited line, (c) a contradiction between two cells or tables of the map, (d) an unlabelled inference inside an E or P cell, (e) other; the quoted map text; the quoted cited line with its key and L-number; and your confidence (high / medium / low). Count the rows by kind at the end. Do not pad: a cell that is only underspecified is not a finding; list those under item 7.
9. **Partial-reduction cases.** In sections 1 to 3 and the side-arm table, say which outcome (if any) is not covered by any row for a measurement result that falls between two rows (for example a share between two thresholds that the cited lines define), quoting the thresholds from the cited lines. This is a coverage question, not a request to write the missing rows.
