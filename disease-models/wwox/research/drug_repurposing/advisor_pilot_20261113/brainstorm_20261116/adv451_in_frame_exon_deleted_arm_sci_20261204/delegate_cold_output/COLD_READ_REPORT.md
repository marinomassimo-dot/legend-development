# Cold read of Addendum A1 (ADV-451), one reader, one pass

Scope: only `delegate_cold_input/ADDENDUM_AS_SENT.md` was read. The brief it amends (v1.1), the script `arm_counts_adv451.py`, the "repaired text" (1.2), the programme records tagged [H:...] and the census were not available. Anything that rests on them is "not checkable".

## 1. Day one

1. Read A0, A3 and A5 to A7 before anything else, then write down the two products as I understand them: 234 residues for exons 6-8 deleted, 352 residues for exon 7 deleted.
2. Ask for the brief (v1.1) and the order sheet (reference transcript and isoform). The addendum cannot be run without either. I would also ask for the "repaired text" that the bin rule points to.
3. Order the four product constructs (two products, tag B and tag A each) and sequence across the junction. Record the junction residue.
4. Choose the tag end (C-terminal preferred) and run the tag controls. Check that the N-terminal antibody and the tag read the same band on tagged wild type, and that neither reads the null floor N (AV1).
5. Choose the N-terminal-region antibody from the three named candidates and test it on R and N. Reject the exons 1-7 reagent and the phospho-Y33 reagents for amount.
6. Run Step A (V0 and V0-swap) beside R and the full-length lane, on one gel. Read size, total amount and pellet share by the calibrator.
7. Write M, k and the analysis lock before the first variant well. Decide whether to propose a wider M (not below 0.67).

## 2. What I could not do for want of information (questions I would e-mail first)

1. "A ratio is *reached* when wells fall in its bin by the brief's bin rule as the repaired text states it." I do not have the bin rule. The text it points to is a version not yet issued.
2. "Step B ... is added to the brief's second variant stage". I do not know what the stages contain, what the "qualification" is, or what R2, L1, L2, TC1, TC2, P, PC, MIX, H2 and "the other 11 shared conditions" are. Option 2 says "(shared 11 repeated)" and nothing lists the 11.
3. Which human cell line is the host, and how WWOX-null is it? "the brief's host" is the only description.
4. "the amount of each product ... at two or more times after new protein synthesis is stopped by a method and times the laboratory chooses". This is rightly the lab's choice, but I need to know what "shown to work on wild type" must demonstrate.
5. p is defined from "V0 and V0-swap ... both in molar units". Is p one number per product, or one per tag? What is done if the two tags disagree? "PRODUCT NOT DETECTED: signal not above N in any run on both tags" can be read as "in no run" or as "in at least one run".
6. Tier 0 sets the product against R, with the same wild-type input. What is "the same input" when the product is alone (V0) and R holds wild type plus empty vector? What total input?
7. "Q4 ... D1, D2 and U on the same four statements". At which ratios, and with how many wells? The text says D at "two ratios" but not which.
8. "R\*" is cited as "the brief's wording" and is never defined here.
9. "Smallest k with a product of one-row reaches of at least 0.80". How is a one-row reach computed (which test, what alpha, which df)? Without the script I cannot reproduce the table.
10. "the fused codon is read from the cDNA, not assumed". Does the deletion create a fused codon? From the printed ranges (see §4) the 6-8 deletion appears codon-aligned and the exon 7 range is not obviously so. Tell me which reference transcript and numbering are meant.
11. "Whether it is offered as an invitation to assess or as a request to run is an open question". I do not know whether I am being asked to run this or to comment on it.
12. For the A8 decisions, what is "the exon-7 skipping lead" and what counts as "a test at the ratios a partial skip would give"? Both are not defined in this text.

## 3. What I would misread

