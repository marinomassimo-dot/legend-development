# Predictions ADV-457 (SCI, 2026-12-04), fixed after the id inventory scan and before any replacement was written

Hypothesis level, research use only. No treatment guidance, no dose or amount. Inventory known when this was written (receipts/scan_ids_adv457.py, case-insensitive ADV-n hits per source): interference v1.3: 12; pup brief: 6 (plus source paths); slice brief: 15; RNA brief: 17; addendum v2: 1; partner index v3.3: 0. No replacement text had been written; only the hit lines of the interference brief and the pup brief had been read.

## Two explanations for where the internal bookkeeping sits

- **E1 (confined):** ids sit in headers, section titles, "Source:" lines, change records and dated foot lines. Observable: every line the build changes lies in one of those places; no table row, rule, outcome definition or GO/NO-GO sentence is changed except by deleting an id. Counterexample that would refute E1: an id inside a rule or a GO/NO-GO sentence whose removal needs a re-worded clause.
- **E2 (embedded):** ids are also part of operative sentences ("Scope of a GO (ADV-nnn)", "per ADV ruling") so that removing one leaves a dangling pointer or an unmotivated sentence. Observable: at least 3 changed lines outside headers, source lines, change records and foot lines, and the receiver reads at least one dangling pointer.

My weighting before the build: E1 for most lines (about 70 percent of changed lines), E2 for a minority (at least 3 lines in the interference and slice briefs).

## Numerical predictions

1. After the build the regexes `ADV-?\d+` and `RP-\d+` return 0 hits in all five copies (and the mapping files list one row per removed id). A case-insensitive `adv\d+` returns at most 3 residual hits, all of them names of files that travel with a brief (interference brief: the design-table and delta-count scripts).
2. The partner index v3.3 contains no ADV or RP id, but carries decision-sheet ids (D, L, PQ, IDX-type) and a paragraph "Lines behind the numbers (programme cross-check only ...)" of line references; the receiver will not be able to resolve the sheet ids from the five copies (the sheet is "on request").
3. The number check (every number and outcome label of each source present in the copy with the same multiplicity, except tokens inside an id fragment that was removed or glossed) passes for the four briefs with zero unexplained differences; for the index it passes only after the line-reference paragraph is declared removed.
4. The receiver (one delegate, sonnet, medium, given only the five copies) lists 1 to 4 places that could not be understood without an internal id or that are dangling after a removal; at most 1 of them is a defect of my replacement (most are pre-existing uses of "the programme", of sheet ids and of cross-references to files that do not travel).
5. "The programme" / "programme" will still be flagged by the receiver as reading internal in at least 2 of the 5 copies. I will not change it (the interference brief defines it in Section 2 as the sender; changing it is a register choice reserved to the operator).
6. Change-record letters (D1 to D10, N, P, R\*) occur only in Section 15 of the interference brief and in correspondingly named notes of the other briefs; glossing them as "defect 1 to 10" or by their old and new names removes the clash with the brief's own D1, D2 and U controls without touching a rule.

## What would count as a failure of my method

- A changed line that the line-level check cannot attribute to a listed replacement.
- Any digit sequence of a source that is missing from its copy outside a removed id fragment.
- A dangling pointer found by the receiver that a repeat of my own regex scan on the copy would have found.
