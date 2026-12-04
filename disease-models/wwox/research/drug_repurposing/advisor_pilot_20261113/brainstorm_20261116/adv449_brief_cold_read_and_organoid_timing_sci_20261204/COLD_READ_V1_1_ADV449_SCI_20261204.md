# ADV-449 part A: cold read of the interference-test brief v1.1 (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, concentration or amount of any drug, vector or plasmid. Line numbers `Ln` are the file lines of `adv431_dominant_negative_brief_sci_20261204/COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md` as on main dc0dcbd07 (sha256 995515de6e0a2a00...1a76a). The author's files were not edited.

**Order of work (as the assignment asks).** (1) Predictions fixed first (`PREDICTIONS_ADV449_FIXED_BEFORE_THE_READ.md`). (2) The brief read cold, in one pass, with nothing else open. (3) Every count re-derived by my own script (`receipts/rederive_counts_adv449.py`, written from the brief text alone) **before** the author's `design_table_adv431.txt` was opened. (4) Only then ADV-436 RESULT (for the wording check) and the author's receipt.

## 1. What I would do on day one, what I could not do, what I would misread

**Day one, in order.** Read sections 1 and 2; write down M = 0.80 and the four nominal ratios; list the 16 constructs of section 8; draft the titration of the wild-type input (five levels, three harvest times) and the qualification run (12 conditions per run, four runs); check the host for absence of the protein with two antibodies of different epitope (section 4); build the dual-tag calibrator first because every gel needs it.

**What I could not do for want of information (each would be my first e-mail).**
1. **Name the construct.** The variants are given as c. and p. changes (P47T c.139C>A, G372R c.1114G>C, Q230P c.689A>C; codon arithmetic is internally consistent: codon 47 spans c.139-141, codon 372 c.1114-1116, codon 230 c.688-690, each change in the right base) but **no reference transcript or protein accession and no isoform is named**. The "order sheet" (L3, L194) is a five-item list with nothing filled, "without it no work starts"; the brief does not say it is still to be filled by the programme. LEFT-TO-PROGRAMME (WORDING).
2. **Choose the functional readout.** Section 5.2 states acceptance criteria and leaves both domains to the laboratory; the only held reporter reads WW1 and no SDR readout exists (L93). A laboratory cannot start Tier 2 until it has proposed one, and V1/V3 cannot pass without it (see D2 below).
3. **Decide whether Tier 2 is optional.** If neither domain gets a qualifiable readout, V1 (L125) and V3a (L127) cannot be met and section 9 step 1 sends the allele to O6; the brief never says that a Tier-1-only study is a legitimate configuration.
4. **Count the qualification conditions.** "P (every candidate, one after another)" is counted once in 12 per run (L75, L77) while section 8 says one to three candidates (L149).
5. **Place a well in a ratio bin** where the factor-1.5 rule gives two bins (D4).
6. Time units: "hours to days" (L184) is the only statement of time; H1 and H2 are defined relative to a titration (LEFT-TO-LAB, fine).

