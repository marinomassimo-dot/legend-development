# Receiver read of partner_package_v2 (ADV-465 delegate, sonnet, medium)

Hypothesis-level research documents only. No dose, amount or concentration is added here, and no individual is described.

## Scope: what I checked and what I did not

- Read in full, every line, in this order: `READ_ME_FIRST.md`, `PARTNER_INDEX_V3_5_20261204.md`, the interference brief (257 lines) and its addendum A1-INT (223), the RNA brief (355) and its addendum V2 (147), the slice brief (231) and its AMPAR addendum (74), the pup brief (309), and the five files in `files_that_travel/`.
- Read nothing outside the folder. No web, PubMed or memory.
- Arithmetic I checked and found to agree:
  - The index decision tally: 42 items = 30 decisions + 12 information requests, 26 ready and 4 deferred, 20 funder, 3 brief owners and 7 laboratory, and the by-brief list sums to 42.
  - The interference counts: 11 shared + 8 per allele = 19 and 27 and 35 conditions per run; 48 to 56 in qualification; 138 and 230 after qualification; 186 to 194 and 278 to 286 in all; 10 and 14 runs. The addendum deltas (+12/+20, +48/+80, +81/+135) and its totals (186/310, 219/365) also agree with these.
  - The RNA plate: 13 constructs, 39 and 78 preparations. The RNA addendum: 51/63 preparations, 99/111 with extension, 159.
  - The litter conversions for 19, 33, 43 and 58 slice animals, and for the pup row at 1/4, 3/16 and 1/8. The pup "132 animals, 68 knockouts, 39/52/78 litters" row. The combined-colony litter counts of the sharing paragraph (all consistent with about 77 nulls without the late arm and about 90 with it).
- I re-ran `delta_counts_adv452.py` (with `python3 -I`, from outside the folder). It reproduces the brief's Table 1, Table 3 (35, 28 and 21 rows), Table 4 and both worked examples. I also recomputed the addendum's 16-row column by hand.
- The sha256 printed in A1-INT line 5 matches the interference brief file.
- Not checked:
  - Any figure that rests on a document absent from the folder (myelin brief, replacement brief and its A1, two option sheets, the joint sheet). These are the myelin 24/8/32 and the replacement 64/68/75/81 and 31/34/38 litter figures. I checked them only for internal consistency of the index.
  - The sequences, coordinates, PMIDs and primer arithmetic of the RNA brief (apart from the V = 222 and 109 and the size tables, which I spot-checked by addition).
  - The slice-power tables and the pup permutation tables (spot-checked against `design_table.txt` only).

## 1. Could not understand without the programme

