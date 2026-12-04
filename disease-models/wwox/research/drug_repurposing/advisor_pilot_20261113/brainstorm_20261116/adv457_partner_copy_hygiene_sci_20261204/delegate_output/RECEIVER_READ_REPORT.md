# Receiver read report: partner copies, cold read

Files read (only these six): IDX = PARTNER_INDEX_V3_3 (24 lines); ADD = ADDENDUM c410GA endogenous allele NMD arm V2 (147); RNA = brief c410GA RNA readout (355); SLC = brief P13-P17 slice panel (220); PUP = brief pre-seizure pup panel (296); INT = brief variant interference test V1.3 (257). Line numbers are those of the files as read. Q1 = needs an internal id or convention; Q2 = still sender bookkeeping; Q3 = dangling pointer; Q4 = broken or incoherent.

Not found: no "ADV-nnn" style tickets, no "ruling" and no change-record letters in the six files. Ticket-like tokens survive only inside two file names (finding 40).

| # | Q | File | Line | Quoted words | Why | Sev |
|---|---|---|---|---|---|---|
| 1 | Q1 | IDX | 22 | "28 decisions and 12 information requests (items a party reports: D1, D17, D25, L1, L3, L4, L5, L6, L8, L11, L12, L13)" | The whole paragraph is codes (D1 to D25, L1 to L13) whose key is "Table C" of "the sheet", not supplied. Not interpretable. | BLOCKING |
| 2 | Q3 | IDX | 22 | "**Decisions** (sheet, Table C)" | Table C is in the sheet ("on request"), not in the six files. | MINOR |
| 3 | Q1 | IDX | 18 | "[sheet PQ1; D21]" | Codes PQ1 to PQ8, D21, D8, D14, L9, L12, L13 follow each of the eight questions; no key in the files. | MINOR |
| 4 | Q3 | IDX | 3 | "the 7 laboratory decisions in the sheet" | Points at the sheet; the seven appear only as codes at line 22. | MINOR |
| 5 | Q3 | IDX | 5 | "their derivations are in the sheet (A.3, A.4)" | Sections A.3, A.4 of an unsupplied sheet. | MINOR |
| 6 | Q3 | IDX | 7 | "(full list: sheet B.3)" | Same; "the sheet = the joint plan and decision sheet (on request)" is the only definition. | MINOR |
| 7 | Q3 | IDX | 20 | "**Sharing** (sheet A.2). Of 28 candidate rows, 16 are rejected and 12 kept" | The 28 rows are not shown; "three conditional ones" cannot be identified. | MINOR |
| 8 | Q1 | IDX | 20 | "one coordination note and one conditional row with no saving now" | "Coordination note" and "conditional row" are sheet-internal row types. | MINOR |
| 9 | Q1 | IDX | 3 | "the funder's and brief owners' decisions are not yours to answer" | Roles "funder" and "brief owners" are not defined; "funder's order sheet", "funder's cap on slice work" recur in the table (7 uses). | MINOR |
| 10 | Q3 | IDX | 13 | "`COLLABORATOR_BRIEF_PERAMPANEL_MYELIN_STAGE1.md`" | The myelin brief is one of "the six" but is not among the files supplied; its row is the only description. | MINOR |
| 11 | Q3 | IDX | 15 | "`COLLABORATOR_BRIEF_REPLACEMENT_EXPRESSION_TIME_COURSE.md`" | The replacement brief and its addendum file are not supplied; questions 3 to 5 and the late-arm sizes depend on them. | MINOR |
| 12 | Q3 | IDX | 14 | "its addendum `ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md` (2026-12-03) and the design-options sheet `DESIGN_OPTIONS_SHEET_SLICE_BRIEF.md`" | Neither supplied (see 31). | MINOR |
| 13 | Q3 | IDX | 16 | "with the design-options sheet `DESIGN_OPTIONS_SHEET_PUP_BRIEF.md`" | Not supplied. | MINOR |
| 14 | Q3 | IDX | 11 | "`COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md`" | Index file names do not match the names of the files received (received: _PARTNER_COPY; sixth brief received with "_V1_3_20261204", index gives `..._INTERFERENCE_TEST.md`, line 12). | MINOR |
| 15 | Q3 | IDX | 24 | "a programme note of 2026-12-03, on request" | Pointer to a note not supplied. | MINOR |
| 16 | Q3 | IDX | 11 | "(the endogenous gene in an edited neural line with a decay arm; figures sent on request)" | The addendum is supplied but not named by file in this row; "figures sent on request" points at nothing. | MINOR |
| 17 | Q4 | IDX | 18 | "(4) (4) If the laboratory holds untreated null pups" | Item number printed twice. | MINOR |
| 18 | Q4 | IDX | 5 | "with 33 animals for the slice row and the replacement brief without its optional arm" | The clause gives no number for the replacement brief (64 appears only in the table); the sentence does not parse cleanly. | MINOR |
| 19 | Q4 | IDX | 7 | "**Order sheet** = one funder page naming compound or vector design, comparator, mouse line and background" | INT lines 3 and 210 define the "order sheet" as a five-item list (sequences, host, tags, order of alleles, contact); the index row for INT (line 12) says "funder's order sheet" with the other meaning. Two glosses collide. | MINOR |
| 20 | Q2 | RNA | 5 | "\"Held\" means in the possession of the programme that wrote this brief" | "Held", "programme", "Internal labels (`receipts/`, the predictions file, the held ClinVar export and exon table)" are the sender's own vocabulary, declared as such, then used throughout (lines 13, 15, 26, 91, 93, 94). | MINOR |
| 21 | Q3 | RNA | 11 | "(calibration table: `receipts/control_table.tsv`)" | File named, declared absent (lines 5, 7). The 26-variant calibration set cannot be inspected. | MINOR |
| 22 | Q3 | RNA | 13 | "as listed in the held ClinVar export `WWOX_clinvar_all_variants.csv`" | Internal file name; not supplied. | MINOR |
| 23 | Q3 | RNA | 26 | "Intron 4 is 49,028 nt and intron 5 is 222,570 nt (held table)" | Source is "the held exon table", not supplied. | MINOR |
| 24 | Q3 | RNA | 106 | "sha256 of every segment is in `receipts/intron_cryptic_and_minigene.txt`" | A reader wanting to verify segments is sent to an unsupplied file. | MINOR |
| 25 | Q3 | RNA | 30 | "(the programme's predictions file)" | Unsupplied. Also line 137 "Computations: `receipts/`", line 149 "`receipts/minigene_sizes.py` and `receipts/insert_primers.py`", "`delegate_blind/`". | MINOR |
| 26 | Q2 | RNA | 141 | "cold read by a fresh delegate given only this document; its classification is kept by the programme" | Section 12 "Dated lines (history kept...)" is a revision log of the sender's process: "delegate", "cold read", "second cold read" (144), "receiver-style cold read" (288). | MINOR |
| 27 | Q3 | RNA | 141 | "(design gap G1 of the result file of that cold read)" | "G1", "G2" (145), "closes design gap G1 of the first cold read" (147): gaps and a result file not supplied. | MINOR |
| 28 | Q1 | RNA | 162 | "### 13.3 A second design gap found while reading the vector (G1b)" | Heading carries an internal label; the "first" gap exists only in the log (141). | MINOR |
| 29 | Q2 | RNA | 160 | "printed in section 15.4 (not in a file you need)" | Phrase about the sender's file handling inside a scientific sentence. | MINOR |
| 30 | Q1 | RNA | 133 | "the dated lines of section 14 (thresholds, host, culture state) as written before the variant peaks were read" | "Dated line" means the laboratory's own written-down choices here (also 290) and the sender's revision-log heading (139, section 12). Two meanings; section 14 itself contains no dated lines. | MINOR |
| 31 | Q3 | SLC | 5 | "the NMDAR-only \"silent synapses\" of the addendum" | The AMPAR addendum is not supplied. Its content is needed by lines 36, 140, 165, 172, 190-191, 195, 204, 216-217 ("addendum Section 5", "addendum Section 6", "Addendum Sections 1 and 5"). The AMPA-arm decision rules cannot be read from the file, although line 3 calls it "stand-alone". | BLOCKING |
| 32 | Q1 | SLC | 165 | "how the verified block g of at least 0.9 is measured and reached in the burst slice (addendum)" | "g", "verified share", "verified block" (172, 173, 191, 195, 210) are not defined in the supplied text; the definition sits in the addendum. | BLOCKING |
| 33 | Q1 | SLC | 191 | "9 for the first AMPAR rule (E1, addendum)" | "E1" undefined here (also 219 "the E1 rule of the addendum"). | MINOR |
| 34 | Q2 | SLC | 5 | "\"Held\", \"the record\", \"receipts\" and \"the result file\" are the vocabulary of the programme that wrote this brief" | Self-declared bookkeeping, then recurring: "held notes" (121), "held full-text XML files" (33), "(receipts file)" (103), "`receipts/slice_panel_counts_and_samples.py`" (132), "section 3 of the result file" (132), heading "what the held literature supports" (118). | MINOR |
| 35 | Q2 | SLC | 139 | "cold read by a fresh delegate given only this document; its classification is kept by the programme" | Sections 9, 11, 12, 13 are revision records: "listed 133 items and a verified-block section" (165), "No version number was assigned to this brief before" (179), "one reader" (179), "the programme's contact" (171, 172, 179). | MINOR |
| 36 | Q3 | SLC | 169 | "Source: the sheet `DESIGN_OPTIONS_SHEET_SLICE_BRIEF.md` and its result file" | Unsupplied; line 175 "listed in section 5 of the sheet" sends the reader to a choice list not here. | MINOR |
| 37 | Q3 | SLC | 204 | "the programme's slice sizing and joint resource plan v1.2.1" | A named version of a joint plan not supplied (line 206 repeats). | MINOR |
| 38 | Q1 | SLC | 197 | "### 13.1 The four definitions of Stage 1 (cell 3)" | "cell 3" is an internal label with no counterpart elsewhere in the file. | MINOR |
| 39 | Q4 | SLC | 206 | "its slice animal counts 19, 33, 43 and 58 are the four rows of 13.2" | 13.2 derives 57/33, 46/27, 74/43, 100/58 slices/animals; the 19 comes from 13.1 row 4, so the pointer is partly wrong. | MINOR |
| 40 | Q2 | INT | 3 | "`design_table_adv431_standalone.py` and its output `design_table_adv431.txt` ... and `delta_counts_adv452.py`" | Ticket-like tokens (adv431, adv452) survive inside file names (also 73, 143). | MINOR |
| 41 | Q3 | INT | 3 | "Files that travel with this brief" | These three files are not among the six; line 73 "(counts reconcile with `design_table_adv431.txt`)" relies on them. | MINOR |
| 42 | Q3 | INT | 3 | "versions 1.1 and 1.2 are kept unedited beside it" | Versions not supplied; 15a to 15c describe changes to texts the reader does not have (line 242 "its terms, such as R\*, the origin tag N and \"function\", are the old ones"; R\* and tag N appear nowhere else). | MINOR |
| 43 | Q2 | INT | 3 | "(the version 1.1 receipt: its k grid skips 7 and its Table 2b counts 20 rows" | "receipt" bookkeeping; also lines 240-246: "(delegate, sonnet, medium; report in `delegate_output/COLD_READ_REPORT.md`)", "Defect 1 (blocking)", "Operator-committing sentences". A model name, an internal report path and a process log in a partner copy. | MINOR |
| 44 | Q3 | INT | 244 | "the register of the remaining operative sentences (a separate list waits for the choice)" | Points at an unsupplied list. | MINOR |
| 45 | Q2 | INT | 30 | "**Programme words, defined once.** ... **GO** ... **NO-GO** ... to **re-code** the reach ... **consumers**" | Glossary of the sender's process vocabulary; GO/NO-GO and "dated line in the programme's own matrix" recur at 192-196 and 252-257 ("the programme re-codes the replacement line's reach"). Reads as the sender's internal decisions. | MINOR |
| 46 | Q1 | INT | 30 | "**Ledger entries `-05` and `-07`**" | Short codes; full ids only at 222 and 229; line 95 "The ledger reads function on its `-05` readout and `-05` is itself unrun"; line 65 "REP-01 and REP-19 in the programme's repair queue". | MINOR |
| 47 | Q3 | INT | 35 | "[H:S1, the programme's own statement \"nobody has tested it\"" | Origin tags [H:S1], [H:S2], [H:S4 row 7], [H:S6], [H:S7], [H:S8], [H:S10, Fig 5] (35, 37, 43-45, 71) point at the sender's own records not supplied; line 47 "Earlier internal notes call the Q230P datum ..." names notes not supplied. | MINOR |
| 48 | Q3 | INT | 238 | "`ADDENDUM_A1_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md`" | Separate addendum not supplied (stated "not part of this brief"). | MINOR |
| 49 | Q4 | INT | 216 | "read the primary sources of S1, S4, S5 and S8" | S1, S4, S8 are the sender's ledger and census (HELD), not primary sources; wording does not fit the Section 13 table. | MINOR |
| 50 | Q3 | INT | 3 | "version 1.2 repaired after a decision on the interference positive control" | "a decision" is not stated anywhere in the supplied text. | MINOR |
| 51 | Q2 | ADD | 89 | "a census of 2026-09-22 found no WWOX experiment with an NMD arm" | Sender's internal census, not available; also "in any source the programme holds" (89). | MINOR |
| 52 | Q2 | ADD | 147 | "> **Dated note (2026-12-04; the text above is kept).**" | A process note appended. | MINOR |
| 53 | Q4 | ADD | 145 | "(111 at most with extensions of calls, and at most 159 if a third clone and a second mock-edited clone are also needed)" | "At most" figures in the body (also 103) are contradicted by the closing note (147: "are not upper bounds"); the body was kept and corrected afterwards. IDX line 11 uses the corrected wording. | MINOR |
| 54 | Q1 | ADD | 132 | "the reference genotype and Q230P (other alleles, unaffected by this addendum)" | "The reference genotype" (also INT line 3 "a reference genotype class") is not defined in the supplied files. | MINOR |
| 55 | Q2 | ADD | 123 | "**Decision this addendum informs:** what the programme drafts next" | "GO action", "NO-GO consequence", "what the programme drafts next" (123-128) are the sender's decision bookkeeping. | MINOR |
| 56 | Q2 | PUP | 3 | "Version 1.1 (version 1 repaired after a cold read by a reader who had only this document" | Revision history in the header; line 189 "Version 1 (sha-256 `a85f1d11...`) was read by a reader ... It raised 59 items ... kept by the programme". | MINOR |
| 57 | Q3 | PUP | 3 | "Two files travel with this brief: `design_table.py` and its output `design_table.txt`" | Not among the files supplied (also 112, 289); the text says they are not needed. | MINOR |
| 58 | Q3 | PUP | 218 | "Source: the programme's result note of 2026-12-03 and its sheet `DESIGN_OPTIONS_SHEET_PUP_BRIEF.md` (script and output under `receipts/`; recomputed blind by one delegate)" | Unsupplied. Same for 228 ("33 brief quotes checked verbatim by script"), 238, 247 ("which do not travel with it"); 296 item 8 admits it. | MINOR |
| 59 | Q3 | PUP | 224 | "**Decisions that belong to the funder** are listed first in the sheet (F1 to F4)." | F1 to F4 exist only in the sheet; line 273 "(F1 and F2 of Section 16)" points at labels Section 16 does not print. | BLOCKING |
| 60 | Q3 | PUP | 211 | "held ingestion `analysis/repudi2021_complete_bundle_ingestion_20260923.md`, section F.1" | Internal path as a locator in Section 15's table; line 212 "held ingestion, section C.2 ... and lines 599-602". | MINOR |
| 61 | Q2 | PUP | 157 | "## 11. Guards, in the order the pre-mortem listed the failure reasons" | Process word "pre-mortem"; item 2 reads "*No design*: this document." (160), a failure-list entry answered by the document itself. | MINOR |
| 62 | Q3 | PUP | 126 | "the programme's own sheet is not needed to run the study" | Reference to an unsupplied sheet. Also 184 "as quoted in the programme's earlier notes (not supplied)" (70, 185). | MINOR |
| 63 | Q3 | PUP | 233 | "the perampanel myelin Stage 1 brief uses wild-type pups" | Refers to the myelin brief (not supplied). | MINOR |
| 64 | Q4 | PUP | 214 | "The margins of Section 6 stay as written" | Wrong section left in the text (margins are in Section 3, control classes in Section 4); the correction is a redirection at 295 item 7, not a repair in place. | MINOR |
| 65 | Q1 | PUP | 233 | "**Dropped as measure-only:**" | "Measure-only" is an internal category not explained. | MINOR |

