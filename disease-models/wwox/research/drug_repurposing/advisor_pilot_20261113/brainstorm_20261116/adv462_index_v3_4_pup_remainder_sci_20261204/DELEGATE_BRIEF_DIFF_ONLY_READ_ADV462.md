# Delegate brief: diff-only read (one reader; sonnet, effort medium)

Hypothesis level, research use only. Not medical advice. No outside contact; do not search the web or PubMed; read only the four files named below and write only the one output file named below. If a tool refuses or a page challenges, record it and stop that route.

## What you are given
Folder `delegate_input/` (next to this brief), four files:
1. `1_DIFF_INDEX_V3_3_TO_V3_4.md`: changed lines of a one-page index of measurement briefs, as word-level diffs (`[-removed-]` `{+added+}`; long unchanged stretches are shortened with `...`).
2. `2_QUOTED_SOURCE_LINES.md`: source lines quoted verbatim with their file and line number. These are the only source texts you have.
3. `3_DATED_LINES_AND_WHAT_THEY_POINT_TO.md`: three dated pointer lines that were appended at the foot of three documents, each followed by the source text it points to.
4. `4_DIFF_PACKAGE_COPY_V3_3_TO_V3_4.md`: the same index in its partner-facing copy, changed lines only.

## What to do
You are a second reader of the CHANGED lines only. You do not know what the writer intended beyond what these files show. For each changed passage:
- **A. Question 3 (line 18 of file 1).** Split the new question 3 into its factual clauses (what the pup brief "would keep", what it "names", what it "does not say", what the replacement brief reads, what is asked). For each clause say which quoted source line supports it, or "NOT SUPPORTED by the quoted lines". Then say whether the question as now worded asks the laboratory for anything the quoted lines show is not kept, or is contradictory with them. Say whether a reader who has only the quoted pup-brief lines could answer the question as worded without needing to know anything else.
- **B. Other changed lines (1, 5, 7 of file 1).** Is the changed text consistent with the quoted lines? Is a number added in line 5 supported by a quoted line? Does the new gloss in line 7 read as a gloss of one concept, and could it be misread?
- **C. The three dated lines (file 3).** For each, check that the section, line and number it names match the text it points to (as printed in the file). Quote the mismatch if there is one.
- **D. Any added number, label, code or claim** that no quoted line supports; any amount, dose, concentration or exposure figure; any detail about an individual person. Report each, or write "none found".
- **E. File 4** versus file 1: is every changed line of file 4 explained by a changed line of file 1 (title, line 5, line 18)? Anything else?

## Output (one file, `delegate_output/DIFF_READ_REPORT.md`)
A table with columns: id, passage (file and line), class (BLOCKING = a reader could not answer or would be misled; INCOHERENT; NUMBER; POINTER; WORDING; OTHER), what you found (quote the words), and the quoted line you checked it against. End with one line: counts of BLOCKING / other findings, and "nothing found" for any of A to E where you found nothing. Do not propose a new design; propose at most one corrected wording per finding. Keep the report under 2 pages.
