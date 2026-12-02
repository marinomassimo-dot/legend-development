# Delegate brief D1 (ADV-372): allele-class and model-line table for ten more open portfolio rows

You are a producer. Read, do not edit anything except your one output file. Hypothesis level, not medical advice. No dose, regimen, mg/kg, concentration or exposure figure of any drug may appear in your output, even if the source prints one (write "figure omitted"). No individual-level detail (no patient number, age of an individual, or case narrative; class-level statements only). No outside contact, no spend. A 403 or challenge page is a result: record it, do not retry or work around. You may use PubMed tools only to resolve an identifier; the table is filled from held files.

Repository root (your cwd): the worktree `/home/desktop/legend-development/.claude/worktrees/adv372_sci_20261202`. Do not `cd` elsewhere.

## The question
For each of the ten portfolio rows below, fill SIX cells saying whether the held evidence that the row's strategy rests on was OBTAINED in that class or line, TRANSFERRED from another (name the transfer step), ABSENT, or N/A. Columns:
1. null or null-like human allele (including an engineered knockout of a human cell line or organoid; say "engineered" if it is)
2. Q230P (folded missense, clearance question)
3. G137E (c.410G>A; RNA outcome never measured)
4. nonsense or frameshift
5. germline null mouse model (Wwox-null, all cells)
6. neuron-specific mouse model (Synapsin-Cre or other neuronal deletion)
Plus a seventh free column: "other allele or line named by the row" (for example a partial-loss knock-in, a rat, a fly, a zebrafish, an organoid line, a non-Wwox preparation) with its replicate unit.

Cell vocabulary (fixed before you start):
- OBTAINED: a held file reports a measurement in that class or line; give locator and the PRINTED unit and species and replicate unit (animals, slices, cells, libraries, patients as a class count only).
- TRANSFERRED: no measurement there, but a held line applies, or the row's logic requires, the evidence there; NAME the transfer step (species, region, age, protein, allele class, cell type, assay).
- ABSENT: no held evidence and no held line that applies the row to that class. Empty is allowed and is a result.
- N/A: the class has no target for the row.

A cell is filled ONLY from a held file with a locator (file path plus line number, section or dated-note id). Where a cell rests on a statement in the row text itself, the locator is "row RP-nnn, field next_action or opportunity, dated note <date and ADV number>". Never fill a cell from memory. Do not carry any number from a workbook or figure without sheet or figure, panel and row.

## The ten rows
RP-016, RP-017, RP-018, RP-019, RP-023, RP-038, RP-043, RP-047, RP-049, RP-055 of `disease-models/wwox/research/drug_repurposing/research_portfolio.tsv` (tab-separated; header id, theme, opportunity, decision, priority, why_now, next_action, status, sources, mandate_id, resume_when, outcome, updated_utc). Some fields are very long (RP-017 about 25,000 characters). To print one row use the helper `python3 -I /home/desktop/.claude/jobs/fa0fb859/tmp/dumprow.py RP-0NN` run from the repository root (it prints opportunity, decision, next_action, sources, outcome). Read each row in full. Open a cited held file only when a cell cannot be decided from the row text; limit yourself to at most three held files per row and say which.

## Output
Write ONE file: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv372_allele_class_gate_table_sci_20261202/DELEGATE_TABLE_D1_ADV372_AS_DELIVERED.md` containing:
1. A table, one line per row (ten lines): row id, a six-word label of the strategy, then the six cells plus the seventh, each as `VERB: one clause; source; locator`.
2. After the table, for each row one line: "Premise lost if the RNA of c.410G>A is aberrant (null-like) / premise kept if normal / class-independent" with the reason in one clause, or "not applicable to this row".
3. A list of rows where you could not decide a cell and why.
4. Process facts: what you read, what you did not read.
Keep it compact (under 5,000 words). Do not write any other file, do not edit the portfolio, and do not read or edit anything under any SCI_CODEX or Codex folder other than `continuous_compounds/` if a row cites it (read only).
