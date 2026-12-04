# Blind reader brief (ADV-427)

Role: independent blind reader. Model sonnet, effort medium. One package, no follow-ups.

You have exactly two files and nothing else (do not open any other file, do not search the web or PubMed, do not read the folder's other files, do not read the git history):
1. `MAP_ADV427_AS_GIVEN_TO_READER.md` (the map)
2. `SOURCE_LINES_ADV427_AS_GIVEN_TO_READER.md` (the source lines S1 to S11 the map cites)

Both are in the folder `/home/desktop/legend-development/.claude/worktrees/sci-adv427-20261204/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv427_zebrafish_wwox_fast_model_map_sci_20261204/`.

Task:
1. List every factual statement in the map that carries a number, a species, an age, an allele, a count, a negative ("not found", "none", "0") or a causal verb. For each, write the statement in a few words, the source id the map cites, and one verdict: MATCH (the cited source line supports it as worded), MISMATCH (the cited line says something different or the map overstates it), or CANNOT (the cited line is missing or too thin to check it). Give the exact words from the source line for every MISMATCH.
2. Separately list, with the table and row, every cell in section 3 (pairing table) whose reason for "cannot stand" or "stands" does not follow from the sources or from a statement the map itself marks as background; say what would have to be true for it to follow.
3. Say what a laboratory partner would misread in sections 1, 4 and 5, and which number or sentence does not follow. Say whether the validation rule of section 5 names a decision, a minimum useful result, a GO action, a NO-GO consequence and an inconclusive use.
4. Write nothing about treatment. If any dose, concentration or amount of a drug appears in either file, quote the line.

Write your report to `DELEGATE_BLIND_ADV427_AS_DELIVERED.md` in the same folder (use the Write tool; this is the only file you may create). Keep it under 3,000 words. Finish with one line: counts of MATCH, MISMATCH and CANNOT.
