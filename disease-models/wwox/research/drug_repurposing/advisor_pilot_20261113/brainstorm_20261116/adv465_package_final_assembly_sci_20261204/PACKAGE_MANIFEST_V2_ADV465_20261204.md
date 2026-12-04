# Package manifest v2 (ADV-465, 2026-12-04; internal, for the operator and ADV; the partner-facing guide is `partner_package_v2/READ_ME_FIRST.md`)

Hypothesis level, research use only. Not medical advice. No dose, amount or concentration. The ADV-459 manifest (`PACKAGE_MANIFEST_ADV459.md`) and its folder are unedited; this file is new and replaces it as the current manifest if ADV accepts the set. Package folder: `partner_package_v2/` in this folder (the ADV-459 `partner_package/` stays as the earlier set). Checks: `receipts/check_assembly_adv465.py` (independent of the builds), output `LOG_check_assembly_adv465.txt`.

## 1. What is in the package, how each file was made, and its sha-256 (first 16 hexadecimal digits; full values in `PACKAGE_FILES_SHA256_adv465.json`)
| Package file | Made from | Method | sha-256 |
|---|---|---|---|
| `PARTNER_INDEX_V3_5_20261204.md` | index v3.4 (ADV-462, source unedited) | step 0: 14 asserted replacements (title, A1 and A1-INT in Terms, the A1-INT pointer in row 6, qualification 12 to 14 per run and 48 to 56, totals 186 to 194 and 278 to 286, k of 4 to 7 up to a spread of 0.12, the readout cell of row 6, question 3 parts (a) and (b), question 7, 30 decisions, 26 ready and 4 deferred with 20 the funder's, "interference D23 to D27"); step 1 (ADV-457) 2 and step 2 (ADV-459) 5 pointer replacements as in ADV-462; Annex re-derived from Table C v1.5 by script | `f240544d30147caa` |
| `COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md` | ADV-459 package file | byte-identical | `576b782c19d2…` |
| `ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md` | ADV-459 package file | byte-identical | `3aa73ee44049…` |
| `COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md` | ADV-459 package file (brief v1.3) | byte-identical (its sha-256 `1b19fd738aaf…` is the one the A1 copy names) | `1b19fd738aafc34c` |
| `ADDENDUM_A1_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md` (new in the package) | A1 v1.3 (this window) | partner copy by the ADV-457 method: 13 occurrences of the ADV-461 copy plus 2 renames (title and one sentence: A1-INT), annex rebuilt (D23, D24, L13 as ruled, PQ6, SC21 to SC24, the index file name v3.5) | `fea0cd6905565…` |
| `COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md` | ADV-459 package file | byte-identical | `71fa887c5981…` |
| `ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md` | ADV-459 package file | byte-identical | `7eaf6a0dc728…` |
| `COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md` | ADV-459 package file | byte-identical | `cfa6ab00334c…` |
| `files_that_travel/` (5 files) | ADV-459 package files | byte-identical | in the JSON |
| `READ_ME_FIRST.md` | ADV-459 `READ_ME_FIRST.md` | 5 asserted replacements: the index file name (line 9 of the old text named v3.3), the "not in this version" clause removed from row 4, new row 4a (the A1-INT addendum), a vocabulary bullet on A1 and A1-INT, the closing paragraph | `09f9d5d9d61b…` |

The eight partner copies are: the index page, the RNA brief, the RNA addendum, the interference brief, the A1-INT addendum, the slice brief, the AMPAR addendum, the pup brief.

## 2. What the source files are (unedited, new dated files beside them)
A1 v1.3 `ADDENDUM_A1_V1_3_…_20261204.md` (from v1.2 by 7 asserted replacements; the three host rulings and the version label), its partner copy, `PARTNER_INDEX_V3_5_20261204.md` (source) and its partner copies, `OPERATOR_PAGE_V3_2_ADV465_20261204.md`, enumeration `OUTPUT_ENUMERATION_A1_V1_3_adv465.txt`, mappings `MAPPING_*_adv465.tsv`, `PACKAGE_FILES_SHA256_adv465.json`, the receiver-read brief and report.

## 3. What each copy needs, and how the need is met (changed since ADV-459 in bold)
| Copy | Needs | Met by |
|---|---|---|
| Index | key of D, L, PQ; the sheet | Annex of **42 codes (30 decisions incl. D26, D27; 12 information requests)**, re-derived from Table C v1.5 by script; sheet not shipped |
| Index | the myelin brief, the replacement brief and its late-arm addendum | not in the package; the index and READ_ME say so |
| Interference brief | three travelling files; **addendum A1-INT** | files shipped; **the addendum is now in the package (row 4a of READ_ME)** |
| A1-INT addendum | the brief (its sections are cited); the index Annex keys | brief in the package, its sha named in the copy and equal to the file's; annex at the end of the copy |
| Slice, pup, RNA copies | as in ADV-459 | unchanged |

## 4. Cuts: still listed, not applied
`CUT_AUDIT_adv459.tsv` and section 3 of the ADV-459 manifest stand (register pass; D11 list unapplied by order). No cut was made here.

## 5. Pending and open
- Register (D11 list of ADV-452): not applied.
- Repair list reduced: `REPAIR_LIST_V2_FOR_OWNERS_20261204.md` (4 rows open in a package file, 1 in a source only, 4 closed; 5 new items).
- Receiver read of the whole folder: `delegate_output/RECEIVER_READ_REPORT.md`, summarised in `RESULT_ADV465_SCI_20261204.md`.
- Operator page v3.2: two number additions only; its stale pointers are in the repair list (N4).

## 6. Validation rule (research decisions only)
- **Decision named:** offer the assembled package (eight partner copies, one READ_ME, this manifest) and operator page v3.2 to the operator as the single current set.
- **Minimum useful result:** the three rulings in A1 v1.3 with the enumeration rerun; the index and its Annex consistent with sheet v1.5 by script; the page with the two numbers; the package as one folder; one receiver read. Met (see the result file for the read).
- **GO action:** offer the set; the register stays the operator's choice.
- **NO-GO consequence:** v1.2, v3.4 and the ADV-459 package stay the accepted set, with the dated rulings as the only difference.
- **Inconclusive use:** the check output and the receiver report stay as the record.
