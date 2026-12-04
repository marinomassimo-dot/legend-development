# Task for the independent receiver (diff-only read)

You are a reader who has only three files in this folder: `BRIEF_V1_2.md` (a measurement design brief, version 1.2), `CHANGED_LINES_V1_1_TO_V1_2.md` (the whole difference from version 1.1) and this file. Do not open any other file of the repository, do not search the web, do not edit anything except the one report you write. Hypothesis level; nothing here is medical advice; no dose or amount appears or is wanted.

## The defect the repair was meant to close (D1, blocking in version 1.1)
In version 1.1 a "qualified GO to the ceiling ratio" was reachable through outcomes O4 and O8 without the interference positive control (V3b) having passed, contradicting the brief's own V3b ("required for any GO on that domain") and the standard below.

## The standard the brief must agree with (verbatim, from the programme's function-readout map)
"The dominant-negative brief can return GO, but only on an engagement readout (WW1 partner engagement of the tagged wild-type copy per total tag A; E2, the SDR-region partner or kinase readout, is not qualifiable today), only for P47T and the WW1-access question of G372R, and only after qualification (reduction series, dead control, depressor V3b). Q230P: Tier 1 only. Until qualification passes the brief stays NO-GO-capable only. The brief should say 'equivalence of partner engagement', never 'function intact'."

Also from the earlier cold read, what the repair was asked to do besides D1: V3a/V3b failure blocks GO only (it must not void a CONFIRMED shortfall); a Tier-1-only configuration (no qualified Tier-2 readout) is legitimate and never returns a GO; the word "function" is not used where the standard allows only partner engagement; no sentence commits whoever sends the brief to fund, acknowledge or start anything.

## What to do (in this order)
1. **Paths to a GO.** In `BRIEF_V1_2.md`, find every sentence that says or implies GO, "qualified GO", "re-code the reach", or that lowers a priority on a negative-looking result. For each, trace backwards through Section 9 (order of evaluation, outcome table, decisions) and Section 6 (validity conditions, GO gate) and state the set of conditions that must hold for the reader to arrive there. List every path you find. Then answer: **is there any path to a GO that does not require V3a, V3b (for the domain), a qualified Tier-2 readout and an allele inside the GO scope? YES/NO.** If YES, give the path with line numbers of v1.2.
2. **New contradictions.** Using the changed-lines list, look for any changed line that contradicts another line of v1.2 (including lines the list says are unchanged) or the standard above. Check in particular: outcome O7 and O8 definitions against step 4; step 1 against the GO gate; the Tier-1-only configuration against V1, V3 and the outcome table; the allele-scope paragraph against the outcome decisions and the validation-rule table (Section 16).
3. **Mechanical checks of the changed lines.** References to tables, sections and renamed terms (INTERFERENCE, INERT, COMPETITION, IC, CR, [INF], Table 3): any dangling or leftover old name; any place where a letter or word still means two things.
4. **Commitments.** List any sentence that still states or implies that the document's sender funds, pays, acknowledges in writing, schedules or is bound to start work.
5. Anything else you would stumble on as a first-time receiver in the changed lines (at most five items, each with a line number).

## Output
Write `../delegate_output/DIFF_READ_REPORT.md` (relative to this folder: `delegate_output/DIFF_READ_REPORT.md`) with sections 1 to 5, line numbers of v1.2 for every claim, and a first line giving your verdict on item 1 (YES/NO) and the number of contradictions found in item 2. Quote the sentence you rely on. If you cannot decide something from the three files, say so rather than guessing. Finish with one line: the model and effort you ran at, if you know them.
