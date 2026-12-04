# ADV-423 predictions, fixed before any matrix cell was written (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Class level only; no individual-level detail; no drug amount of any kind.

Honest timing note: before writing this file I had read the ADV-372 result (evidence by allele line), the ADV-415 and ADV-416 results (class counts; nonsense precedents), the ADV-412 map header, the decision-first sections of ADV-358, ADV-363, ADV-364, ADV-401 and ADV-405, and the portfolio rows RP-015, 037, 040, 043, 054, 055, 057, 059. No cell of the new matrix existed. The predictions below are therefore informed by those files; they are not blind to them.

## Duplicate check by content (result, before building)

Query 2026-12-04: reading of the RESULT files of ADV-372, ADV-401, ADV-412, ADV-415, ADV-416 and of the portfolio rows. Found: ADV-372 is a strategy-by-line matrix of WHERE EVIDENCE WAS OBTAINED (columns: reference alleles and mouse lines; codes O/T/Tc/A/NA), not a matrix of WHICH PUBLISHED ALLELE CLASS A LINE COULD REACH; it has no "any class" column, no mechanism reason per cell, no counter-evidence, and no deletion, splice-site or missense-by-domain columns. ADV-415 gives class counts of patients (M, N, X) only. ADV-416 maps the nonsense class only. Not found after: strings "applicab", "allele class", "reach", "strategy-by-class", over `advisor_pilot_20261113/brainstorm_20261116/*/RESULT*.md`, `analysis/`, `research/`, 2026-12-04. Conclusion: the reach matrix is absent; ADV-372 is its evidence input and is reused, not repeated.

## Two explanations of the expected pattern (fixed now)

- **E1, design-bound:** each line was built around one allele or one mechanism, so reach is narrow by construction. Observable: classes with no dedicated line (whole-gene or multi-exon deletion; splice-site) are reached only by allele-agnostic lines (gene replacement; downstream excitability and myelin lines), and the count of APPLIES or CONDITIONAL cells per class tracks the number of allele-directed lines.
- **E2, evidence-bound:** reach is wide on paper but the evidence sits in the null and neuron-specific mouse; so most non-null cells are CONDITIONAL or UNKNOWN, not APPLIES, and in-class evidence is near zero. Observable: among APPLIES and CONDITIONAL cells in non-null columns, at most 15 percent carry any WWOX-deficient evidence obtained in that class.
- The two are not exclusive; the matrix is read for which one carries more of the pattern.
- **Counterexamples fixed now:** E2 fails if a non-null class cell has a held WWOX-deficient drug or replacement datum obtained in that class (ADV-372 found none outside P47T RNA contrasts and the Q230P fibroblast). E1 fails if a class with no dedicated line is reached by three or more lines.

## Predictions

1. Class counts by number of lines coded APPLIES or CONDITIONAL ("any class" lines counted in every class): the class reached by the fewest lines is **null by deletion** (whole-gene or multi-exon), tied with **splice-site** (80 percent that one of these two is lowest or tied lowest). Rival: nonsense or frameshift lowest.
2. The single line with the widest reach and the weakest evidence is a **downstream-excitability line** (AMPAR antagonist seizure arm or the myelin arm built on it) (55 percent); rival: gene replacement (30 percent); other (15 percent). "Widest" = number of classes coded APPLIES or CONDITIONAL; "weakest evidence" = no WWOX-deficient datum for the drug class itself.
3. At most 15 percent of APPLIES or CONDITIONAL cells in the non-null columns carry in-class WWOX evidence (E2 test). My expected figure is about 5 percent.
4. Gene replacement is the only line coded APPLIES (not CONDITIONAL) in every column; its APPLIES rests on mechanism, with measured evidence in the null mouse and the engineered human null only.
5. The blind reader (one sonnet delegate, medium; given only the matrix and the cited lines) will find at least three cells whose stated reason is not in the cited line, and at least one coding that it would code differently on the rule alone.
6. Count rule fixed now: APPLIES and CONDITIONAL both count as "reached"; UNKNOWN and DOES NOT APPLY do not. A sensitivity count with APPLIES only is reported beside it.
