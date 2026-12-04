# Brief: blind reader of a strategy-by-allele-class matrix (ADV-423)

You are an independent reader. Open ONLY these two files and nothing else (no web, no other repository file, no PubMed tool):
1. `INPUT_MATRIX_AS_READ.md` (the matrix, its coding rule, the cards, the absence sentences);
2. `INPUT_CITED_LINES.md` (verbatim extracts of the held files the matrix cites; each line carries its file name and line number).

Write your report to `OUTPUT_READER.md` in the same folder. Do not edit the inputs.

Context in three sentences. A rare-disease research programme (hypothesis level; nothing here is medical advice) keeps a list of therapeutic strategy lines. The matrix says, per line and per allele class, whether the line APPLIES (A), is CONDITIONAL (C), DOES NOT APPLY (X) or is UNKNOWN (U), with a reason. You check whether the reasons and the numbers are supported by the cited lines.

Do these, in this order:

**Part 1: coding rule only (before you judge any card).** Read only the "Codes" paragraph, the "Class columns" paragraph and the grid in section 2 headers if present. Then, for each of the 11 counted lines L02 to L12, using only the cards and the cited lines, write the code you would give for each of the 8 classes (DEL, NSN, NSE, FS, SPL, MWW, MSD, OTH) as a compact table of 11 rows. Do this before comparing with the matrix grid; if the grid is visible to you, still write your own code first, then list every cell where you differ from the grid and why (one line each, with the line number of the cited source you rely on).

**Part 2: support check.** For each card (L01 to L12), list every number, PMID, species, replicate unit, depth label or locator it states, and mark each as FOUND in the cited lines (give file and line), NOT FOUND in the cited lines, or CONTRADICTED. Report all NOT FOUND and CONTRADICTED items in full; for FOUND items a count per card is enough.

**Part 3: reasons not in the cited line.** List every cell reason (in the cards) that is an inference of the matrix author rather than a statement in a cited line. For each, say whether you find the inference reasonable, unsupported or wrong.

**Part 4: absence sentences.** For each sentence in section 6, say whether the cited corpus and strings could support the claim, and name one way the claim could be false.

**Part 5: safety scan.** Report any dose, regimen, mg/kg, concentration, titre or exposure figure, any individual-level detail, or any statement that reads as treatment advice, with the place quoted. Say "none found" if none.

Rules: state what you could not check. Do not guess a value you cannot find. Keep the report factual; no scores.