| # | File, line | Quoted fragment | What I would have had to ask | Rating |
|---|---|---|---|---|
| 1.1 | Index 7 | "the sheet = the sender's joint plan and decision sheet (not part of this package ...)" | Every "[sheet X]" citation (A.2, A.3, A.4, B.3, "section 5 of the sheet") is unreachable. Please send, or confirm that nothing I must act on lives there. | NOTE (the index says so) |
| 1.2 | Index 20 | "Of 28 candidate rows, 16 are rejected and 12 kept" | What are the 28 rows, and which 12 are kept? The package never lists them. Only four are named (SC21 to SC24, in A1-INT). | MINOR |
| 1.3 | Index 24 | "The slice row's mouse-line facts: a programme note of 2026-12-03, on request." | The 28 to 32 weeks "from ordering (inference)" figure (index line 14) rests on this note. | MINOR |
| 1.4 | Index 13, 15 and READ_ME 28 | "the myelin Stage 1 brief and the replacement time-course brief ... are not in this version" | The sixth, replacement and myelin rows quote numbers (24 + 8 sentinels; 64 and 75 animals) I cannot check. Questions 4 and 5 are said to be self-contained, which they are. | NOTE |
| 1.5 | Index 62 (D27) | "whether the T4 allele block (a product ending at residue 352) is offered ..." | What is "T4"? The key itself says no document is in the package. "Ending at residue 352" also collides with A1-INT, where 352 is the length of the exon 7 deleted product and the last residue deleted in the exon 6 to 8 product. | MINOR |
| 1.6 | Index 63 (L1) | "q0 and the silent cut above it; the rate rules R1 to R3" | "Rate rules R1 to R3" are not defined anywhere. The slice brief has rules by name, not R1 to R3. The "silent cut" is only hinted at in slice 12 ("baseline silent fraction and a silent cut above it"). | MINOR |
| 1.7 | Index 76 and 84 (L12) | "gate G0 ... and the routes R1 to R4 (questions 4 and 5)" | "Gate G0" and "routes R1 to R4" belong to the absent replacement addendum. Question 5 asks for routes, but I do not know what R1 to R4 are. | MINOR |
| 1.8 | Index 54 (D19) | "primary form of the near-parity statement Q2" | Q2 in the replacement brief is not defined here. Here Q2 means the interference brief's pellet-share statement. | MINOR |
| 1.9 | Index 56, 74 (D21, L10b) | "class L and the class-finding step"; "the optional Sham arm" | Both belong to the absent replacement brief. "Class L" is explained only as a vector class (index 7), but it is also the name of a code family (L1 to L13). | NOTE |
| 1.10 | Index 12 | "(the sixth brief)" | Why is the interference brief "sixth" when it is listed second? Presumably order of writing, but this is not stated. | NOTE |
| 1.11 | Index 18, Q7 | "partner engagement of the first WW domain, per total tag A" | "Tag A" is defined only in the interference brief (section 2). It is undefined on the page that asks the question. | NOTE (READ_ME routes the reader there) |
| 1.12 | Interference 3 | "the version 1.1 receipt ... versions 1.1 and 1.2 are kept unedited beside it" | I cannot see 1.1 or 1.2. "Receipt" is a programme term (RNA 5: "internal labels"). | NOTE |
| 1.13 | Interference 30 | "Ledger entries `-05` and `-07`: the programme's experiment ledger entries" | I cannot read the ledger. S1 and S8 (line 222, 229) give the full names but no content. | NOTE |
| 1.14 | Interference 65 | "recorded as wrong catalytic residues; REP-01 and REP-19 in the programme's repair queue" | Why S281A and T266A are forbidden rests on an unseen queue. The brief gives the rule, so the action is clear. | NOTE |
| 1.15 | Interference 242 | "report in `delegate_output/COLD_READ_REPORT.md`" | A path to a file I do not have. | NOTE |
| 1.16 | Interference 244 | "the register of the remaining operative sentences (a separate list waits for the choice)" | Which sentences? What choice? | MINOR |
| 1.17 | Interference 35, 43 | "[H:S1, the programme's own statement ...]"; "[H:S4 rows 4 and 6]" | The "held" census rows (S4, S6, S7, S8) are programme records I cannot open. Section 13 describes them but gives no content. | NOTE |
| 1.18 | A1-INT 146 | "OTH-IF row of the programme's strategy-by-allele-class matrix" | "OTH-IF" is explained only in words. The matrix, the "class table T1" (line 23) and the "exon-geometry analysis, section 5" are not supplied. | NOTE (A10, A11 say they ask nothing of me) |
| 1.19 | A1-INT 5, 223 | "the sender's joint plan (its Section A10 ...)"; "the current plan is version 1.5" | The plan's version is given as 1.4 and 1.5 here, and "v1.2.1" in the slice brief. See 3.14. | NOTE |
| 1.20 | RNA 5 | "Internal labels (`receipts/`, the predictions file, the held ClinVar export and exon table) are not part of this document" | The calibration claim ("6 of 11 variants with SpliceAI below 0.2", line 11) cites `receipts/control_table.tsv`, which I cannot check. | NOTE |
| 1.21 | RNA 141, 144, 145 | "design gap G1 ... the two open design gaps G1 and G2 of the second cold read" | G1 and G1b are explained (13.3). G2 is not stated separately; I infer it is the second host. | NOTE |
| 1.22 | RNA addendum 89 | "a census of 2026-09-22 found no WWOX experiment with an NMD arm" | The census is not supplied. | NOTE |
| 1.23 | Slice 171, 179 | "for the laboratory and for the programme's contact"; "goes to that contact, not to the laboratory" | Who is "the programme's contact"? I need a name or role to reply to. Section 13 only says the programme coordinator wrote it. | MINOR |
| 1.24 | Slice 197 | "### 13.1 The four definitions of Stage 1 (cell 3)" | "Cell 3" refers to a cell of the sheet. Pup 266 and 275 have "(cell 1)" and "(cell 2)". All three are unresolvable. | NOTE |
| 1.25 | Slice 175, 103 | "The funder's and the laboratory's choices are listed in section 5 of the sheet"; "(receipts file)" | The sheet and receipts are not available. D8 and D10 are in the index Annex. | NOTE |
| 1.26 | Slice addendum 5 | "Perampanel is the compound named in the programme's question" | Index and briefs say "named by class". Here a compound is named. Not an action problem, but the "programme's question" is unseen. | NOTE |
| 1.27 | Pup 126 | "the programme's own sheet is not needed to run the study" | Reassuring; the sheet is again unseen. | NOTE |
| 1.28 | Pup 211, design_table.py 16 | "held ingestion `analysis/repudi2021_complete_bundle_ingestion_20260923.md`"; "held note therapeutic_repair_candidates.md" | Path-style references to files I do not have. The inputs that matter are restated in the text. | NOTE |
| 1.29 | Pup 233, 234 | "the perampanel myelin Stage 1 brief uses wild-type pups"; "the vision domain stays a held lead" | The myelin brief is absent. The "vision domain" lead is unexplained. | NOTE |
| 1.30 | Pup 157 | "in the order the pre-mortem listed the failure reasons" | What is the pre-mortem? A programme document. | NOTE |
| 1.31 | READ_ME 28 | "Questions 3 to 5 of the index page refer to the replacement brief" | Question 1 also concerns the replacement and pup null line. Question 3 is mainly about the pup brief's P17 archive. | NOTE |
| 1.32 | Index 18, Q3 | "the pup brief's null Stage 2 (if it runs) would keep, in its P17 arm ..." | The pup brief's Stage 2 null arms are B1 and B2. "P17 arm" means B2. Not stated, but resolvable by reading the pup brief. | NOTE |

