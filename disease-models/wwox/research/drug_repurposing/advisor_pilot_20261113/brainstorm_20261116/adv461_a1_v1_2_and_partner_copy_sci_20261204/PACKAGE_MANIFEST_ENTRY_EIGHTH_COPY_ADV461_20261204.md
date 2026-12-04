# Package manifest entry: the eighth copy (ADV-461, 2026-12-04; internal, for the operator and ADV)

Hypothesis level, research use only. Not medical advice. No dose, amount or concentration. This is a **new dated file**: the ADV-459 manifest
(`PACKAGE_MANIFEST_ADV459.md`) and the ADV-459 package folder are unedited (git shows no modified tracked file under the brainstorm folder; `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv461_a1_v1_2_and_partner_copy_sci_20261204/scripts/check_a1_copy_adv461.py`).
It closes item 4 of that manifest ("Addendum A1: not included, pending") for the file, not for the register choice.

## 1. The entry (same columns as section 1 of the ADV-459 manifest)
| Package file (name to use) | Made from | Method | Replacements | Appended |
|---|---|---|---|---|
| `ADDENDUM_A1_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md` (the name that the interference brief's own file pointer gives; the text states "version 1.2") | A1 version 1.2 (`ADDENDUM_A1_V1_2_..._20261204.md` of this folder, sha-256 `432eddc197c40ca2c191cee056c0b4fff4b18b4b32c741d678ee1ab101d21eb7`), whose own source is A1 version 1.1 of ADV-458 by 35 asserted replacements | ADV-457 library, asserted replacements, own copy file `..._V1_2_..._PARTNER_COPY.md` (to be copied into the package under the name in the first column) | 13 occurrences, 12 of them removing 16 ticket tokens (ADV-416 five times, ADV-421 twice, ADV-436 once, ADV-447 five times, ADV-449 once, adv451 twice in two file names); ten of the thirteen remove ids, one drops a reference to drafts that do not travel, one replaces the sha-256 of the brief (the package copy of the brief has its own sha-256 after id removal) and one adds the pointer to the annex (no id); every row is in `MAPPING_A1_V1_2_adv461.tsv` | Annex: the codes D23, D24, L13 and the question PQ6 of the partner index page, with who answers (glosses of the ADV-459 key, each shown there to match Table C), and a line on the numbering SC21 to SC24 (about 12 lines, with the identification of the sixth brief, of the operator and of Section A10) |

Numbers and labels: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv461_a1_v1_2_and_partner_copy_sci_20261204/scripts/check_a1_copy_adv461.py` (independent of the build) PASS: source multiset minus removed fragments plus added fragments plus annex equals the copy
(1 094 numbers and 655 codes in the source, 1 096 and 656 in the copy; the extra tokens are the digits of the new sha-256 and the annex); the copy ends with the annex file byte for byte;
annex numbers all found in the Table C row of their code or in the copy; line count before the annex equals the source's (206); residual id scan 0 (ADV-n, RP-n, bare ADV, adv-n in a file name, "ruling", "ticket");
A1 v1.1 and the ADV-458 files unedited.

## 2. What the copy needs, and how the need is met
| Needs | Met by |
|---|---|
| The brief (sixth brief of the index) in the package | the package copy of version 1.3 (`COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md`, sha-256 `1b19fd738aafc34cca48f65541defe1429cc207b6e4c09956387a6566f309ff1`), named in the copy's first section; Section A1 of the copy cites the brief's sections by their version 1.3 numbering |
| The codes D23, D24, L13, PQ6 and the numbering SC21 to SC24 of Section A10 | the annex; the index page's own Annex keys the same codes |
| The records ADV-447, ADV-416, ADV-421, ADV-436, ADV-449 and the antibody epitope census | not shipped; each is named in words in the copy (class table, exon geometry, decision map, readout limits, cold read) and every number the text takes from them is printed in the text, as the text says |
| The count script of the arm | not shipped (named as the sender's script, "does not travel"); the counts are in Section A6 and were recomputed (`OUTPUT_K_ROWS_V1_3.txt`) |

## 3. Pending and open (for the eighth copy only)
- The copy was **not placed in the ADV-459 package folder** (another assignment's folder, landed and unedited). Placement is one file copy under the name in section 1, plus the line "Addendum A1 (in-frame exon-deleted products)" in `READ_ME_FIRST.md` of the package, which belongs to the package's owner.
- The register (D11 list of ADV-452): not applied here; A1 carries its own "Register" paragraph and is a draft for the operator's decision.
- Receiver read of the copy: the diff-only delegate of this window (`delegate_output/REPORT.md`); a cold receiver without the sender's context was not run.
- Residual sender vocabulary in the copy (programme, "held", HELD-ANALYSIS, GO and NO-GO as the sender's labels): explained once in the copy's "Words that mean two things" sentence, not removed; it is a register-pass item, as for the other seven copies.
