# Delegate brief (diff-only read; model sonnet, effort medium; read-only except the one report file)

Hypothesis-level research documentation about a cell-culture measurement design. No treatment guidance, no dose or amount of anything,
no individual detail. You are an independent reader. Do not contact anyone; do not edit any file except
`delegate_output/REPORT.md` (create it). Read only the files in `delegate_input/` (this folder). If a fetch or a tool is refused, record it and
do not retry.

## What exists
* `A1_V1_1_UNEDITED.md` : addendum A1 version 1.1 (the accepted draft).
* `ADDENDUM_A1_V1_2_...md` : version 1.2, built from 1.1 by 35 asserted replacements. `DIFF_A1_V1_1_VS_V1_2.txt` (unified diff, zero context) and
  `CHANGED_LINES_A1_V1_2.md` (which replacement ids are in which changed line) are the changed lines.
* `BRIEF_V1_3_FOR_REFERENCE.md` : the measurement brief version 1.3 that A1 refers to ("the brief").
* `enumerate_outcomes_v1_2.py` and `OUTPUT_ENUMERATION_A1_V1_2.txt` : a model of A1's ordered procedure (Section A7) over 8 064 states.
* `ADDENDUM_A1_V1_2_..._PARTNER_COPY.md` : the partner copy of v1.2 (internal ticket ids removed, one annex appended);
  `MAPPING_A1_V1_2_adv461.tsv` (one row per removed fragment) and `ANNEX_A1_V1_2_adv461.txt`.

## What was asked of the build (the standard you check against; nothing else was authorised)
1. **W2 rule**: outcome X6 (a pelleted product) requires every reached row EQUIVALENT; otherwise the combination goes to X9.
2. **Wording points** of an earlier second read, wording only: W1 stale labels (ABSENT, UNSETTLED); W2 the label AT WILD-TYPE LEVEL is a lower bound
   only; W3 X0 applies per product; W4 words with two meanings (one warning sentence); W5 two senses of "GO"; W6 HCT116 sentence; W7 Bednarek
   sentence; W8 the prior has a stated basis; W9 V1 redundancy; W11 a LOW product's input left to the laboratory.
3. **Re-pointing** of A1's cross-references to brief version 1.3 (V1 split (a)/(b), bin factor, Table 3 row counts, the condition IC, title, GO gate) and nothing else scientific.

## Your questions (answer each; label every finding BLOCKING / MINOR with a line number of the file it concerns)
Q1. For each changed line in the diff: does it do what its replacement id says and nothing more? Is any changed sentence a new scientific
    claim or rule that is not W2, a wording point or a re-pointing? Quote it.
Q2. W2 completeness: read Section A7 (steps 3 to 5, the sentence after step 5, the outcome table) and Section A8 of v1.2. Is there any place where
    X6, or a no-effect reading of a pelleted product, is still available without every reached row EQUIVALENT? Is the script's X6 branch faithful to the text?
Q3. Re-pointing: compare each changed cross-reference with `BRIEF_V1_3_FOR_REFERENCE.md` (Sections 2, 4, 6, 8, 9). Is each now correct? Is any
    cross-reference to the brief still that of version 1.1 (bin factor 1.5, "V1" unqualified where the V1(a)/(b) split matters, "Table 2b" as the
    current name, the condition "P", the 20-row column as the brief's current count)? List each remaining one.
Q4. The k table of Section A6 (16, 28, 35 rows): read it against the brief's Table 3 as printed and say whether the two columns and the reading
    sentence are consistent with it (you need not recompute).
Q5. Partner copy: using the mapping, is every removed id replaced by a gloss that keeps the meaning? Does any internal identifier, ticket-like
    token, "ruling", file name of the sender's working folders or reference to a document that does not travel remain? Does the annex agree with
    Section A10? Is any sentence of the copy unreadable for a laboratory that has only the brief, the partner index page and this text?
Q6. Does any changed or added line carry an amount, dose, concentration, schedule, treatment statement or individual-level detail? (Expected: none.)
Q7. Anything else a careful reader would stop at in the changed lines (one list, at most 10 items, ordered by importance).

Report format: a short verdict per question, then a findings table (id, BLOCKING/MINOR, file, line, what, one-line repair). End with the number of
BLOCKING and MINOR findings and the number of tool calls you used.