- **"U"** is used for three things: the reading "U, unstable or insoluble product" (A3, "Favours U" in X1 and X2), the unrelated load protein U ("D, U also EQUIVALENT"; "D or U ADVERSE" in X8), and in X8 "U: the arms are UNRESOLVED". On a first pass I took "U" in the S row as the unstable reading.
- **"A4 or A5"** in X6 ("STABLE, PELLETED, with or without A4 or A5"). Sections A4 and A5 exist, so I read it as sections. It probably means outcomes X4 or X5.
- **"STABLE, PELLETED"** and "**STABLE**" generally. A pelleted product is labelled stable. In A3 a product that "sits in the pellet" is reading U (unstable or insoluble), yet in X6 it "favours I through trapping". The same observation is placed under two readings.
- **"V0" and "V0-swap"** look like validity conditions (V1 to V7). They are conditions (wells). "V4: V0 and V0-swap are read on the same Tier-2 readout" mixes the two senses.
- **"Q4"** is a specificity statement, but the text also writes "Q1a, Q1b, Q3, Q2" for the four rows it applies to. I first read Q4 as a fifth readout.
- **"neither product is a carrier of either missense allele"** next to "both are kept by both products". "Kept" refers to the residue position, not the variant. A quick reader may think P47T and G372R are retained.
- **"GO"** in A1 ("required for any GO") is a programme GO on a no-effect reading. "GO action" in A11 is the operator carrying the arm. These are different things under one word.
- **"ADVERSE"** for D/U (X8) is not the same as "ADVERSE CONFIRMED" (X4, X5). X8 does not say which is meant.
- **"0.80"** appears as M for the added wild type and, in Tier 0, for "product at wild-type level". The text says these are different quantities ("no biological justification of 0.80 for a product's abundance is held"), so a reader may think "at wild-type level" means 80 percent or more.
- **"Nobody has measured the protein that such an allele would make"** (A0, bold) reads as absolute. A2 says "Not 'never'".
- **"R" and "R2"**, and "R\*", look like variants of one name.

## 4. Arithmetic and consistency (from the document's own inputs)

| Item | Result |
|---|---|
| Δ6-8 product length | 414 − 180 = 234 residues. **Reproduced.** Kept 172 + 62 = 234. Deleted range 173 to 352 = 180 residues. Reproduced. |
| Δ6-8 nucleotides | c.517_1056 = 540 nt = 180 codons. Codon 173 starts at c.517 and codon 352 ends at c.1056. **Reproduced**, and the range is codon-aligned. |
| Δ6-8 size shift | 180 × 110 Da = 19.8 kDa, "about 20 kDa". **Reproduced.** |
| Δ7 product length | 414 − 62 = 352 residues. **Reproduced.** Kept 202 + 150 = 352. Deleted range 203 to 264 = 62 residues. Reproduced. |
| Δ7 nucleotides | 186 nt = 62 codons. **Reproduced.** But codon 203 starts at c.607 and codon 264 ends at c.792, while the table prints c.606_791. **Different by one nucleotide from a codon-aligned range**, which could be a 3-prime/5-prime alignment convention. Not checkable without the sequence. |
| Δ7 size shift | 62 × 110 = 6.8 kDa, "about 7 kDa". **Reproduced.** |
| Residues in the Δ6-8 segment (173 to 352) | Q230, N232, S260, Y293, K297: all inside. **Reproduced.** P47 is before. G372 is after (372 > 352). **Reproduced.** |
| Residues in the Δ7 segment (203 to 264) | Q230, N232, S260: inside. Y293 and K297: outside, renumbered 293 − 62 = 231 and 297 − 62 = 235. **Reproduced.** P47 and G372 are kept. **Reproduced.** |
| Choice of D | N232A and S260A are in both segments; Y293F and K297A are the only candidates left. **Reproduced.** For Δ7 the D site is retained. |
| Mahajan Δ5-8 | 647 mod 3 = 2, so out of frame. **Reproduced.** Exon 5 would then be 647 − 540 = 107 nt, consistent with exon 5 ending at c.516. |
| Conditions per product | V0, V0-swap, 4 ratios, H2 1:1, MIX = 2 + 4 + 1 + 1 = 8. **Reproduced.** Step A = 2, Step B = 6. Reproduced. |
| Added per run, Step A, both | 2 × 2 = 4. **Reproduced.** At k = 3: 12. At k = 5: 20. Reproduced. |
| Step B, one product | 6 per run, 18 (k = 3), 30 (k = 5). **Reproduced.** |
| Full arm, both | 16 per run, 48 and 80. **Reproduced.** Equals Step A (12, 20) + Step B for both (36, 60). Reproduced. |
| Own stage (Option 2) | 16 + 11 = 27 per run, 81 and 135. **Reproduced given "11".** The 11 are not listed, so the 27 is **not checkable** on its own. |
| Totals after qualification | 138 + 12 = 150 and 230 + 20 = 250 (Step A). 138 + 48 = 186 and 230 + 80 = 310 (full arm). 138 + 81 = 219 and 230 + 135 = 365 (Option 2). **All reproduced.** Step B row says "+18 / +30 to the line above": 168 / 280, implied and consistent. |
| Totals "in all" (A10) | 186 + 48 = 234 and 278 + 80 = 358. **Reproduced.** 278 − 230 = 48 and 186 − 138 = 48, consistent. |
| Independent runs | 4 + 2k = 10 (k = 3) and 14 (k = 5) with two stages. **Reproduced.** 4 + 3k = 13 and 19 for Option 2. **Reproduced.** |
| Per-run base | 138 / 3 = 230 / 5 = 46 conditions per run of "after qualification". That is, the totals look like 46 per run times k, which is one stage's worth of runs, while "independent runs in all" counts two stages. **Not checkable** whether 138 covers one or two stages. |
| Constructs | 16 + 4 = 20. **Reproduced.** |
| Rows | 4 ratios × 4 statements = 16. **Reproduced.** The brief's 20 = 4 × 5 with a second Q3 domain. Reproduced. Q4: 3 controls × 4 statements = 12. **Reproduced.** 16 + 12 = 28. **Reproduced.** |
| Smallest-k table, direction | Monotone in SD (4, 4, 5, 6, above 8 for 16 rows). Monotone in rows (16 ≤ 20 ≤ 28 in every line). **Consistent with the stated rule.** |
| Smallest-k table, back-check | If a 16-row reach at k = 4 and SD 0.08 is 0.88, the per-row reach is 0.88^(1/16) = 0.9920. Then 20 rows give 0.852 (at least 0.80, so k = 4 ✓) and 28 rows give 0.7996 (below 0.80, so k = 5 ✓, but borderline: rounding of 0.88 could flip it). At SD 0.10, k = 5, 0.86: 20 rows give 0.83 ✓, 28 rows give 0.77, so 6 ✓. At SD 0.12, k = 6, 0.80: 20 rows give 0.80^1.25 = 0.757, so 7 ✓. **Consistent** with independence across rows. Exact reaches **not checkable**. |

