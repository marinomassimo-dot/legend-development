# RESULT ADV-455 — independent second read of addendum A1 (ADV-451), SCI window, 2026-12-04

Hypothesis-level research documentation; no treatment guidance, no dose or amount of anything, no individual-level detail, no outside
contact. Window: one fresh SCI window, no delegate, no mandate bound, own worktree `worktree-sci-adv455-20261204`, merged main 96c20b999
(a later main, 1ee58a765, was announced by ADV and not needed). Files of ADV-451 and ADV-452 were read and **not edited**. The held
ADV-407 worktree was not read or cited.

Cost (session_model_census): see the last line of this file.

## 0. Headline (one paragraph)

**A1 can be offered to the operator beside brief v1.2 after repairs; it should not be held.** No BLOCKING defect remains: both repairs of
the delegate's BLOCKING defects close their paths (section 2) and A1 introduces no GO path and no contradiction of ADV-436 or ADV-449
D1 to D5 (section 4). Ten REPAIR items (short clauses or one corrected number) and nine WORDING items remain (plus one open laboratory choice) (section 6); the two that
a laboratory would feel first are: **(R1/R2)** a confirmed in-band shortfall of the added copy with D or U adverse on a *different*
statement has no branch in A7 (108 of 1 920 enumerated combinations fall to the X9 catch-all), and a LOW product that reaches no ratio
becomes X2 by vacuous truth; **(R3)** a sentence added in the repair is false against A1's own table (at SD 0.12, 28 rows and 20 rows both
need k = 7). All numbers of A1 that I recomputed reproduce (section 3). The repaired text was not re-read before; the new text it added
(A6 counts list, A5 "what Step A can show", A7 order) is where R1 to R3 live.

## 1. Check by content, predictions, and the cold read (parts 0 and 1)

Duplicate check by content (2026-12-04; corpus: this worktree at main 96c20b999): `git grep` for "addendum a1", ADV-451, and the three
PMIDs 18273838, 16288044, 11719429 outside the ADV-451 folder: no second read of A1, no earlier read of the HCT116 claim beyond the ADV-451
files and registry rows; ADV-452 RESULT line 65 states A1 is not yet pointed from brief v1.2. The three identifiers were resolved with
PubMed metadata (PMID to DOI; 11719429 has no DOI in the metadata).

Predictions were fixed before opening A1 (`PREDICTIONS_ADV455_FIXED_BEFORE_OPENING_A1.md`). Scored:

| Pred | Said | Observed | Verdict |
|---|---|---|---|
| P1 | 35 percent: at least one gap or overlap in X0 to X9 | 108 of 1 920 combinations have no branch (fall to X9); 2 vacuous X2 | HELD in kind (the gap is in step 3, not where the repair was) |
| P2 | all figures reproduce (60 percent) | all reproduce; one *sentence* about them is wrong (R3) | HELD for figures, a prose claim fails |
| P3 | at least one of the 16-row values changes when k = 7 is added | **none** of the 16-row values changes; the 20-row and 28-row columns change at SD 0.12 (8 to 7) | REFUTED for 16 rows |
| P4 | 647 mod 3 = 2; abstract does not print the frame | 647 = 107 + 89 + 186 + 265, mod 3 = 2; abstract prints no frame; product is a frameshift (section 5) | HELD |
| P5 | HCT116 abstract supports one allele, not a protein; neither finding changes A1 beyond a depth qualifier | the abstract supports one allele and an allele-specific deleted transcript, no protein; **but** two findings change interpretation (nuclear localisation vs "pelleted"; Tyr287) | PARTLY REFUTED |
| P6 | no GO path; at most a wording contradiction | none found beyond wording; the V3b scope question of ADV (C4) is a clause to add | HELD |
| P7 | at least one information gap about construct source or stability window | gaps G1 to G5 of the notes (input of a LOW product, bin rule pending, isoform accession, turnover method, tag disagreement); construct source is given (NM_016373.4) | PARTLY HELD |
| P8 | 0 BLOCKING (70 percent) | 0 BLOCKING | HELD |

