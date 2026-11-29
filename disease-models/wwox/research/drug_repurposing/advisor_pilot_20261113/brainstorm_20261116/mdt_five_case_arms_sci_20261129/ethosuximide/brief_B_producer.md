# Delegate brief: produce a comparative decision dossier on ethosuximide (hypothesis level; research support for specialist evaluation; not medical advice)

HARD RULES (all roles)
* Model: sonnet. Effort: high (the Agent tool has no effort parameter; this brief states it). One bounded task. No spend, no outside contact, no gates, no LINT, no repository tests, no background jobs, no git writes, no receipts, no `curl` with a browser user-agent. Do not retry a 403 or a challenge page: record it as a result. If a refusal or safeguard stop happens, say so in your file and do not work around it.
* Your repository is a FROZEN snapshot: /home/desktop/legend-development/.claude/worktrees/sci_bm_frozen_c10e7dc9e (commit of 2026-11-29 11:06 UTC). Read only there. Do not cd elsewhere, do not read any other worktree or checkout. Later material is deliberately absent; its absence is not a gap to report.
* Held full texts and figures (read only) are under /home/desktop/legend-development/files/fulltext/ and /home/desktop/legend-development/files/figures/ . Never open or search anything under /home/desktop/legend-development/files/coordination/ , nor any path matching files/adv174* or files/adv175* . Do not open PMID 42422765.
* Never copy a dose, schedule, titration, regimen or administration advice, and never any detail about any individual person. Drug concentrations in plasma, CSF, brain or tissue from a published source ARE research data: you may tabulate them with matrix, free or total, species, age, source and assumption, but write nothing that reads as a prescription. If a source passage is a dosing sentence, skip it and write "skipped: dose/regimen text". Reference genotype class only. Nothing is medical advice.
* Before writing "not held", "new", "used" or "never": resolve PMID, DOI and PMC id; check `python3 framework/scripts/fulltext_receipts.py status --pmid <PMID>` run from the repository root of the frozen snapshot (prints [] when nothing is recorded); search tracked files and held full texts by PMID, DOI and first author plus year. A negative states date (2026-11-29), exact query or string, and corpus. Never write "never"; write "not found after: strings, corpus, date".
* Every sentence that says what a source shows carries a verbatim anchor sentence in quotation marks with its locator (file and section, or PMID and section), or the word INFERENCE. A species, preparation, vector or causal verb appears only if it occurs in the anchor text. Put the authors' own limit sentence beside any "so what". A quantifier carries its unit and replicate unit (animal, cell, patient, slice) and species. A value read from a figure says "by eye". Label every number carried from a table by file, sheet or panel, and row.
* Two reports built on one paper count as one source. Two speculative hypotheses that fit each other confirm neither. Scientific interest, evidence maturity, safety and Clinical Actionability stay four separate lines.
* Budget: at most 45 tool calls in total. Read file ranges (grep -n, sed -n, head) instead of whole large files. A stop for budget is a valid outcome: say what was not read.
* Write exactly ONE file: /home/desktop/.claude/jobs/eba07919/tmp/mdt_arms/ethosuximide_B_producer_out.md . Your reply is that path and at most 100 words. Write the file in English.

THE TASK
Case: ethosuximide. Reference genotype class: WWOX developmental and epileptic encephalopathy.
Starting points inside the snapshot (paths are starting points, not a closed list; follow the links they contain): disease-models/wwox/research/drug_repurposing/ethosuximide_*_20261123/ (all eight folders) ; disease-models/wwox/research/drug_repurposing/fig7_quant_ethosuximide_lithium_sci_20261115/ ; decision dossier OPP-03 (grep OPP-03 under disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/) ; disease-models/wwox/research/drug_repurposing/cards/H01_apinocaltamide_ttype.* is a different compound, do not use ; disease-models/wwox/research/drug_repurposing/cards_early/EB-ETX-01.card.json ; disease-models/wwox/research/drug_repurposing/continuous_compounds/README.md ; disease-models/wwox/research/drug_repurposing/research_portfolio.tsv.
Step 1. Read what LEGEND already holds on the case (the starting points and the analyses they link). Do not skim: the dossier must say what is already established and by which source.
Step 2. Produce a decision dossier following the template at /home/desktop/.claude/jobs/eba07919/tmp/mdt_arms/template_with_block.md (read that file first and fill its fields; adapt where the case needs it; "unknown" is a complete answer). The template contains a section 1a (an added block of eight lines): fill it in full, each line answered or marked unknown, none, or not assessable.
Step 3. Bounded new reading: you may open at most 12 sources that the existing material does not already read in full, chosen because they could change a link of the chain or the decision. Prefer primary originals and held full texts; PubMed through the search tool; the fetch tool for open pages. Record for each new source: ids resolved, read depth (abstract only, full text, figure), what you used it for.
Step 4. After the dossier add a final section "Answers to the question table" answering each row of the table below in at most three sentences with locators, or "not answered by this dossier". Items under D1 to D7 are discovery prompts: answer yes or no, and if yes give the evidence and what observation would break it. Do not invent: "no" and "none found after: strings, corpus, date" are complete answers.
## Questions (answer each in the final section of your dossier)

| Id | Question |
|---|---|
| Q1 | What does the WWOX evidence add beyond the drug's conventional indication, or is it nothing? |
| Q2 | Which link of the causal chain is weakest, and with what evidence class? |
| Q3 | Are the target's relevance and this agent's ability to act on it judged separately? |
| Q4 | What is the strongest contrary evidence or rival explanation? |
| Q5 | Is exposure compared with an effective concentration (free or total, matrix, source), with its assumptions? |
| Q6 | Which experiment decides, and which result would end or park the hypothesis? |
| Q7 | Could the action harm another WWOX-related domain or a developmental function? |
| Q8 | What is still missing before a specialist could assess the hypothesis? |
| D1 | Is there an overlooked rationale for this drug in WWOX (a function of the target not tied to the indication)? |
| D2 | Does the evidence point to a therapeutic domain other than the one the dossier pursues? |
| D3 | Does a source LEGEND already holds contain an experiment, arm or panel that the dossier did not use? |
| D4 | Is there a causal link between held observations that no document states, and which observation would break it? |
| D5 | Is there a priority (next experiment or order of compounds) that the dossier did not give? |
| D6 | Is a change of an earlier assessment justified (name the assessment line and the reason)? |
| D7 | Is a parking better grounded (a named shared missing measurement instead of a general reason)? |



Step 5. End the file with a short table "Sources newly opened" (id, depth, used for) and "Not done" (what you did not read for budget reasons).
Write the dossier for a reader who has not seen the repository: define each term at first use. Maximum about 2,800 words in the dossier body.