Consistency remarks that arithmetic exposes:
- The text states "a product needs no more runs than an allele of the brief at the same spread, because it has fewer rows". It is true for the 16-row column (16 ≤ 20). In the document's own table the 28-row column needs more than the brief's 20 at SD 0.08 (5 vs 4) and SD 0.10 (6 vs 5). The sentence is true only if Q4 is excluded.
- At k = 3, the floor, the table shows no reach of 0.80 even at SD 0.06 (smallest k is 4). The text admits the whole-allele result is unlikely at k = 3.
- "Step A is informative at the brief's floor of three runs" and "the product state does not depend on that": STABLE needs a lower bound of p at least 0.80 from a t interval with df = 2 (t = 2.92). With a per-run log SD of 0.10 the bound is about 0.84 of the true ratio, and with SD 0.15 about 0.77. So with a true ratio of 1.0 the state is UNSETTLED at SD 0.15. The state does depend on the spread, only less so than the 16-row whole-allele result.

## 5. Logic of the outcomes

**(a) Exclusivity under the stated order (X0, then product state, then interference rows).**

Results that fit two outcomes:
- **ADVERSE CONFIRMED on Q1a, Q1b or Q2 with V3b not passed**: X4 and X7. The order text says V3b failure makes the interference result X7, so a confirmed positive is suppressed. X7 is listed after X4 to X6, which suggests the opposite precedence.
- **LOW product with D or U ADVERSE**: X2 (which does not mention Q4) and X8.
- **STABLE, PELLETED with D or U ADVERSE**: X6 (which does not require Q4 EQUIVALENT) and X8.
- **Product ABSENT with V3a failed**: X0 and X1. X0 wins by the order, although V3a is irrelevant to Tier 0.

Results that fit none (fall to X9, or to the sentence "if a result fits none of X0 to X9 the study reports 'not settled'"):
- **Product with Q1a ADVERSE CONFIRMED and Q4 NOT SHOWN** (neither EQUIVALENT nor ADVERSE): not X4 or X5 (need Q4 EQUIVALENT), not X8 (needs D or U ADVERSE). X9 labels it "margin not met", which understates a confirmed effect.
- **STABLE product with one ratio SIGNAL only**: not X3, not X4. X9 "margin not met" is not exactly what happened.
- **STABLE product that reaches fewer than four ratios**, no ADVERSE: not X3 (all four ratios), not X2 (LOW only). X9.
- **UNSETTLED product state with validity passed**: only X9 or "not settled".
- **LOW and PELLETED product**: state decision order gives LOW and discards the pellet result. X2 or X4 cover it, but X6 requires "STABLE, PELLETED".
- X9 and the final sentence are two catch-alls that say different things ("none of the above, margin not met" vs "not settled with every estimate").

