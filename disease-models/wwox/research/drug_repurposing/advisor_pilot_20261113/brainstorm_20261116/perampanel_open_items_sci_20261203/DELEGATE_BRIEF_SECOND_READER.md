# Delegate brief: independent second reader of two regulatory texts (ADV-385). `legend-delegate`, sonnet, effort medium.

You are an independent reader. You see ONLY two documents and one question. Do not open any other file, do not search the repository, do not use any web or literature tool. Do not run git. Write ONLY into `/home/desktop/legend-development/.claude/worktrees/sci_adv385_20261203/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/perampanel_open_items_sci_20261203/delegate_out/` (create it).

Documents (read both IN FULL, every line, with the Read tool in chunks; a search is not a read):
- `/home/desktop/.claude/jobs/220629a9/tmp/reader_in/DOC_A_US_prescribing_information_text.txt` (US prescribing information of a medicine, text extracted from the structured label; sections are headed `## `)
- `/home/desktop/.claude/jobs/220629a9/tmp/reader_in/DOC_B_EU_SmPC_tablets_text.txt` (EU summary of product characteristics, tablet formulation, text extracted from the PDF)

## Hard content rules (violations make the output unusable)
- NO dose, titration, schedule, mg or mg/kg figure, concentration, exposure figure, fold change or percentage of any drug anywhere in your output, including inside quotes. When a sentence you quote contains such a figure, replace it by `[number removed]` and keep the rest verbatim.
- No recommendation of any kind. Direction of effect only. Nothing is medical advice.
- No e-mail address anywhere. No outside contact.

## Question
For each document separately:
1. Which sentences, table rows or table cells mention clobazam? Quote each verbatim (with the rule above), give the section number or heading it sits in, and say for each what it states, in two separate directions: (a) the effect of clobazam on perampanel exposure or clearance; (b) the effect of perampanel on clobazam exposure or clearance. State the direction (higher / lower / no effect / not stated) and the strength word the document uses (for example significant, clinically relevant, minor), exactly as printed.
2. Which sentences mention cannabidiol (or Epidiolex, CBD, cannabis)? Quote verbatim, or state `ABSENT` and give the exact strings you looked for and the number of hits you counted after reading the whole document.
3. State whether the document says anything about benzodiazepines as a class and whether any such sentence changes your answer to 1.
4. Version identifiers printed in the document (revision date, version number, effective date, authorisation date), exactly as printed; if none is printed in the text provided, say `NOT PRINTED`.
5. Anything in either document that, in your reading, makes the clobazam or cannabidiol answer uncertain or conditional (for example a statement limited to a population, an analysis type, or a formulation).

## Deliverable
One file `SECOND_READER_REPORT.md` (max 80 lines) in the output folder, organised by document and by the five numbered points, with a closing line giving, for each document, your one-sentence answer to point 1 (a) and (b), and to point 2. Add a line stating how many lines of each document you read with the Read tool. When done reply with: the file path, and any refusal or tool failure. Report only what the documents say; do not interpret clinical meaning.