## 2. Codes that do not resolve, or resolve twice

Codes fully keyed in the folder, with no problem found: D1 to D27, L1 to L13 (with L2a, L2b, L10a, L10b), PQ1 to PQ8 (index Annex); O1 to O9, Q1a to Q5, V1 to V7, CR, R\* and TC1/TC2/IC/PC/MIX/H1/H2/N/R/R2/U (interference brief); X0 to X9, AV1/AV2, SC21 to SC24 (A1-INT); F1 to F4 (pup Annex); E1 to E3, g, B, q0 (slice documents).

### 2a. Unresolved (no key in the folder)

| Code | Where used | Quote | Rating |
|---|---|---|---|
| T4 | Index 62 (D27) | "the T4 allele block (a product ending at residue 352)" | MINOR (the key itself says no text exists) |
| R1 to R3 (rate rules) | Index 63 (L1) | "the rate rules R1 to R3" | MINOR |
| R1 to R4 (routes) | Index 76 (L12) | "the routes R1 to R4 (questions 4 and 5)" | MINOR |
| G0 | Index 7 (Terms), 76 | "gate G0 = the laboratory's statement of that sign and day ..." | NOTE (the index defines the idea but not the document that uses it) |
| Q2 (replacement) | Index 54 (D19) | "near-parity statement Q2" | MINOR (see 2b) |
| Sham arm | Index (L10b) | "the optional Sham arm" | NOTE |
| class-finding step | Index (D18) | "class L and the class-finding step" | NOTE |
| A.2 to A.4, B.3 | Index 5, 7, 20 | "derivations are in the sheet (A.3, A.4)"; "full list: sheet B.3" | NOTE |
| SC1 to SC20, SC25 to SC28 | Index 20 ("28 candidate rows") | only SC21 to SC24 appear (A1-INT 173-176) | NOTE |
| cell 1, 2, 3 | Pup 266, 275; slice 197 | "(cell 3)" | NOTE |
| OTH-IF, class table T1, "C (conditional)" | A1-INT 5, 23, 146 | "OTH-IF row of the programme's strategy-by-allele-class matrix" | NOTE |
| ADV-431 and ADV-452 (file names) | `design_table_adv431*`, `delta_counts_adv452.py` | tags inside file names, never explained | NOTE |
| D4, D7, P5, D3-type tags inside scripts | `delta_counts_adv452.py` comments ("# D4: bin rule", "(D7)", "(P5)") | script comments | NOTE (they look like index codes but are not) |
| S1/S2 inside "Suppl. Fig. S3C", "S3B" | Slice 31 and 36 | figure labels (fine) | NOTE |

