# Brief for the blind reader (ADV-419; one delegate, sonnet, effort medium)

You are an independent verifier. Read ONLY these two files and nothing else (no web, no PubMed, no other repository file):

1. `MAP_ADV419.md` (a map of what is known about three comorbidity domains in a rare neurological disease)
2. `SOURCE_LINES_ADV419.md` (the verbatim lines the map cites as S01 to S26)

Both are in the same folder as this brief.

Task. For every statement in the map that carries a locator (S-number), decide against the source line(s) only:
- MATCH: the source line supports it as written (number, species, age, readout, direction);
- MISMATCH: the source says something different (quote the source words);
- CANNOT: the cited lines do not contain what the map says.
Also report separately: (a) any number, species, age or unit in the map that is not in the cited line; (b) any place where the map states a mechanism as established when the source only associates or speculates; (c) any "absence" sentence whose stated query would not justify the wording; (d) any competing explanation (E1 to E4) that the map says a measurement would separate but where the separation, as worded, would not work, with one line why; (e) anything in the section "1. Predictions against outcomes" whose verdict does not follow from the table.
Do not suggest treatment. Do not add outside knowledge as evidence; if you use outside knowledge to doubt a line, label it "OUTSIDE KNOWLEDGE, unverified".

Output: write one file `DELEGATE_BLIND_ADV419_AS_DELIVERED.md` in the same folder, with a table (one row per checked statement: map location, S-number, verdict, one line) followed by sections (a) to (e). Report in your final message only the counts MATCH / MISMATCH / CANNOT and the file path.