## Counts by file

- IDX: 19 findings (1 BLOCKING, 18 MINOR)
- RNA: 11 findings (0 BLOCKING, 11 MINOR)
- SLC: 9 findings (2 BLOCKING, 7 MINOR)
- INT: 11 findings (0 BLOCKING, 11 MINOR)
- ADD: 5 findings (0 BLOCKING, 5 MINOR)
- PUP: 10 findings (1 BLOCKING, 9 MINOR)
- Total: 65 findings, 4 BLOCKING, 61 MINOR.

## Repeating types

The main repeat is the dangling pointer to companion material that does not travel: the sheet and its section and row codes (A.2, A.3, B.3, Table C, PQ1 to PQ8, D and L numbers, F1 to F4) in the index and the pup brief; named addenda, options sheets and sibling briefs (slice addendum, myelin and replacement briefs, in-frame addendum, versions 1.1 and 1.2); and "receipts/", "result file", "result note" and "held" records in RNA, SLC, PUP and INT. Second, the sender's revision-log sections remain partner-visible text: RNA section 12, SLC sections 9 and 11 to 13, PUP sections 14 to 19 and INT section 15 ("cold read", "delegate", "defect", version history, a sha-256 of an earlier version, a model name and an internal report path), together with a glossary of process words ("programme", "held", GO/NO-GO, re-code the reach, ledger entry codes). Third, internal labels without a key: G1/G1b/G2, "cell 3", E1, "g" and "verified share", ledger `-05`/`-07`, R\* and origin tag N, "funder", "brief owners". Fourth, two real incoherences left by earlier edits: the "at most 159" figures contradicted only by an appended dated note, and "order sheet" with two different meanings across the index and the interference brief. Ticket tokens proper survive only in two file names (adv431, adv452) in the interference brief. The slice brief is the hardest to read cold: its AMPA-arm rules and the quantity "g" are defined only in a missing addendum, although its opening says "stand-alone".
