# Task: blind audit of claims against extracted source lines

You are a reader who has only the files in this folder. Do not open any other file of the repository, do not search the web, do not use PubMed, do not start agents. Hypothesis-level, non-medical work; write no drug amounts or individual-level detail. Write the report in English.

Files:
- `G1_ROUTES_AND_LINES.md` (routes tried to reach a vector sequence, with verbatim lines)
- `G2_ABSTRACT_LINES.md` (verbatim abstract lines, keys A1 to A7, B1 to B4)
- `G2_FULLTEXT_LINES.md` (verbatim full-text sentences, keys F1 to F12 and a list of records checked and not used)
- `CLAIMS_TO_AUDIT.md` (claims C1 to C18, each citing the rows it rests on)

For each claim C1 to C18, in order, give:
1. **Verdict**: SUPPORTED (the lines say it), PARTLY (the lines support part of it; say which part), NOT SUPPORTED (the lines do not say it), or OVERREACH (the lines say something narrower; give the narrower statement).
2. **The line or lines** you relied on, quoted in short with the row key.
3. For any number in the claim (counts, nt positions, percentages), whether you reproduced it from the lines or by arithmetic; show the arithmetic for the geometry of C7 (use only the numbers the claim and the lines give).

Then, in separate short sections:
- **Counterevidence**: lines in the files that point against any claim, especially against the verdict wording of C18 (i) to (v). Quote them.
- **What the lines support that the claims do not say** (at most five items, only if the lines carry them).
- **Ambiguities**: anything where two readings of a line are possible (for example what a percentage refers to, or which host a sentence is about).

Write the report to `../delegate_output/BLIND_READER_REPORT.md` (relative to this folder), as one file. Keep it under 4,000 words. Do not edit any other file.
