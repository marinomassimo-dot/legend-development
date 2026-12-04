# Brief for the blind reader (ADV-425; model sonnet, effort medium)

You are a blind second reader. Open ONLY these two files and no other file, and do not search the web or PubMed:
1. `INPUT_ADDENDUM.md`: an addendum written for an external laboratory, which may receive it with a longer brief that it also holds (the brief is NOT given to you; its relevant lines are in file 2).
2. `INPUT_CITED_LINES.md`: verbatim lines copied from the sources the addendum relies on.

Do two jobs.

**Job A, check against the cited lines.** Find every place where the addendum is wrong against the cited lines:
- a statement whose consequence does not follow from the lines it rests on;
- a number, size, section number, PMID, species, readout or count that differs from the cited lines;
- a statement presented as sourced that the lines do not support, or an inference presented as a fact;
- a contradiction between two parts of the addendum (including the A4 table against A4 text, A3 against A4, A8 against A4);
- a combination of calls in A4 (BASELINE, ARM per route, LEVEL, controls) that the table does not cover and that could occur;
- arithmetic: the count of preparations in A5, "4 of the 12 protein-coding transcripts" against the Ensembl table, the product sizes against the brief's lines;
- any dose, concentration, schedule, amount, time interval or treatment instruction (there should be none), and any new primer or construct sequence (there should be none).

**Job B, receiver reading.** Imagine you are the bench scientist who must run this from the addendum plus the brief lines in file 2. List what you could not do without asking: undefined terms, a step with no stated criterion, a decision left ambiguous, a place where two readings are possible. Do not invent what the author meant; say what is missing.

Write your report to `READER_REPORT.md` in the folder that holds the two input files, as a table: id, part of the addendum, finding, kind (number / consequence does not follow / contradiction / unsupported claim / missing case / dose or sequence leak / receiver gap / other), the line you checked (file and `[line N]` or heading), severity (high, medium, low). Then one line: how many statements or table rows you would overturn, and how many receiver gaps you consider blocking. Do not rewrite the addendum. If a finding depends on knowledge outside the two files, say so and mark it as not checkable.