### 2b. Codes with two or more meanings (index Annex versus documents)

| Code | Meaning 1 | Meaning 2 (or 3) | Where | Rating |
|---|---|---|---|---|
| D1, D2 | Index Annex: D1 = myelin order sheet, D2 = how far a flat result reaches | Interference: D1 and D2 = catalytic-dead construct at ratios 1:1 and 3:1 (brief 77; A1-INT 5, 89, 217 note it) | Index 36 to 37; interference 77 | MINOR. A1-INT warns; the brief itself does not, and the index does not warn about the brief. |
| D (alone) | Index prefix for "decision or order sheet" | Interference: the catalytic-dead construct D (brief 65) | Interference 65 | NOTE |
| L1, L2 | Index Annex: L1 slice information, L2a/L2b slice decisions | Interference: reduction series L1 and L2 (brief 20, 77; addendum A6) | Index 63; interference 20 | MINOR |
| L (alone) | Index Terms: "Class L" = a viral vector class (7) | RNA brief: L = detection floor (note 2, line 7), L = the long primer pair (line 38); RNA addendum: L_1, L_2 per-round floors (A4) | RNA 7, 38; addendum 60 | MINOR. RNA 7 warns about its own two; the index Terms do not warn. |
| L1 to L13 (items) | Index key | slice and pup "L" nothing | n/a | |
| A1 | Index: replacement brief's late-arm addendum (not present) | A1-INT (interference addendum); "arms A1 and A2" of the pup brief; the A1 to A12 sections of A1-INT | Index 7; READ_ME 20; A1-INT 5; pup 53 | NOTE. All four meanings are explained, but only by cross-reading three documents. Also A1-INT has an A0, so "A1 to A12" in the index understates it. |
| A3 | A1-INT: "replacement brief's control A3" (line 175) | pup arm A3; A1-INT Section A3 | A1-INT 175 | NOTE |
| Q1 to Q5 | Interference decision statements | The eight "questions" of the index and PQ1 to PQ8; D19's Q2 | Interference 114; index 18 | MINOR |
| V1, V2 | Interference validity conditions V1 to V7 | RNA primer pairs V1 and V2; V = vector-exon product size; "V0" (condition) is not a validity condition (A1-INT 5, 17 says so) | RNA 170 to 173; interference 128 | NOTE |
| M | Interference margin M | M1, M2, M2' minigenes (RNA); MIX | RNA 76, 164 | NOTE |
| S1, S2 | Interference sources S1 to S10 (S1 = a ledger entry) | pup satellite arms S1 and S2; A1-INT S11 to S18; S-KO/S-WT/S-HT groups | interference 222; pup 57, 60 | MINOR (a reader of three documents will hit "S1" twice) |
| R, R1 to R4 | Interference reference arm R, R2; R\* | pup readouts R1 to R4; index "R1 to R3" and "R1 to R4" | pup 86 to 89; index 63, 76 | MINOR |
| Gate 0 / G0 | Index: "gate G0" of the late arm | RNA addendum: "Gate 0 (before editing, on the parent)" (A2) | Index 7; RNA addendum 30 | MINOR |
| Stage 1/Stage 2 | Pup: neuron-targeted/null | Myelin Stage 1; slice Stage 1 (two definitions, slice 13.1); interference variant stages 1 and 2 (also qualification) | Index 7 defines only the pup meaning | MINOR |
| B | Slice block share B | Pup arms B1, B2; "sheet B.3" | slice 5; pup 58 | NOTE |
| C | A1-INT competition and "C (conditional)" | (A1-INT 5 says so) | A1-INT 5 | NOTE |
| Option 1, 2 | A1-INT: arm carried in stage 2 or as own stage | RNA options 1 to 5 | A1-INT 93; RNA 74 | NOTE |
| "explanation C" | A1-INT 53: "the brief's explanation C" | The brief names INTERFERENCE, INERT, COMPETITION, with no letter C | interference 51 to 55; A1-INT 53 | NOTE |
| P | Index: postnatal day; also the old condition P (script) | IC replaced it in v1.2 | `design_table_adv431.txt` line "D, P, PC" | NOTE |

