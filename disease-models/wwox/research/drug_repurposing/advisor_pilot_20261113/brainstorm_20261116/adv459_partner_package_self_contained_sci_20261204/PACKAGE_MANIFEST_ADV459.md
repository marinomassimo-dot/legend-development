# Package manifest (ADV-459, 2026-12-04; internal, for the operator and ADV; the partner-facing guide is `partner_package/READ_ME_FIRST.md`)

Hypothesis level, research use only. Not medical advice. No dose, amount or concentration. Sources unedited (git shows no modified tracked file; `receipts/check_package_adv459.py`). Package folder: `partner_package/` in this folder.

## 1. What is in the package, and how each file was made
| Package file | Made from | Method | Replacements | Appended |
|---|---|---|---|---|
| `PARTNER_INDEX_V3_3_20261204.md` | ADV-457 copy of the partner index v3.3 | pointer replacements + Annex | 6 (laboratory-decisions pointer, "order sheet" gloss, sheet definition, RNA addendum file name, Table C pointer, duplicate "(4)") | Annex: key to 40 codes (28 decisions, 12 information requests), PQ1 to PQ8, who answers, files of the package and what is not in it (64 lines) |
| `COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md` | ADV-457 copy | unchanged copy | 0 | none |
| `ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md` | ADV-457 copy | one replacement: the 159 ruling wording at line 145 | 1 | none |
| `COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md` | ADV-457 copy (v1.3) | unchanged copy; named as the index names it | 0 | none |
| `COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md` | ADV-457 copy | Annex only | 0 | Annex: g, verified slice, verified share, E1/E2, decision zones, five passages quoted verbatim from the addendum copy (11 lines) |
| `ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md` (new, seventh copy) | frozen source of the AMPAR addendum | ADV-457 asserted-replacement method | 9 (6 ADV-nnn mentions, 1 bare ADV, 2 paths, 1 result-file phrase) | none |
| `COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md` | ADV-457 copy | one pointer + Annex | 1 | Annex: F1 to F4 verbatim from the option sheet, linked to D3 to D6 (13 lines) |
| `files_that_travel/` (5 files) | files the interference and pup briefs say travel with them | copied; the three scripts lose a ticket id in their first docstring line; script output compared with the source script (identical) and with the output file (identical) | 3 docstring words | |
| `READ_ME_FIRST.md` (new) | written for the package | reading order, what each file needs, sender vocabulary, what is not in the package | | |

Numbers and labels: `check_package_adv459.py` (independent of the build) PASS for all seven copies (source multiset, minus removed fragments, plus added fragments, plus annex, equals copy); annex numbers all found in their sources; 5 of 5 slice-annex passages verbatim in the AMPAR copy; 4 of 4 F rows verbatim in the option sheet; decisions by who 18 / 3 / 7 as the index states; every code printed on the index page has a key row (42 of 42). Residual id scan: only the file-name tokens adv431 and adv452 (interference brief and the reading guide).

## 2. What each copy needs, and how the need is met
| Copy | Needs | Met by |
|---|---|---|
| Index | key of D, L, PQ; the sheet | Annex (resolved); sheet not shipped (derivations A.2 to A.4, B.3 stay "not available"; stated in the Annex) |
| Index | the myelin brief, the replacement brief and its late-arm addendum | **NOT in the package** (not among the seven copies of this assignment); the index lists them; READ_ME and the Annex say so |
| Slice brief | AMPAR addendum; g, verified share, E1/E2, zones | seventh copy under the file name the brief uses + Annex (resolved) |
| Pup brief | F1 to F4 | Annex (resolved); `design_table.py` and `.txt` shipped |
| Interference brief | three travelling files | shipped; addendum A1 (in-frame exon-deleted products): **pending, not included** (see 4) |
| RNA brief and addendum | "receipts/" and held files named in the text | not shipped; every number is in the text (as the briefs say) |

## 3. Cuts: listed, not applied
`CUT_AUDIT_adv459.tsv` lists, for each log or sender-only section, the numbers and labels found only in that section. A cut is safe by numbers only where the list is empty or holds history figures (counts of items, dates).
| Section | Unique numbers or labels | Proposal for the register pass |
|---|---|---|
| RNA brief Section 12 (dated lines) | 6 numbers and labels HEK, HEK293, NCBI, G2 | cut after checking that the host and accession strings appear in the body (they do not now) |
| RNA addendum dated note (line 147) | 183, 36, 87 | do not cut: fold the three figures into the body at line 103 or 105, then cut |
| Interference brief Section 15 | none; label REDUCED | cut candidate (history of v1 to v1.3); confirm REDUCED is defined in Section 2 or 9 |
| Slice brief Section 9 | 4.6 | cut candidate after folding 4.6 |
| Slice brief Section 11 | 133 (the count of items a reader listed) | cut |
| Slice brief Sections 10, 12, 13 | 29, 5, 5 numbers (sizes and derivations) | **keep**: they carry sizes that supersede the body; fold in a register pass, do not cut |
| AMPAR addendum Section 9 | 133 | cut after moving its sentence on the three design gaps to Section 8 |
| Pup brief Section 14 | 7 numbers (ids, counts) | cut the version-history paragraphs, keep the open design questions |
| Pup brief Section 16 | 11 numbers and ASSUMPTION | keep until the box of 19.1 restates them (the box states the superseded 0.25 series is replaced) |
| Pup brief Sections 17, 18, 19 | content | keep |
Counterexample to "revision logs can be cut": slice Sections 10, 12, 13 and pup Section 16; their figures exist nowhere else.

## 4. Pending and open
- **Addendum A1** (in-frame exon-deleted products): not included, as ordered. The ADV host messaged this window during the work that A1 v1.1 landed (ADV-458) and asked for an eighth copy, an A1 v1.2 that changes a rule (X6 requires every reached row equivalent, else X9) and a rerun of the 8,064-combination enumeration. Not done here: it contradicts this assignment's limits (A1 out; no scientific sentence changed) and a peer message is not the operator's authority. It needs its own assignment.
- Register (D11 list of ADV-452): not applied.
- Second receiver: 55 items, 1 BLOCKING (question 3, see the repair list item 7), 54 MINOR; classes CODE 6, POINTER 16, VOCAB 9, LOG 6, INCOHERENT 14, OTHER 4. Main residual: code collisions (L; D1/D2; A1; R1 to R4) and five unkeyed labels (R1 to R3 slice rate rules, routes R1 to R4, class-selective arm, "cell", "pool").
- Source repairs for the owners: `REPAIR_LIST_FOR_OWNERS_20261204.md` (9 rows: 5 from ADV-457, 1 index wording, 3 from this window).

## 5. Validation rule (research decisions only)
- **Decision named:** offer the package to the operator for the register choice.
- **Minimum useful result:** the three known dependencies resolved by script (done); the remaining dependencies named (this file).
- **GO action:** offer the package for questions 1, 2 and 8 and the briefs, with the list of what is not in it.
- **NO-GO consequence (this result):** the second receiver found one BLOCKING item that was not on the manifest, in question 3 (the stored remainder of the pup null Stage 2 is described differently by the index and by the pup brief). Do not offer question 3 as written until the owner of the pup brief states what the remainder holds; the other seven questions are not blocked by it in the receiver's reading (question 2 depends on a wild-type class the page does not name).
- **Inconclusive use:** the manifest, repair list and mappings stay as the record.