**(b) Any path to "no interference", "inert", GO or a no-effect programme line without V3b?**

The text blocks most of them. A7: "No sentence of the form 'no interference' ... is available unless V3a and V3b are both passed". X2, X3 and X7 name V3b and X3 carries "any statement without V3b" under "Would not show". Paths I found:
- **X2**: "interference excluded to the highest ratio reached (R\*, the brief's wording)". X2 requires V3a and V3b, but only that there is "no ADVERSE CONFIRMED". It does not require EQUIVALENT. Rows that are NOT SHOWN, or a single SIGNAL, still give "interference excluded". That is a no-effect reading resting on absence of a confirmed effect.
- **A8, X1 and X2 row**: "leaning null-like for the product tested, in this system only". For X1 (ABSENT) this does not rest on V3b and is a product-fate statement, not an interference one. I do not count it as a defect. For X2 it is derived from p alone.
- **A11, "Minimum useful result"** lists V3b among the conditions for Step A. Step A uses neither V3a nor V3b. This does not create a no-interference claim, but it conflicts with "X7 ... conclusive for the product state".
- **A3 reading S**: "wild-type species EQUIVALENT at all four ratios; D, U also EQUIVALENT; V3a and V3b passed". Fine.
- **A8, X4/X5/X6 row, exon-7 skipping lead**: "NO-GO as stated". It is a positive-effect line, not a no-effect one, but X6 does not show interference (see (c)), and X5 may be competition (C), not product-specific interference.

**(c) Claims the design cannot support.**
- **Catalytic function**: A0 and A9 say it is not measured. A8, X3 row: "both necessary conditions (persists; does not interfere) are met in vitro". "Does not interfere" is tested only for WW1-dependent engagement and for added-wild-type amount and solubility. A8 repeats "tested for WW1 readout only" in the OTH-IF column but not in the exon-7 column.
- **Patient**: A0 first sentence, "Among children with severe WWOX disease, some carry an allele that removes ... exons 6 to 8 ... or of exon 7 alone". A2 supports "in-frame alleles are exon-level" (7 of 7, 16 of 17), but not that a child carries these two particular deletions. The only named Δ6-8 case (White 2012) is "one heterozygous carrier" with no statement of disease or age. The Δ7 allele is not tied to a patient in this document except through the allele table in A3 ("as printed in the allele table"). A statement about patients is made without a cited patient.
- **Native level**: the design says it reads "what this host makes from a cDNA" (A5, X1, X3, A8). I find no overreach there. But X1 and X2 recode the OTH-IF row as "leaning null-like", a label with native-allele implications, from a heterologous cDNA over-expression with an untested M for abundance. The text itself says "A single cell-line over-expression result is a reason to look".
- **A0 "Nobody has measured the protein"** contradicts A2's Bednarek row ("Proteins encoded by such aberrant transcripts display an abnormal nuclear localization"). That is a protein-level observation of a Δ6-8-type product, even if only localisation.

## 6. Commitments and safety

- **Named person, funder, budget**: none found. The text refers to roles only ("the operator", "the executing laboratory", "the owner of the next plan version", "someone else" preparing 1.2). "no sentence about who pays or by when" holds in my reading.
- **Treatment guidance**: none. A0 says it gives none. A8 contains "the lead is NO-GO as stated", which is a programme decision about an exon-7 skipping idea, not guidance for a person. I flag it only because a reader outside the programme may read "NO-GO" on a therapeutic route as a recommendation.
- **Amount, concentration, titre or schedule of any plasmid, vector or compound**: **none found**, as the text claims. The numbers that appear are ratios of species (1:8, 1:2, 1:1, 3:1), margins (0.80, 0.67, 0.10), run counts and well counts ("at least two wells", "two or more times"), and 110 Da per residue. The time and method of synthesis arrest are left to the laboratory.

## 7. Defects, classified

