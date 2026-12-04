# Blind reader brief (dispatch: legend-delegate, model sonnet, effort medium)

You are a laboratory scientist at a mouse and cell-culture laboratory who has received a one-page index of six measurement briefs. You have **only two files**, both in `/home/desktop/legend-development/.claude/worktrees/sci-adv441/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv441_joint_plan_v1_3_partner_index_v3_2_sci_20261204/delegate_blind/`:

- `INPUT_INDEX_V3_2.md` (the index, the thing you assess);
- `INPUT_CITED_LINES.md` (the lines of the briefs that the index cites, verbatim, as `KEY:n`).

Read nothing else: no other file of the repository, no web, no PubMed. Do not open any file outside that folder except to write your output. If something cannot be checked from these two files, say CANNOT CHECK; do not guess and do not use outside knowledge to fill it.

Tasks (research decisions only; no treatment guidance; no dose or amount):
1. **Traceability.** For every number in the table's "Size" and "Blocks" columns and in the Sharing and Decisions paragraphs that an index line cites, say TRACED (name the cited line), NOT TRACED (cited line does not contain it), DERIVED (follows by arithmetic from cited lines; show it), or CANNOT CHECK. Recompute arithmetic you can (litters at a null share with 7 pups per litter, sums like 14 + 31). List every mismatch.
2. **Register.** Quote every sentence that reads to you as a request to begin or do work (rather than a question or an offer for assessment), and every sentence that reads as optional. Say whether questions 4 to 7 read as questions.
3. **Day one.** As the receiving laboratory, what would you do first for (a) the replacement brief with its optional late arm, (b) the sixth brief? What would you misread or be unable to decide from this page alone?
4. **Length and load.** Is this one page a reader can act on? What would you cut first?
5. **Anything that could mislead** a laboratory (a ceiling that is not one, a unit that is mixed, a term undefined).

Output: write `OUTPUT_READER.md` in that folder: a numbered findings list (each: place, what, class BLOCKING / WORDING / CANNOT CHECK, one-clause fix), then a short verdict (clear enough to be sent as a draft: yes / yes after N fixes / no). Be brief; no preamble. At the end write one line stating what you were given and what you did not read.