**Day one, what I could not do, what I would misread** (one pass, written before any other A1 material was opened):
`COLD_READ_NOTES_DAY_ONE_ADV455.md`. After the later parts, two of its items are withdrawn: M3 (V1 is correctly the brief's V1, whose
text includes the per-allele tag swap; only the redundancy in A7 step 1 remains, WORDING) and M5 (row units: ADV-449 already counts Q4 as
constructs times statements, 35 rows in the brief; 16 + 12 = 28 follows that convention). M4 (the label "A1") and M9 (PMID 37974179
unlisted) are confirmed (W4, R8). Summary of what a receiving laboratory would hit first: it cannot assign wells to ratio bins until the
bin factor is fixed (brief repair pending); it is not told whether to raise the input of a LOW product to reach the 1:1 and 3:1 bins; it
would call "AT WILD-TYPE LEVEL" equality although the label is only a lower bound; it would call a PELLETED product an aggregate although
the one held localisation observation says the products may be nuclear (R7).

## 2. Diff of the repaired A1 against ADDENDUM_AS_SENT, and whether each repair closes its path (part 2)

Own script `worddiff_adv455.py` (subfolder scripts of this folder) (sentence-level, 56 changed regions; raw: `DIFF_AS_SENT_VS_REPAIRED_RAW.txt`). The 56 regions
group into: (a) the two BLOCKING repairs; (b) a relabelling of reading U to F (and S, I), of product states to amount and solubility
labels, and of outcomes X1 to X9; (c) new text (junction paragraph, 11 shared conditions and the 138/230 explanation, "what Step A can
show at k = 3", the 28-row comparison, an explicit ordered procedure, the "excluded" sentence); (d) A8 rewritten per outcome; (e) A11.

* **Repair 1 (A8, exon-7 lead, X5 and X6).** As sent: "X4, X5, X6 (I): skipping would create an interfering product: NO-GO as stated".
  Repaired: NO-GO only for X4 (Q1a, Q1b or Q2 ADVERSE CONFIRMED inside the band, Q4 EQUIVALENT); X5 (only Q3; I or C) and X6
  (aggregate) are "held, with the finding named"; X5 states that competition by any WW-intact product is not specific. **Closes its path.**
  Remaining NO-GO text: A8 row X4 and the A11 NO-GO consequence (a decision about carrying the arm). The enumeration confirms X4 is
  reached only with a CONFIRMED in-band shortfall of Q1a, Q1b or Q2 and Q4 EQUIVALENT (72 combinations, all with that property).
* **Repair 2 (X2, "interference excluded" without EQUIVALENT).** As sent: X2 = LOW with "no ADVERSE CONFIRMED". Repaired: X2 requires
  every row EQUIVALENT at the ratios reached, Q4 EQUIVALENT, V3a and V3b passed, and the wording is "no shortfall of the added copy up to
  R*". **Closes its path** for rows NOT SHOWN and SIGNAL (they go to X9: 137 combinations); **one residual**: when no ratio is reached the
  condition is vacuously true (R2).
* A third change not asked for closes a precedence problem the delegate found: step 3 (a confirmed shortfall) now precedes the V3 check,
  with the sentence that an observed effect does not need V3b. Verified in the enumeration: no combination with a confirmed in-band
  shortfall reaches X7.
* **Residue of the repair** (all WORDING, W1): "ABSENT" survives in A6 (the "Order of work" and the "A product that is ABSENT costs only
  Step A" sentences), "UNSETTLED" in A11 "Inconclusive use", and A7's parenthesis "for its 'excluded' wording, X6" refers to wording that
  X6 no longer has (X6's lines now read "the added copy is not shown to be affected" and "any inert reading before V3b").

**Exclusivity and exhaustiveness of X0 to X9** (own script `enumerate_outcomes_adv455.py` (subfolder scripts of this folder), output
`OUTPUT_ENUMERATION_ADV455.txt`). Conditions enumerated (every combination, impossible ones removed by definition): product read valid
or not; amount label (AT WILD-TYPE LEVEL, LOW, NOT DETECTED, NOT SHOWN); solubility label (PELLETED, SOLUBLE LIKE WILD TYPE, NOT SHOWN);
V3a and V3b both passed or not; confirmed shortfall flags (Q1a, Q1b or Q2 inside the band; Q3 inside the band; above the band only);
Q4 (EQUIVALENT, NOT SHOWN, ADVERSE on the same statement, ADVERSE on another statement); rows when nothing is confirmed (all
EQUIVALENT at four ratios; all EQUIVALENT at the ratios reached, some; none reached; some NOT SHOWN or SIGNAL). 1 920 combinations.

1. **The ordered procedure gives exactly one outcome for every combination except 108**, and for those 108 only the catch-all remains:
   a CONFIRMED in-band shortfall with Q4 ADVERSE on a statement *other than* the product's own shortfall (step 3 sends "D or U ADVERSE on
   the same statement" and "Q4 NOT SHOWN" to X8 and requires "Q4 EQUIVALENT" for X4 and X5). Read literally these fall to step 5, X9
   ("none of the above"), although X8 ("a confirmed shortfall that D or U also shows") is plainly meant. Not a GO path (R1).
2. **The table headers are not mutually exclusive**; only the order separates them (e.g. NOT DETECTED with V3 failed satisfies the header of
   X1 and of X7; LOW and PELLETED satisfies X2 and X6, the order puts X6 first). A1 says this ("exclusive because decided in this order")
   and it holds. 0 combinations where the ordered outcome is absent from the table headers.
3. **Vacuous X2**: LOW, soluble or solubility NOT SHOWN, no ratio reached, Q4 EQUIVALENT, V3 passed → X2 ("no shortfall up to R*") with
   no ratio read (2 combinations) (R2).
4. Combinations that never reach X3: X3 is reached by exactly one combination, the one that needs every condition at once: expected,
   not a defect, but it shows the frequency with which X9 will be reported (137 combinations in the enumeration, a model count and not a
   probability).

## 3. Recomputed figures (part 3; scripts written before `arm_counts_adv451.py` was opened)

Own scripts: `geometry_from_sequence_adv455.py` (subfolder scripts of this folder) (the held GenBank record of NM_016373.4, 2 241 nt; CDS start found by search,
126) and `counts_and_k_grid_adv455.py` (subfolder scripts of this folder) (one-row reach by quadrature of the non-central t; checked first against the brief's own
Tables 1 and 2: 0.902, 0.782, 0.950, 0.928 and the limits 0.132, 0.190, 0.234, 0.271, 0.333, all reproduced; and against brief Table 2b
for 20 rows: 0.70, 0.85, 0.83, 0.36, 0.98, 0.76, 0.71, all reproduced). Outputs `OUTPUT_GEOMETRY_ADV455.txt`, `OUTPUT_COUNTS_AND_K_ADV455.txt`.

| A1 figure | Recomputed | Status |
|---|---|---|
| exon 6 / 7 / 8 = 89 / 186 / 265 nt (sum 540); c.517_1056 is codon 173 position 1 to codon 352 position 3 | same from the sequence; 180 codons | REPRODUCED |
| products 234 and 352 residues; 19.8 and 6.8 kDa at 110 Da per residue | 234; 352; 19.8; 6.8 | REPRODUCED |
| exon 6-8 product = residues 1-172 plus 353-414 | true by translation of the deleted cDNA | REPRODUCED |
| exon 7 product = wild type without residues 203-264 | true; the junction codon (c.604-605 plus c.792) is GTA = Val, synonymous with wild-type codon 202 (GTG); c.606_791del and c.607_792del are **different cDNA but the same protein** | REPRODUCED, and the "junction residue is read from the sequence" can be stated: Val202 (R10) |
| Q230, N232, S260, Y293, K297 deleted by exons 6-8; Q230, N232, S260 by exon 7; Y293, K297 become 231, 235 | residue identities Q230 N232 S260 Y293 K297, P47, G372; Y and K at 231 and 235 of the exon-7 product | REPRODUCED |
| per product 8 conditions; Step A 2, Step B 6; shared 11 = 1+1+2+1+2+1+1+2; stage 1 = 19, stage 2 = 27 per run | same | REPRODUCED |
| 138 (k = 3) and 230 (k = 5) after qualification | 3 x (19 + 27) = 138; 5 x 46 = 230 | REPRODUCED |
| Step A both: +12 / +20 → 150 / 250 | 12; 20 | REPRODUCED |
| Step B one product: +18 / +30 | 18; 30 | REPRODUCED |
| full arm in stage 2: **+48 / +80 → 186 / 310** | 48; 80; 186; 310 | REPRODUCED (138→186, 230→310) |
| own stage: **81 / 135** → 219 / 365; runs 13 / 19 | 27 x 3 = 81; 27 x 5 = 135; 219; 365; 13; 19 | REPRODUCED |
| "in all" 234 / 358 (plan 186 / 278); runs 10 / 14 | qualification 12 x 4 = 48; 186 + 48 = 234; 310 + 48 = 358; 4 + 2k | REPRODUCED |
| rows 16 per product; 28 with Q4; 20 in the brief | 4 x 4; 16 + 3 x 4; 4 x 5 (ADV-449 counts 35 for the brief with Q4) | REPRODUCED (convention of ADV-449) |
| k = 3: SD 0.10 one statement reached with probability about 0.78; AT WILD-TYPE LEVEL needs SD below about 0.13 | 0.782; 0.132 | REPRODUCED |
| **16-row smallest k, grid 3 to 8 including 7**: SD 0.06 / 0.08 / 0.10 / 0.12 / 0.15 → 4 / 4 / 5 / 6 / above 8 | 4 / 4 / 5 / 6 / none (reaches 0.753 at k = 8, SD 0.15); at the printed k: 0.876 (A1 0.88), 0.861 (0.86), 0.803 (0.80) | REPRODUCED |
| 28-row column 4 / 5 / 6 / 7 / above 8; 20-row column 4 / 4 / 5 / 7 / above 8 | 4 / 5 / 6 / 7 / none; 4 / 4 / 5 / 7 / none | REPRODUCED |
| adding k = 7 to the grid | changes only the 20-row and 28-row values at SD 0.12 (8 → 7); **no 16-row value changes** | consistent with ADV-449 D5 |
| "[28 rows] needs one more run than the brief's column at spreads of 0.08, 0.10 and 0.12" | true at 0.08 (5 vs 4) and 0.10 (6 vs 5); **at 0.12 both need 7** | **NOT REPRODUCED (R3)** |

Depth: sequence arithmetic and quadrature are exact for the stated convention (independence of rows; M = 0.80; one-sided 95 percent t);
the pellet row (a difference of shares) is approximated by the same one-row reach, as in the brief, which says rows from the same wells
are positively correlated and the true reach is higher.

## 4. Consistency with ADV-436 and ADV-449 D1 to D5 (part 4), and the V3b question from ADV (C4)

| Rule | A1 | Verdict |
|---|---|---|
| ADV-436: no GO without V3a and V3b | A1 has no programme GO. Every no-effect line (X2, X3, X6, and the A8 lines for them) requires V3a and V3b; X7 is the outcome without them; the "GO" word is used only as "the brief calls such a line a GO" and for the operator's "GO action (carry the arm)" of A11 | CONSISTENT; the double use of "GO" is W5 |
| ADV-436: engagement is WW1 partner engagement per total tag A only | Q3 is defined that way; "tested for the WW1 readout only" is repeated; the exon-7 column of A8 now carries the scope | CONSISTENT |
| D1 (a GO to R* through O4/O8 without V3b) | the above-the-band shortfall goes to X9, not to a qualified line; X2 (the O8-like R* line) requires V3a, V3b and EQUIVALENT | CLOSED in A1 |
| D2 (V3a failure must not void a CONFIRMED shortfall; Tier-1-only configuration) | step 1 (X0) omits V3a and V3b; step 3 precedes the V3 test. A1 does not describe a configuration without a qualified Tier-2 readout (Q3 rows then absent) | CONSISTENT for the shortfall; the Tier-1-only configuration is missing from A1 (R4) |
| D3 ("function" headline; domain scope) | WW1 engagement, allele scope sentence, no SDR claim | CONSISTENT |
| D4 (bin factor 1.5 overlaps) | deferred to the brief; stated as a limit | OPEN, not A1's to close (G2) |
| D5 (k = 7 skipped) | grid includes 7 | CLOSED |
| Brief V4 (V0 residual engagement; "a GO may rest on the additive reading only") | A1 says both readings are reported; both products keep WW1 so V4 will fail by design; **X3 and the A8 no-effect lines do not say which reading governs Q3** | **R6** |
| Brief V3a (L1, L2 and **PC for Q2**) | A1's V3a definition names only the reduction series | **R5** |

**ADV question (C4): is V3b read as met on Tier 1 anywhere in A1; which places need the clause.** A1 never says Tier 1 or Tier 2 for V3b:
its definition is "a candidate interference control reads ADVERSE **on that readout**" (A1 terms, line 17), and every later use is
global ("V3a or V3b not passed → X7", A7 step 4) or "for the readout it rests on" (the sentence after step 5). The brief 1.1 rule that
ADV's ruling replaces ("on that domain's Tier-2 signal **or on Tier 1**") is not copied into A1, but a laboratory following the brief
beside A1 could pass V3b on Tier 1 and then be told by A1 (X3, A8) that the Q3 engagement row supports a no-effect line. Brief v1.2 has
a per-domain GO gate and reads V3b on Tier 1 only in a Tier-1-only configuration. The places that need the same clause (each a place
where a no-effect or "stable, inert" reading rests on V3b), by section and line of the repaired A1 file:

1. A1 terms, V3b definition (line 17): add "for Q3, on the Q3 signal itself (WW1 partner engagement per total tag A), never on Tier 1".
2. A3, reading S row (line 51), "V3a and V3b passed".
3. A7 step 4, first sentence (line 123), "If V3a or V3b is not passed → X7": make it per row group (Tier-1 rows: V3b on Tier 1; Q3: V3b on the
   Q3 signal), and say what a failure on the Q3 group only gives (the Tier-1 no-effect lines remain; Q3 is NOT SHOWN for no-effect lines).
   Without this, a failed Tier-2 V3b either voids the Tier-1 no-effect lines (X7, over-strict) or is ignored (the C4 breach).
4. The sentence after step 5 (line 126), "for the readout it rests on": define "readout" as the row group.
5. A7 table rows X2 (line 132), X3 (line 133), X6 (line 136) and X7 (line 137); the X3 "would show" text includes the Q3 engagement.
6. A8 rows that carry a no-effect line: X2 (OTH-IF column, "no shortfall of the added copy to R*"), X3 ("not shown to affect the added copy,
   tested for amount, solubility and WW1 partner engagement only"), X6 ("the added copy not shown affected to R*"), and the exon-7 column of
   X3.
7. A11, Minimum useful result and Inconclusive use (lines 184, 187), "V3a and V3b".
8. A9 does not say it: add one line that Tier-1 only no-effect lines are possible without a qualified Tier-2 readout and never a GO.
Not needing the clause: X4, X5, X8 (observed effects), X1 (not detected), X0, X9.

## 5. The two window findings and the sources (part 5; depth stated)

According to PubMed (metadata and abstracts; none opened at full text in this window):

| Claim | Check | Depth | Changes a sentence of A1? |
|---|---|---|---|
| 16288044 (Mahajan 2005, [doi](https://doi.org/10.1158/0008-5472.CAN-05-1127)): "WwoxΔ5-8" is out of frame | exons 5 to 8 = 107 + 89 + 186 + 265 = **647 nt, 647 mod 3 = 2**, from the held NM_016373.4 record; the skip of c.410_1056 gives a **311-residue product that shares residues 1 to 136 with wild type and then reads a different frame to a stop**; the abstract prints no length or frame and says only "splice variant WwoxΔ5-8 ... not phosphorylated by Ack1 ... failed to undergo polyubiquitination and degradation" | frame: ARITHMETIC from the sequence under the assumption that the paper's Δ5-8 is the contiguous skip of exons 5 to 8 (the paper's own construct was not read); stability statement: ABSTRACT | The sentence "its stability claim does not transfer" stays true for the *result*; the abstract also says Tyr287 is the main Ack1 site and Tyr287 lies in exon 8 (c.859-861): **deleted by the exons 6-8 product, retained by the exon-7 product**, so the *mechanism* bears on the two products differently if Ack1 activity exists in the host (unknown). One clause (R9) |
| 18273838 (Alsop 2008, [doi](https://doi.org/10.1002/gcc.20548)): HCT116 carries one exon 6-8 deleted allele, expressed allele-specifically | the abstract: homozygous deletions of 25 and 50 kb arise from a complex set of heterozygous deletions; "one of the heterozygous deletions has removed exons 6-8 of one allele of WWOX"; a third copy of the distal region in an unbalanced translocation; "allele-specific expression of a deleted transcript"; no protein is mentioned | ABSTRACT | A2 row and A9 item 6 are **supported**. A9 item 6 should add that the remaining alleles carry other deletions and a third distal copy, and that whether any allele makes full-length protein is not stated: a band read with an N-terminal reagent in HCT116 cannot be attributed to one allele without size resolution (W6) |
| 11719429 (Bednarek 2001, no DOI in the metadata): localisation of the product | the abstract: aberrant transcripts with deletions of exons 5-8 **or** 6-8; "proteins encoded by such aberrant transcripts display an abnormal nuclear localization in contrast to the wild-type WWOX protein that localizes to the Golgi system"; the MeSH terms (green fluorescent proteins, recombinant fusion proteins, confocal microscopy, transfection) indicate a tagged-fusion localisation study | ABSTRACT (and MeSH, not text) | A2 and A4 are accurate as far as they go. Two additions: (i) the abstract does not separate the in-frame exons 6-8 product from the out-of-frame exons 5-8 product, so the localisation cannot be attributed to the in-frame product (W7); (ii) a nuclear product sits in the **pellet** of a mild lysis and spin: **PELLETED may mean nuclear, not aggregated**; A3 and X6 say "aggregate" (R7) |
| 37974179 (Dong 2023, [doi](https://doi.org/10.1186/s12920-023-01731-4)), in A2's query list but in no A2 row and not in A12 | the abstract describes a published proband with a compound heterozygous genotype including a maternal exons 6-8 genomic deletion (13 261 bp, breakpoints by gap PCR and Sanger); transcript and protein are not described | ABSTRACT | A2 should list it as the patient-level report of the exons 6-8 deletion, with "no transcript or protein measured in the abstract" (R8); A0's first sentence is then supported by a cited case, not only by exon-level tables |

Counts quoted in A0 and A2 (7 of 7; 16 of 17) were not recomputed: they are ADV-447 outputs (HELD-ANALYSIS); the exon map of ADV-447
(exons c.517-605, 606-791, 792-1056) agrees with my sequence arithmetic.

## 6. Defects, classified, with repairs as a dated list (part 6)

No defect is BLOCKING. Repairs are for the ADV-451 owner (or the ADV host's next A1 version); **I did not edit any ADV-451 file.**

| Id | Class | Where (repaired A1) | Defect | Repair (dated 2026-12-04) |
|---|---|---|---|---|
| R1 | REPAIR | A7 step 3 | confirmed in-band shortfall with D or U ADVERSE on another statement has no branch; falls to X9 (108 of 1 920 combinations) | replace "on the same statement" by "on any statement" |
| R2 | REPAIR | A7 step 4, X2 | LOW and no ratio reached → X2 by vacuous truth | add "at least one ratio reached; otherwise X9" |
| R3 | REPAIR | A6 "What the arm does to k" | "one more run ... at spreads of 0.08, 0.10 and 0.12" is false at 0.12 (7 and 7) | say "at 0.08 and 0.10" |
| R4 | REPAIR | V3b scope: places 1 to 8 of section 4 | V3b "on that readout" undefined; global X7 rule; no Tier-1-only configuration | the C4 clause at each place; define the Tier-1-only case (never a GO) |
| R5 | REPAIR | A1 terms, V3a | V3a omits the PC sensitivity of Q2 that the brief requires | copy "PC raises pellet share by at least 0.10" into V3a |
| R6 | REPAIR | A5 end, X3, A8 | V4 additive reading not tied to Q3 equivalence although both products keep WW1 | state that Q3 EQUIVALENT in X3 and in the A8 lines is read on the additive expectation when V0 reads above N |
| R7 | REPAIR | A3, A5 solubility label, X6 | PELLETED called an aggregate; the one held localisation observation is nuclear | add "PELLETED may be nuclear or chromatin-associated; report where the product sits (fractionation by compartment, or a lysis that releases nuclei) before X6 is read as an aggregate" |
| R8 | REPAIR | A2 table, A12 | PMID 37974179 in the query line but not tabled or listed; PMID 11896615 tabled but not in the query line | add the row and the S-number; reconcile the eight-record list |
| R9 | REPAIR | A2 row on 16288044 | "does not transfer" too strong for the mechanism (Tyr287 in exon 8) | add one clause (section 5) |
| R10 | REPAIR (positive) | A4 junction paragraph | the junction residue can be stated from the held record | write "junction codon GTA (Val, synonymous with wild-type GTG); the product equals p.Pro203_Arg264del; c.606_791 and c.607_792 are different cDNA, same protein" and keep AV2 as the check |
| W1 | WORDING | A6 (twice), A7 parenthesis, A11 | stale labels ABSENT, UNSETTLED, "X6 excluded wording" | rename to NOT DETECTED, X9 / NOT SHOWN, "no-effect line" |
| W2 | WORDING | A5 Tier 0 | "AT WILD-TYPE LEVEL" is a lower bound only (3 times wild type gets the label) | rename "NOT BELOW WILD-TYPE LEVEL" or add an upper reading |
| W3 | WORDING | A4 vs A7 step 1 | "statements it governs UNRESOLVED" vs "X0 no reading" for the whole product | say X0 applies to the product, per product |
| W4 | WORDING | whole text | label collisions: "A1" (addendum, section, census reagent rows), R and R*, N, V0 vs V rows, "GO action" | one sentence of warning or rename the census rows "E-A1..." |
| W5 | WORDING | A1 terms, A11 | two senses of GO (programme line; operator carries the arm) | rename the A11 line "carry the arm" |
| W6 | WORDING | A9 item 6 | HCT116: remaining alleles and third distal copy not mentioned | add the sentence of section 5 |
| W7 | WORDING | A2 Bednarek row | the in-frame and out-of-frame products are not separated in the abstract | add the sentence |
| W8 | WORDING | A7 final prior | "F more likely than S or I" has no stated basis, beside a held observation that the products exist as tagged fusions in transfected cells (abstract/MeSH depth) | state the basis (loss of the catalytic region of an SDR domain) or drop it |
| W9 | WORDING | A1 terms V1; A7 step 1 | V1 already includes the per-allele tag swap; "V1 and the tag-swap rule" is redundant (and v1.2 splits V1 into (a) and (b): A1 must be re-pointed when offered with 1.2 or 1.3) | one clause |
| W10 | WORDING | A0 | "7 of 7; 16 of 17" are HELD-ANALYSIS counts, correctly tagged; "read at abstract level" for primary papers repeated: fine | none |
| W11 | LEFT-TO-LAB | A4, A5 | turnover method, tag end, M, antibody choice, input of a LOW product (G1) | state in one line whether a LOW product's input may be raised |

(W10 and W11 are not defects; W11 names the open choice a laboratory will ask about first.)

## 7. Validation rule (research decisions only)

| Element | Statement |
|---|---|
| **Decision named** | Whether addendum A1 is offered to the operator as a ready draft beside brief v1.2 (or v1.3), after repairs, or held. |
| **Minimum useful result** | A reader who did not write A1: cold read, diff against the as-sent text, enumeration of every condition combination, own recomputation of the counts and the k table, check against ADV-436 and ADV-449, and the three window findings checked at abstract depth plus sequence arithmetic. Done (sections 1 to 5). |
| **GO action** | Apply R1 to R10 (a short list; R4 waits for ADV's C4 clause in v1.3), re-point A1 at the version of the brief that is offered, offer the pair together as ADV-452's note requires; a diff-only check of the changed lines is enough. |
| **NO-GO consequence** | If R4 cannot be settled (the clause is not accepted for the exon-deleted arm), A1 is held back: without it a laboratory could read a Q3 no-effect line from a Tier-1 depressor. All other repairs are local. |
| **Inconclusive use** | If the author disputes R1 or R2 (the enumeration's reading of "on the same statement" or "ratios reached"), the sentence is amended to say what is meant; no result of this read depends on the dispute. |
| **What it does not decide** | Whether to run the interference brief or the arm; any property of the deleted proteins (no experiment exists); the content of brief v1.2 (ADV-452's own read). |

## 8. Files

`PREDICTIONS_ADV455_FIXED_BEFORE_OPENING_A1.md`, `COLD_READ_NOTES_DAY_ONE_ADV455.md`, `DIFF_AS_SENT_VS_REPAIRED_RAW.txt`,
`OUTPUT_ENUMERATION_ADV455.txt`, `OUTPUT_GEOMETRY_ADV455.txt`, `OUTPUT_COUNTS_AND_K_ADV455.txt`, `scripts/` (four own scripts).
The delegate report of ADV-451 (`COLD_READ_REPORT.md`) was opened only after my day-one notes and my enumeration were written; its
defect list was not used to build this one (its D12, the c.606 versus c.607 question, is closed by R10).

Sources: PubMed metadata for PMIDs 16288044, 18273838, 11719429, 37974179 (2026-12-04); DOIs as linked above.

Cost (session_model_census --json, own project folder, at the time of landing): 44 turns, model claude-sonnet-5-5 only, effort high, peak context 204 606, cache read 4 743 691, output 78 976 tokens; no delegate. No receipts and no cards were added (no repurposing_view check owed).