| id | class | quote | proposed repair |
|---|---|---|---|
| D1 | BLOCKING | A8 row "X4, X5, X6 (I) ... skipping would create an interfering product: the lead is NO-GO as stated" | X6 itself "would not show whether the aggregate sequesters the added copy" and X5 is "I or C". Move X5 and X6 to "held, named finding"; keep NO-GO only for X4 with Q4 EQUIVALENT and V3b passed. |
| D2 | BLOCKING | X2: "interference excluded to the highest ratio reached" while the condition is only "no ADVERSE CONFIRMED at the ratios reached" | Require EQUIVALENT at the ratios reached for "excluded"; otherwise "no confirmed effect at the ratios reached" and route NOT SHOWN rows to X9. |
| D3 | WORDING | A7 (3) "if V3b fails the interference result is X7" against X4 "ADVERSE CONFIRMED" | State that a CONFIRMED ADVERSE under failed V3b is reported as X4 flagged "V3b not passed", or state explicitly that X7 pre-empts it. |
| D4 | WORDING | X0 includes V3a; X7 says "product state (Tier 0) stands". A11 lists V3b in the Minimum useful result for Step A. | Tier 0 depends on V1, AV1, AV2 and V5/V6 only; split X0 into product-state and interference-state validity. Remove V3a and V3b from the Step A minimum. |
| D5 | WORDING | X9 "none of the above, margin not met"; and "If a result fits none of X0 to X9 the study reports 'not settled'" | One catch-all. Add an outcome for "CONFIRMED ADVERSE with Q4 NOT SHOWN" so it is not labelled "margin not met". |
| D6 | WORDING | "U" for unstable reading and for the load protein; X6 "with or without A4 or A5"; "R\*", "V0" | Rename the reading (for example "L, lost product"); write X4 or X5; define R\* and V0 in A1. |
| D7 | WORDING | "by the brief's bin rule as the repaired text states it" | State the bin rule here or cite v1.1 only. |
| D8 | WORDING | "PRODUCT NOT DETECTED: signal not above N in any run on both tags"; p "from V0 and V0-swap" | State per tag, and what is done when tags disagree; give the order for LOW and PELLETED together. |
| D9 | WORDING | A0 "Nobody has measured the protein"; A2 Bednarek row | Replace with "no measurement of amount or solubility was found; one report gives localisation (abstract)". |
| D10 | WORDING | A0 "Among children with severe WWOX disease, some carry an allele that removes ... exons 6 to 8 ... or of exon 7 alone" | Cite the carrier case for each deletion or say "in-frame alleles are exon-level (7 of 7, 16 of 17); these two products are the candidates". Also reconcile "In every held table" with "16 of 17". |
| D11 | WORDING | "a product needs no more runs than an allele of the brief at the same spread" | Qualify as "excluding Q4"; give 28-row cost (5 vs 4 at SD 0.08; 6 vs 5 at SD 0.10). |
| D12 | WORDING | "p.Pro203_Arg264del (c.606_791del; 186 nt)" | Check against codon-aligned c.607_792; state the numbering and convention. |
| D13 | WORDING | Option 2 "(shared 11 repeated)"; "138 at k = 3 and 230 at k = 5" | List the 11 and state whether 138 and 230 cover one or two stages. |
| D14 | WORDING | "so Step A is informative at the brief's floor of three runs" | State what p can and cannot reach at k = 3 (df = 2, STABLE needs lower bound at least 0.80); say UNSETTLED is likely at SD 0.15. |
| D15 | WORDING | A8 "the route assumes that product is made, persists and is useful" then "two of the three properties (persists; does not interfere)" | Use one list of properties throughout. |
| D16 | WORDING | A3 reading U "sits in the pellet" vs X6 "I through trapping" | Say whether a pelleted product is U or I in A3; align X6 with it. |
| D17 | WORDING | "STABLE, PELLETED" | Rename, for example "PRESENT, PELLETED". |
| D18 | WORDING | A8 X3 "both necessary conditions ... are met in vitro" | Add "for WW1 partner engagement, amount and solubility, in this host" in the exon-7 column too. |
| D19 | LEFT-TO-LAB | "Tag end ... prefers the C-terminal end if the tag controls allow it" | none |
| D20 | LEFT-TO-LAB | "by a method and times the laboratory chooses and shows to work on wild type" | none |
| D21 | LEFT-TO-LAB | "candidates ... availability and suitability the laboratory's" | none |
| D22 | LEFT-TO-LAB | "the laboratory may propose a wider M before the first variant well, never below 0.67" | none |
| D23 | LEFT-TO-LAB | "every absolute choice belongs to the executing laboratory" | none |

## 8. Verdict

**Accept with changes.** The structure is sound and the arithmetic reproduces (the lengths, residue positions, per-product conditions, run totals and rows). The V3b rule is stated and mostly obeyed. I would require D1 and D2 repaired first, because both turn an absence of a confirmed effect, or an aggregate without shown sequestration, into a programme line.

The one thing that would most change my mind is the content of the brief's bin rule and the "11 shared" conditions. Without them I cannot tell whether Step A would give one interpretable state per product at k = 3. If those show Step A depends on a stage that cannot be run, I would move to reject.
