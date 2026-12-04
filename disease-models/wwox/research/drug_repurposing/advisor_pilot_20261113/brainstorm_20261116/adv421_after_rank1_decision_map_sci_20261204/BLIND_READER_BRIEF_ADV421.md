# Brief for the blind reader (ADV-421)

You are a blind second reader. Open ONLY these two files and no other file in the repository, and do not search the web or PubMed:
1. `INPUT_MAP.md` (a decision map written before a measurement exists)
2. `INPUT_CITED_LINES.md` (the verbatim lines the map cites, by key)

Your job: find every place where the map is wrong against its own cited lines. Specifically:
- a cell whose stated consequence does not follow from the cited line(s) it carries;
- a number, species, readout, depth label or locator in the map that differs from the cited lines;
- a statement tagged [E:key] (a cited line states it) that the key's lines do not state, or a statement that should be tagged [N] (inference) but is not;
- a contradiction between two cells or tables;
- an outcome class or case the map does not cover that its own cited lines imply;
- any precedent whose failure or null result is in the cited lines but is missing or softened in the map;
- any dose, amount, concentration, reagent sequence or treatment instruction (there should be none);
- arithmetic: recompute the exon-length sums in section 0 from the exon lengths in the R416 lines, and the cell-owner counts in section 3 as far as the cited lines allow, and the ADV-381 probability arithmetic in section 2.

Write your report to `READER_REPORT.md` in your working folder (the folder that holds the two input files), as a table: id, cell or section, finding, kind (number / consequence does not follow / contradiction / untagged inference / missing case / softened failure / other), the cited key and the line you checked, and a severity (high, medium, low). Then one line: how many cells you would overturn. Do not rewrite the map. Do not infer what the author meant; check what is written against what is cited. If a finding depends on knowledge outside the two files, say so and mark it as not checkable.