**What I would misread.**
- **EQUIVALENT** reads as two-sided equivalence; it is a one-sided lower-bound (non-inferiority) test, so a wild-type signal *above* R is also EQUIVALENT (L23).
- **ADVERSE** and **SIGNAL** are safety words (adverse event, signal detection); here they label a shortfall or a pellet rise (L24, L26).
- **Letter collisions.** N is the null-floor condition, the "inert" explanation (L52) and the origin tag [N] (L29); R is the reference arm and R\* the highest ratio (L159); D is the catalytic-dead construct and D1/D2 its two conditions; P is a condition and a prefix of P47T; C is the competition explanation.
- **"Table 4"** (L147) with no Table 3 in the brief (the receipt's Table 3 is the condition count, which the brief prints in section 4).
- **"Per-molecule function"** (L19, L116): the denominator is "the amount of wild-type species in the same well" without saying which fraction. ADV-436 fixes it as total tag A.

## 2. Count re-derivation (part b), by my own script, before opening the author's receipts

All outputs in `receipts/rederive_counts_adv449.output.txt` (scipy absent: chi-square and t by quadrature and bisection, Table 4 factors checked exactly).

| Printed in the brief | My re-derivation | Verdict |
|---|---|---|
| Conditions: shared 11, per allele 8, qualification 12 per run, 48 in all | 11, 8, 12, 48 | REPRODUCED (with P counted once) |
| One allele 19; three alleles 35; second stage (two alleles) 27 | 19; 35; 27 | REPRODUCED |
| Staged plan at k = 3: 57 + 81 = 138; at k = 5: 95 + 135 = 230 | 57 + 81 = 138; 95 + 135 = 230 (k = 4: 76 + 108 = 184, not printed) | REPRODUCED |
| 20 rows per allele (4 ratios x Q1a, Q1b, Q2, Q3 WW1, Q3 SDR) | 20 (16 if one Q3 domain) | REPRODUCED; 16 when only one domain exists |
| Table 1: SD limits 0.132 / 0.190 / 0.234 / 0.271 / 0.333; M = 0.67, k = 3: 0.238 | same | REPRODUCED |
| Table 2: k=3 SD 0.08 0.902/0.758/0.515; k=3 SD 0.10 0.782/0.612/0.393; k=4 SD 0.10 0.950/0.826/0.565; k=6 SD 0.15 0.928/0.776/0.506 | same, all 12 cells | REPRODUCED |
| Table 2b: SD 0.06 -> k = 4 (k=3: 0.70); 0.08 -> 4 (0.85); 0.10 -> 5 (0.83; k=4: 0.36); 0.15 -> above 8 (k=8: 0.71) | same | REPRODUCED |
| Table 2b: **SD 0.12 -> k = 8 (0.98; k=6: 0.76)** | k=5 0.41, k=6 0.76, **k=7 0.92**, k=8 0.98 -> smallest k = **7** | **DIFFERENT NUMBER** (D5) |
| Table 4: 2.117 / 1.728 / 1.461 | 2.117 / 1.728 / 1.461 | REPRODUCED |
| Example: measured SD 0.07 from four runs -> planning 0.12 -> **k = 8** | planning 0.121 -> **k = 7** (k=6: 0.74, k=7: 0.91) | **DIFFERENT NUMBER** (D5) |
| Example: measured 0.05 -> planning 0.086 -> "k = 4 or 5" | k=4: 0.71 (< 0.80), k=5: 0.97 -> **k = 5** | DIFFERENT NUMBER (D5, imprecise) |

The author's receipt (opened afterwards) shows the cause: its grid is k = 3, 4, 5, 6, 8, so "smallest k" skipped 7 (`design_table_adv431.txt`, last block, "planning SD 0.12: smallest k = 8"). The rule of L122 allows k from 3 to 8. No arithmetic slip; a grid hole. Everything else in the author's output equals mine to the printed digit.

**One basis point on Table 2b.** The product runs over 20 rows, but O1 also needs Q4 EQUIVALENT (D1, D2, U on Q1a, Q1b, Q2 and two Q3 domains = 15 more rows; L117, L159). With 35 rows the smallest k at SD 0.08 / 0.10 / 0.12 is 5 / 6 / 7 (not 4 / 5 / 7); the product at k = 5, SD 0.10 is 0.72, not 0.83. The brief calls Table 2b "the quantity a GO needs" (L145); it is the quantity the 20 Q1 to Q3 rows need.

## 3. Wording check against ADV-436 and against the open register question (part c)

**ADV-436 (RESULT item 3).** GO only on partner engagement of the tagged wild-type copy per total tag A (WW1), only for P47T and the WW1-access question of G372R, only after qualification (reduction series, dead control, depressor V3b); Q230P Tier 1 only; the SDR/kinase readout not qualifiable today; until qualification passes the brief is NO-GO-capable only; say "equivalence of partner engagement", never "function intact".

| Sentence (line) | What it says | Against ADV-436 |
|---|---|---|
| L127 V3b: "required for any GO on that domain"; O7 (L159, L169): GO unavailable | the gate exists | CONSISTENT |
| **L158 (O4), L159 (O8 with R\*), L177, L234 ("O4 or O8 with R\*: a qualified GO to R\*")** | O4 is reached from step 3 and O8 from step 4 with **no V3b condition**; both give a GO to R\* | **CONTRADICTS L127 and ADV-436**: a GO on a no-signal reading without a demonstrated depressor (D1) |
| L156 step 1: V3a failed -> O6 "stop" | V3a failure voids the allele | stricter than ADV-436 (a CONFIRMED shortfall on Tier 1 would be discarded, not NO-GO-capable); also contradicts L127 "V3a required for any GO" (it is required for the whole result, not for GO) (D2) |
| L1, L7 ("does each wild-type molecule still do its job"), L19, L116, L165, L233 | "function", "per-molecule function", "loss of function" | OVERCLAIM against ADV-436: the readable Tier 2 is WW1 partner engagement per total tag A; L97 gives the "tested for the WW1 readout only" caveat but the headline and Q3 label do not (D3) |
| L163 O1 "for the readout domain tested", L234 | GO scoped by domain | PARTLY: not scoped by allele (no sentence says Q230P is Tier 1 only, none that G372R's GO covers WW1 access only) (D3) |
| L97, L126 | WW1-only caveat; V2/O9 for undetectable variant | CONSISTENT |

**Register: invitation to assess versus request to run.** The brief takes the **run** register in every operative sentence and has **no** sentence that takes the assess register (nothing asks the reader to criticise, price or decline the design). Sentences that take one register:

| Register | Lines and wording |
|---|---|
| RUN (commissioning) | L3 "executing laboratory"; L9 "What the document does not ask the laboratory to do"; L28 "the group that wrote this brief **and funds the work**"; L83 "k ... fixed once before each stage's first variant well"; L122 "the funder acknowledges it in writing"; L129 V5 lock before codes are broken; L177 "the funder's judgement"; L192 "What the laboratory returns ... a list of departures from this document"; L194 "**Without it no work starts**"; L196-L200 section 12 ("stated by the laboratory before the first variant well"; "Preparation steps before the first run"); L233 minimum useful result as a deliverable list; section 11 title "what the funder supplies" |
| ASSESS | none |
| NEUTRAL (works in both) | L3 "A design brief: no experiment has been run"; L7 purpose paragraph; L35 and L218 absence statements; sections 3, 5, 6, 9 content; L231-L237 validation rule |

Consequence for the operator's open question: an invitation register needs a new opening paragraph and a rewrite of about nine RUN sentences (L3 "executing", L9, L28 "funds the work", L122, L177, L192, L194, section 11 title, L200); a run register needs a statement of who funds, when and under what terms, which the brief implies ("funds the work", "acknowledges in writing") without any basis the operator has given. **"Funds the work" and "the funder acknowledges it in writing" are commitments in the operator's name; they are BLOCKING for sending in either register and not blocking for offering the draft to the operator.**

## 4. Defects, classified (part d)

BLOCKING = a reader following the text reaches a wrong decision on the brief's headline question. WORDING = a reader is misled or has to guess but the decision logic holds. LEFT-TO-LAB = the brief rightly leaves it to the executing laboratory.

| Id | Class | Defect | Lines | Repair (author's file, not edited here) |
|---|---|---|---|---|
| **D1** | **BLOCKING** | A qualified GO to R\* is reachable through O4 and O8 without V3b (the interference positive control), contradicting V3b and ADV-436 | L127, L158-L159, L177, L234 | add "and V3a and V3b passed" to the O4 and O8 paths (otherwise the result is O7); one clause in step 3 and step 4, then L177 and L234 follow |
| D2 | WORDING | V3a failure -> O6 voids a CONFIRMED Tier-1 shortfall; "V3a required for any GO" vs "stop" disagree; a Tier-1-only configuration (no Tier-2 readout) is not described, yet V1 requires Tier-2 criteria | L125, L127, L156 | say which outcome survives: V3a/V3b failure blocks GO only; add a Tier-1-only configuration (outcomes O2, O5-O9 only, never GO) |
| D3 | WORDING | "function" headline and Q3 label; no denominator named; no allele scope (Q230P Tier 1 only; G372R GO limited to WW1 access) | L1, L7, L19, L116, L165, L233, L163 | name Tier 2 "WW1 partner engagement per total tag A" unless an SDR readout is qualified; add one allele-scope sentence in section 9 |
| D4 | WORDING | factor-1.5 bin rule makes the 1:2 and 1:1 bins overlap (variant:wild type 0.667 to 0.750) | L16 | any factor below 1.41 (for example 1.4) or "nearest nominal ratio on the log scale" |
| D5 | WORDING (printed count) | k = 7 skipped: "SD 0.12 -> k = 8", example "0.07 -> 0.12 -> k = 8", "0.05 -> 0.086 -> k = 4 or 5" | L145, L147, receipt last block | k = 7 (0.92), k = 7, k = 5; receipt grid add 7 |
| D6 | WORDING | Table 2b described as "the quantity a GO needs" omits the 15 Q4 rows; 20 rows become 16 if only one Q3 domain exists | L145, L149 | state "20 of 35 rows" or compute 35 (k at SD 0.08/0.10/0.12: 5/6/7) |
| D7 | WORDING | qualification count "12 per run, 48 in all" holds only for one candidate; one to three give 12 to 14 and 48 to 56 | L75, L77, L149 | say "12 with one candidate; add one per further candidate" |
| D8 | WORDING | Models line says natural-log scale for all statements; Q2 is a difference of shares (linear); labels speak of a geometric mean of ratios | L22-L24, L120 | state Q2 is on the linear scale |
| D9 | WORDING | label words EQUIVALENT (one-sided), ADVERSE, SIGNAL; letter collisions N, R/R\*, D, P, C | L23-L26, L52, L29, L159 | rename (NOT LOWER, SHORTFALL, CANDIDATE) or add one sentence of warning; rename the origin tag [N] |
| D10 | WORDING | "Table 4" with no Table 3; "order sheet" described as a travelling file but is a five-item list; no reference transcript or isoform | L3, L147, L194 | renumber; name the reference sequences in the order sheet |
| D11 | WORDING (register) | RUN register throughout; "funds the work" and "funder acknowledges in writing" commit the operator | list in section 3 | the nine rewrites above after the operator chooses |
| D12 | LEFT-TO-LAB | tag type and end, host choice, transient or stable expression, expression-level matching, lysis and fractionation, antibodies, readout candidates, PC treatment, thresholds (V6), instrument and wells, time units | section 12 | none |

Checked and found sound (so the next reader need not): the codon arithmetic of the three alleles; the ratio derivation (0.4 to 7 times gives about 1:7 to 2.5:1; 0.47 to 14.3 gives about 1:14 to 2:1); the section references (5.1, 5.2, 5.3, 6, 8, 9, 10 item 9, 11, 12, 14); the exclusivity of EQUIVALENT and ADVERSE at one ratio; the PubMed metadata of the cited PMIDs 42397075, 12514174, 16219768, 19484134, 18371080, 24008736 and 14526170 (DOIs, PMC ids, first authors and years match; the Chang 2003 abstract says the dominant-negative "bound p53 but could not interact with JNK1" in yeast two-hybrid, the Lo 2008 abstract says "potent inhibitor of Tyr33 phosphorylation", the Ludes-Meyers 2003 abstract says "possibly functioning as dominant negative inhibitors"); no dose, concentration, titre or schedule is printed (the 0.4 to 7 and 0.47 to 14.3 are protein-level ratios in the source, not amounts given).

## 5. Limits

One reader (me), one pass; the PubMed check is metadata and abstracts only; I did not open the sources S1 to S10 other than PubMed abstracts and the Fig 6 text of part B; the 35-row figure assumes independence as Table 2b does; the register analysis reads the text and does not know the operator's answer. The corrected brief has **not** been re-read by anyone.
