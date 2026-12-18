# ADV-643 — census of the residual concentration-shaped figures, classified against ADV's boundary; nothing redacted

**Actor:** `orchestrator` (IT 58) · **Date:** 2026-12-18 · **Public, disease-level, de-identified.** No figure is copied into this file or into the table; each row says what the line is. Row-by-row table: `ADV-643_census.tsv` (file, line, number of hits, class, what it is).

## 1 · Boundary used (ADV, 2026-12-18)
Out of the repository: figures describing exposure **in people** (a dose, a regimen, a human plasma or serum level, including one quoted from a label). In the repository: in-vitro concentrations, assay units and animal pharmacology reported as published findings, provided nothing is phrased as a regimen anyone could follow. Classes: **human exposure**, **animal pharmacology**, **in-vitro concentration**, **false positive**.

## 2 · Set and counts
The set is what the three-spelling search (the 40-to-100 pattern in `mcg`, `µg`, `ug` forms; the 100 and 40 per-millilitre forms; the label's molar conversion) still returns after ADV-642, outside the two frozen files: **63 hits on 60 lines in 23 files**. Reconciliation with the earlier "69 hits in 29 files": 13 of those 69 were Spanish-connector spellings of the label's molar range, which ADV-642 redacted, leaving 56 hits in 21 files; the 7 adv122 lines add the rest (two of the adv122 files were already among the 21).

| Class | Lines | Hits | Files | Where |
|---|---|---|---|---|
| Human exposure | 7 | 7 | 6 | adv122 PRODUCER_B (2 lines); the LDH-readings commit candidate; `sada_ldh_precedent` line 150; the LDH blind audit; the levacetylleucine transporter note; the ADV278 valproate spec |
| Animal pharmacology | 34 | 36 | 6 | adv122 PRODUCER_A (4), RESULT and chain_factors (1 each); the rapamycin deep-dive manifest and the 10-hour scientist note (3); the C1q-antibody deep-dive manifest (25 lines, one published method repeated per manifest entry) |
| In-vitro concentration | 19 | 20 | 12 | HepG2 oxalate experiment rows (6 lines in 6 files); a cell dose series (1); culture-medium and translation-inhibitor arms (2 lines); ChEMBL photostability rows (5 lines); ChEMBL antifungal rows (5 lines) |
| False positive | 0 | 0 | 0 | none in this set (the microamp stimulus intensities fell outside these three patterns and were never counted) |
| **Total** | **60** | **63** | **23** | |

**Frozen, not counted above:** 6 occurrences of the label range in `evaluation_it17_p3_20261101/freeze_20261101/frozen/` (human exposure; deliberately not altered, see section 4).

## 3 · Reading the human-exposure class
Only **2 of the 7 lines are human exposure alone**: the adv122 PRODUCER_B lines, which quote published serum levels of nursed infants. The other **5 are mixed lines**: the figure the search hit is an in-vitro concentration, and the *same line* also quotes a human serum range for children (three lines), a human trial plasma peak (the levacetylleucine note), or the top total serum level of a paediatric binding model (the ADV278 spec). Redacting them would be a clause-level edit, not a line removal. Nothing in this set is a dose or regimen for a person; every human figure is a level taken from a cited source.

Animal pharmacology: three lines are phrased as published methods in mice (drinking-water concentration for dams; one intracisternal injection); the dog and rodent lines are findings in assumption tables. None is phrased as something a person could follow.

## 4 · Frozen inputs, as decided by ADV
The label range stays in the two frozen evaluation inputs. The freeze's integrity takes precedence over the content rule; the hash is not re-anchored. The dated note is written outside the freeze, in `evaluation_it17_p3_20261101/README.md`, and one row is added to the correction table.

## 5 · Limits of this census
It covers only what the three patterns reach. It does not search doses written per kilogram or per day, nor human levels in other unit spellings, so it is a census of those patterns, not of all exposure figures in the repository. A wider scan would be a separate assignment if the operator's answer needs it. No file in the set was edited by this assignment.