## 3. Two documents that disagree on a number or a name

I found no BLOCKING disagreement. Most disagreements are announced by the documents themselves (version boxes and redirections). I list the ones a partner could trip on.

| # | Documents | Quotation A | Quotation B | Rating |
|---|---|---|---|---|
| 3.1 | Index 20 versus its own list | "Of 28 candidate rows, 16 are rejected and 12 kept: 8 shares ... one coordination note and one conditional row" | The kept set it then enumerates is 8 + 1 + 1 = 10, not 12. | MINOR |
| 3.2 | Index D26 versus A1-INT A10 | Index 61: "none; step A only (+12 or +20 ...); the full arm in stage 2 (+48 or +80); or an own stage (+81 or +135)" (four forms) | A1-INT 179: "carry the arm as Step A only, as the full arm, or not at all" (three forms; the own stage appears as Option 2 in A6 line 102) | MINOR |
| 3.3 | Index D3 versus pup Annex F1 | Index 38: "8, 12, 16, 20 or 24 per arm (F1)" | Pup 306: "accept 8 per arm; 16; 24; or a wider margin". Pup 195 says "about 16 to 20 per arm". F2 is margin only, but the index folds the margin into D4. | MINOR |
| 3.4 | Index interference title versus brief | Index 12: "lower the amount, solubility or function of an added wild-type WWOX copy" | Interference 1: "lower the amount, the solubility or the partner engagement of an added wild-type WWOX copy". Brief 244 (Defect 3) deliberately removed the word "function". | MINOR |
| 3.5 | Index dates versus the text they date | Index 11 to 16: RNA brief 2026-12-02; slice brief 2026-12-02; pup brief 2026-12-03 | RNA brief has sections dated 12-03 (lines 142 to 145) and the addendum V2 is 12-04; slice 13 is "2026-12-04" and calls itself "state of 2026-12-04" (line 179); pup box 253 is "Version 1.5, 2026-12-04" | MINOR |
| 3.6 | Pup Section 8, Section 16, Section 19 box, index | Pup 123: "about 0.23 ... (about 0.54 at 12, 0.74 at 16 and 0.86 at 20 per arm)". Pup 220: "0.25, 0.47, 0.63, 0.74 and 0.82 at 8, 12, 16, 20 and 24" | Pup 255 (box): "0.16 / 0.47 / 0.65 / 0.77 / 0.84"; index 16: "about 1 case in 6 at 8 per arm and 4 in 5 at 22". Pup 195 (Section 14): "power 0.74 to 0.86 at the margin of 1.0 SD". The box overrides, and the index agrees with the box. | MINOR (a reader of Section 8 alone would use 0.23 and 0.86; 19.3 item 5 redirects, READ_ME line ~19 says the box holds) |
| 3.7 | Pup 258 versus 220, 271 | Box 258: "40 / 22 / 10 (design's rule); 41 / 24 / 11 (extra pilot); 32 / 18 / 9 (known SD)" | Pup 220: "32, 18 and 9 at margins of 0.75, 1.0 and 1.5 SD" is read as the general figure; 19.1 line 271 says it "belongs to the known-SD basis" | NOTE (explained in the text) |
| 3.8 | Pup text versus its own file | Pup 47 and 285: "three non-knockout genotypes" (three classes) | `design_table.txt` Section 5: "two non-knockout genotype classes of a quarter each, plus the remaining quarter classes" | MINOR |
| 3.9 | Pup header versus box | Pup 3: "Version 1.1 ... Date of this text: 2026-12-03" | Pup 253: "Version 1.5, 2026-12-04 (the header still says 1.1 and 2026-12-03 ...)" | NOTE (stated) |
| 3.10 | Interference brief versus its files | Brief 3: "`delta_counts_adv452.py` with its output (the version 1.2 counts ...)"; READ_ME 12 lists three files and no delta output | `files_that_travel/` holds the delta script but no output file for it. I ran the script and reproduced every number. | MINOR |
| 3.11 | Interference brief versus the 1.1 receipt | Brief Table 3 / 143: k = 7 included; k at SD 0.12 is 7; Table 3 = 35, 28, 21 rows | `design_table_adv431.txt`: "planning SD 0.12: smallest k = 8"; "Table 2b ... 20 rows"; Table 1 skips k = 7 | NOTE (announced at brief line 3: "Section 8 governs") |
| 3.12 | Interference 238 | "kept as a separate file beside version 1.1" | Brief is version 1.3 (line 3) and A1-INT is for 1.3 (A1-INT 5) | NOTE |
| 3.13 | Slice Stage 1 | Slice 206: "33 slices and 19 animals is therefore the printed result of two different designs (rows 2 and 4)" | Index 14 uses 33 / 19 for the AMPAR three-arm Stage 1 and 57 / 33 for the rate-rule version. Slice 10.3 Stage 1 is the five-arm graded NMDAR design (65 / 130 / 25). The index is consistent with the box, the brief says so itself. | NOTE |
| 3.14 | Version of the sender's joint plan | A1-INT 178, 223: "plan v1.4 ... the current plan is version 1.5" | Slice 204: "joint resource plan v1.2.1" | NOTE (unclear whether it is one document) |
| 3.15 | "Requested" RNA sections | RNA 5: "Sections 3, 4 (options 1 and 2), 5 and 8 are the requested RNA readout" | Index 11 and RNA 15.2 count 13 constructs and 78 preparations, built from sections 13 to 15, which line 5 omits | MINOR |
| 3.16 | RNA addendum versus RNA brief | Addendum 7: "L is formed once per round (A4)" | Brief 14.1 item 1: "L ... per construct and host" | NOTE (the addendum says it is current for the endogenous gene) |
| 3.17 | "No concentration anywhere" claims | Index 3: "no absolute amount of any vector or compound appears"; RNA 3: "No drug, dose or concentration is specified anywhere" | Slice 3 itself says bath salts and pipette chloride appear as recording conditions; the RNA brief's Tm-model line prints a salt and a primer concentration. | NOTE (no drug dose appears, but the index and RNA claims are wider than the text) |
| 3.18 | READ_ME versus index | READ_ME 26 to 28: "Questions 3 to 5 of the index page refer to the replacement brief" | Index 18: question 3 compares a pup-brief archive; questions 4 and 5 also depend on the replacement addendum. Question 1 (null share) also feeds the replacement row. | NOTE |
| 3.19 | A1-INT numbers versus the brief | A1-INT 85: "Q4 adds 12 rows ... shared by every allele and both products" | Brief 149: 21, 28 and 35 rows include 9, 12 and 15 Q4 rows. The A1-INT column "28 rows (arm + shared Q4)" and its sums are consistent with the brief's 28-row column. | OK (checked; no disagreement) |
| 3.20 | A1-INT Annex versus index | A1-INT 212: "The index page's decision D26 is the decision about this addendum itself." | Index D26 is that decision. | OK (checked) |

## Summary of ratings

- BLOCKING: none found. Every question the partner is asked can be answered from what is in the folder. Every number I could recompute agrees. Disagreements are mostly flagged by the documents themselves.
- MINOR, worth fixing before sending:
  - 3.1 (the "12 kept" arithmetic).
  - 3.2 (D26 has four forms in the index and three in the addendum).
  - 3.3 (D3 sizes versus F1).
  - 3.4 (the stale word "function").
  - 3.5 (index dates).
  - 3.6 (pup reach figures in Sections 8 and 14 are stale; the box and index agree).
  - 3.8 (design_table.txt "two classes").
  - 3.10 (delta script output missing).
  - 3.15 (RNA line 5).
  - The code clashes D1/D2, L1/L2, L, S1, R and G0 versus Gate 0.
  - The unresolved T4, R1 to R3, R1 to R4 and Q2.
- NOTE: all the "held record, receipts, sheet" pointers.
- A one-line key for the three most surprising clashes would remove most of the confusion. The three are index D1/D2 against the interference controls D1/D2; index L1/L2 against the reduction series L1/L2; and index "Class L" against RNA "L".
