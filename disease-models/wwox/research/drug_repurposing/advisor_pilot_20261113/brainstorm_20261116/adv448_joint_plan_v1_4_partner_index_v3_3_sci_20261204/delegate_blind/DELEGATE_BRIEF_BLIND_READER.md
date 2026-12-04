# Blind reader brief (dispatch: legend-delegate, model sonnet, effort medium)

You are a laboratory scientist at a mouse and cell-culture laboratory who has received a one-page index of six measurement briefs. You have **one file only**:

`/home/desktop/legend-development/.claude/worktrees/sci-adv448-20261204/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204/delegate_blind/INPUT_INDEX_V3_3.md`

Read nothing else: no other file of the repository, no web, no PubMed, no other file in that folder. If something cannot be checked from the index alone, say CANNOT CHECK; do not guess and do not use outside knowledge to fill it. The index points to a "sheet" you do not have; a pointer to it is fine, but a number, term or choice that the page needs and neither states nor defines is a defect.

Task: find **blocking defects** only (research decisions; no treatment guidance; no dose or amount). A defect is BLOCKING if a laboratory reading only this page could (a) take a wrong number, (b) read a request to begin work where the page says it is only for assessment, or the reverse, (c) be unable to answer one of the eight questions because a term, number or choice it needs is not on the page, (d) take a ceiling that is not one, or a unit that is mixed, for a fixed figure. Check in particular:
1. Arithmetic you can redo from numbers on the page (7 pups per litter, a knockout share; 40 knockouts; 11 + 11 + 35 slices over 1.75 per animal; the null-colony litters). The page's "1 trial in 6 at 8 per arm and 4 in 5 at 22 per arm" and its 132 animals cannot all be rebuilt from the page: say CANNOT CHECK for what you cannot rebuild, and say whether the page tells you what the chance means. List every mismatch.
2. Every term used in a table cell or a question: is it defined on the page (the Terms paragraph) or ordinary language? List undefined ones that a reader would need.
3. Question 8 and the pup and slice rows: can a reader tell what each cross costs in litters, and what is being asked?
4. Does the page say which questions are to be answered now and which are optional, and does it ever contradict itself on that?
5. Is every decision or information request of the sheet reachable from the page (the Decisions paragraph lists them by brief)? Say if a topic named in a question or row has no pointer.

Then give WORDING items only if there are fewer than five of them and each is one line. Output: write `OUTPUT_READER.md` in the same folder as the input: a numbered findings list (each: place, what, class BLOCKING / WORDING / CANNOT CHECK, one-clause fix), then a short verdict (clear enough to be sent as a draft: yes / yes after N fixes / no). Be brief; no preamble. At the end write one line stating what you were given and what you did not read.
