# Repair list v2 for the owners of the sources (ADV-465, 2026-12-04; reduced from the ADV-459 list of 9 rows; sources not edited)

Hypothesis level. The ADV-459 list (`REPAIR_LIST_FOR_OWNERS_20261204.md`, unedited) had 9 rows. Each is re-read here against what has landed since (index v3.4 and v3.5, ADV-462 dated lines at the foot of three sources, sheet v1.5). Status: **closed** (no longer a defect in any document of the package or its sources' current index), **open in the package** (the package copy still carries it), **open in the source only** (the package copy is already right).

| # (ADV-459) | Defect | State now | Where | What is still needed |
|---|---|---|---|---|
| 1 | duplicate "(4)" in question 4 of index v3.3 | **closed** | index v3.4 and v3.5 (repaired at the source by ADV-462; the v3.5 copy has one "(4)") | none |
| 2 | "order sheet" with several contents | **closed** | index v3.4 and v3.5 Terms ("one funder page per brief listing what that brief needs ordered; the content differs by brief"); the Annex keys D1, D17, D25 | none (the interference brief keeps its own definition, which the index gloss now says may differ) |
| 3 | RNA addendum V2 body line 145 ("at most 159") against its dated note | **open in the source only** | the package copy already carries the ruling wording (ADV-459); the source body is unedited; ADV-462 appended a dated line at its foot | owner: replace the body wording in the next version of the source |
| 4 | pup brief line 214 cites Section 6 for the margins | **open in the package** | package copy of the pup brief (unchanged); the redirection already printed in its Section 19.3 item 7; ADV-462 appended a dated line to the source | owner: correct in place in the next version; package copy: carries Section 19.3 |
| 5 | slice brief line 206: "19, 33, 43 and 58 are the four rows of 13.2" | **open in the package** | package copy of the slice brief (unchanged); ADV-462 appended a dated line to the source | owner: "19 (13.1 row 4), and 33, 43 and 58 (13.2)" |
| 6 | index line 5: no number for the replacement brief ("33 animals ... and the replacement brief without its optional arm") | **closed** | index v3.4 and v3.5 print "64 counted animals for the replacement brief" | none |
| 7 | question 3 (stored remainder) | **closed** | index v3.4 (ADV-462) rewrote it to what the pup brief states; v3.5 adds part (b) (is any P17 null cortex spare); the sheet carries the same text (PQ3, L9, SC14 in v1.5) | the answer is the laboratory's |
| 8 | pup Annex F1 lists "8; 16; 24; or a wider margin" against the five sizes of D3 | **open in the package** | the package pup brief's Annex (copied from the option sheet, unchanged) | next option-sheet version: use the five sizes (8, 12, 16, 20, 24 per arm) |
| 9 | pup brief line 273 "(F1 and F2 of Section 16)": Section 16 only names F1 to F4 | **open in the package** | package pup brief (unchanged); its Annex holds F1 to F4; ADV-462 appended a dated line to the source | owner: point to the Annex or the sheet |

**Rows still open in a package file: 4 (rows 4, 5, 8, 9); open in a source only: 1 (row 3); closed: 4 (rows 1, 2, 6, 7).** None changes a count; all are pointers or wording.

## New open items found in this assembly (also in the manifest and the result)
| # | Item | Where | Owner |
|---|---|---|---|
| N1 | the name "A1" has five uses across the package documents (the replacement brief's late-arm addendum on the index page; the exon-deleted addendum, now A1-INT in its partner copy and in the index; the pup brief's arms A1 to A4; the RNA addendum's own item "A1"; Section A1 and the antibody-census rows of the exon-deleted addendum); the package copies are not changed beyond the title, one sentence and the index Terms | `MAPPING_NAME_A1_adv465.tsv` (heuristic classes; read the context column) | owners, at the register pass |
| N2 | the pup brief and the interference brief name two working files that are not in the package (`analysis/repudi2021_complete_bundle_ingestion_20260923.md`, `delegate_output/COLD_READ_REPORT.md`) | package copies, unchanged | owners, at the register pass |
| N3 | file names carrying ticket numbers (`design_table_adv431*.py/.txt`, `delta_counts_adv452.py`) are part of two documents' text and of the READ_ME | package | owners (rename in the register pass) |
| N4 | the operator page v3.2 still names, in its change list and sources line, "manifest and self-contained set pending", index v3.3, plan v1.4 and addendum A1 v1.1 (kept, because the order allowed two number additions only) | `OPERATOR_PAGE_V3_2_ADV465_20261204.md` | ADV or the next page version |
| N5 | the sheet v1.5 A.5 and Table C D26 label the exon-deleted addendum "counts of version 1.1; version 1.2 in preparation"; the counts agree with v1.2 and v1.3 (checked); the label is stale | sheet v1.5 | next sheet version |

## From the receiver read of the assembled folder (one delegate; 0 BLOCKING; full tables in `delegate_output/RECEIVER_READ_REPORT.md`; each item below was checked against the files before listing)
| # | Finding (class) | State | Owner |
|---|---|---|---|
| N6 | Index "Of 28 candidate rows, 16 are rejected and 12 kept": the kept set it enumerates is 8 + 1 + 1 = 10 (number) | pre-existing in index v3.4 and the sheet's 28 / 16 / 12; not changed (no ruling) | ADV or next index |
| N7 | Index D26 gloss lists four forms (none; step A only; full arm in stage 2; own stage) and A1-INT Section A10 says "step A only, as the full arm, or not at all" (three forms); the own stage is Option 2 of A6 (number) | D26 follows the sheet; A10 is the addendum's own wording; not changed | ADV, next A1 or index |
| N8 | Index title of the sixth brief says "amount, solubility or function"; the brief says "partner engagement" and its Defect 3 removed "function" on purpose (name) | pre-existing; not changed | ADV, next index |
| N9 | Index dates (RNA and slice 2026-12-02, pup 2026-12-03) against texts with later dated sections (name) | pre-existing | next index |
| N10 | Pup Sections 8, 14 and 16 still print the superseded reach figures (0.23 / 0.86, 0.74 to 0.86, 0.25 / 0.74); the Section 19 box holds and the index matches it (number) | pre-existing; the box and READ_ME redirect | pup owner |
| N11 | `design_table.txt` says "two non-knockout genotype classes"; the pup text says three (wording) | pre-existing, a travelling file | owner |
| N12 | the delta script's output file is named in the interference brief and not shipped (the delegate re-ran the script and every number reproduced) | package gap, one file | ADV |
| N13 | codes without a key in the folder: T4 (D27), rate rules R1 to R3 (L1), routes R1 to R4 (L12), Q2 of the replacement brief (D19); clashes of D1/D2, L1/L2, "Class L" against RNA "L", G0 against "Gate 0" (MINOR); D27's "ending at residue 352" collides with A1-INT residue numbers | the first four belong to documents not in the package | ADV: define T4 in the D27 gloss or drop the residue; a one-line key for the clashes |
| N14 | my own error found by the read: the index Terms said the sections of A1-INT are "A1 to A12"; there is also A0 | **fixed** (index v3.5 rebuilt with "A0 to A12", package re-assembled, check re-run PASS; the corrected text was not read again) | closed |
