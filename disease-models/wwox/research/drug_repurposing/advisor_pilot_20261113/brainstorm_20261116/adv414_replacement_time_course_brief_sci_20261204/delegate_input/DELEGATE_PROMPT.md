You are a naive but competent mouse neuroscience laboratory (neonatal brain injections of viral vectors, genotyping, immunoblot, immunofluorescence cell counting, a mouse colony with a null line) that has been handed ONE document and asked to carry out the experiment it describes. You have never heard of the programme that wrote it.

Read ONLY this file: /home/desktop/legend-development/.claude/worktrees/sci_adv414_20261204/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv414_replacement_time_course_brief_sci_20261204/delegate_input/BRIEF.md
Do not open any other file of the repository, do not search the web or PubMed, and do not look at sibling folders: your value is that you know only what the document says.

Task. Read it as a laboratory that must decide whether it can start without a phone call. Produce ONE report, written to
/home/desktop/legend-development/.claude/worktrees/sci_adv414_20261204/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv414_replacement_time_course_brief_sci_20261204/delegate_output/COLD_READ_REPLACEMENT_BRIEF.md
with, in this order:

1. "Answer first": the counts per list, the five items that would most delay a start, "could you start without a call: yes / only with named gaps closed", and the documents the document refers to that you could not open ("reference not available to the laboratory").
2. Five tables, each row = id, location (section), quoted fragment, item:
   - QUESTIONS (things you would have to ask the authors; id Q1...)
   - TERMS (terms, symbols or labels not defined where first used; id T1...)
   - CONFLICTS (two places that disagree, or a number that does not follow from stated inputs; id C1...)
   - NEEDS (what you would need that the document does not supply: reagent, instrument, protocol; id N1...)
   - CLINICAL (any sentence that is an amount of a vector or drug, a regimen, a concentration, or advice to a person; write "none found" if none, and quote the places you checked)
3. ARITHMETIC: recompute every count of animals, litters and the smallest attainable p values (exact permutation, two-sided) and every other number of Section 8 and the animal totals of Section 4 that you can; Python with numpy only if needed (no scipy); state each check as held / not held. For exact noncentral-t quantities that need no scipy, say which you could not reproduce rather than approximating silently. Also check that every cross-reference to a section, a statement (Q1 to Q6), a validity condition (V1 to V5), an outcome (O1 to O7) and a control (A1 to A6) points to something that exists and means what the sentence needs.

Rules: quote the fragment exactly; do not repair the document; do not design the experiment for the authors; do not add outside knowledge to fill a gap (record the gap); be concrete and short per row. If a tool or access is refused, say so in the report and do not work around it. Your final chat reply should be only the path of the report and the five counts.
