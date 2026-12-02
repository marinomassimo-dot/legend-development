# Delegate brief, ADV-365 (verifier; legend-delegate, sonnet, effort medium)

Hypothesis level; not medical advice; no dose, regimen, mg/kg, concentration or exposure figure of any drug may appear in your output; no individual-level detail. Read-only toward the repository except your one output file. No outside contact except the PubMed tool for a PMID check. A 403, a challenge page or a safeguard/classifier stop is a result: record it, never retry, reword or route around it.

Repository root (use absolute paths): `/home/desktop/legend-development/.claude/worktrees/sci-adv365`. Do not read anything under `files/coordination`, `files/adv174*`, `files/adv175*`, or any Codex dossier directory.

## Task
A synthesis was drafted at
`disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv365_cumulative_synthesis_sci_20261202/SYNTHESIS_ADV365_SCI_20261202.md`.
Read ONLY its section 1 (the premise table P1 to P11) and the contradiction table in section 2 (C1 to C6). For each row, check every factual assertion against the source files it names. The result files live in sibling folders under `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/` (`adv341_*` to `adv363_*`, each with a `RESULT_ADV3xx_*.md`), the held analyses under `disease-models/wwox/analysis/`, and the portfolio file `disease-models/wwox/research/drug_repurposing/research_portfolio.tsv` (tab-separated; read single rows with a short script, not by printing the file).

For each row give: the assertion (quoted from the synthesis, shortened), the file and line where you found the supporting or contradicting text (a verbatim quote of at most 25 words), and one label: CONFIRMED / NARROWER (the source says less) / NUMBER DIFFERS (give the source's number) / NOT FOUND (give the strings, files and date searched) / CONTRADICTED. Pay particular attention to: every number, every PMID, every "held at F/A/S depth" statement, every "not found after" statement, and the attribution of each statement to a result number (ADV-3xx). Where a row cites a number "carried from" a result, open that result and confirm the number, the replicate unit and the species stated beside it.

Also answer, in one line each: (1) is any premise row stated more strongly than the source supports; (2) is there a premise that several results lean on that the table omits (name it and the results); (3) is any contradiction row C1 to C6 not a contradiction on your reading.

## Output
Write ONE file: `.../adv365_cumulative_synthesis_sci_20261202/DELEGATE_TABLE_ADV365_AS_DELIVERED.md` with the per-row table, then the three one-line answers, then a short log of files opened. Do not edit any other file. Do not summarise the synthesis or propose new content.
