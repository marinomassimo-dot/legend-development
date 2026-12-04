Item 1 verdict: NO (no GO path that skips the required conditions, but see the five leaks in 1.3). Item 2 contradictions: 3.

# Diff-only read of BRIEF_V1_3 (receiver B). Line numbers are v1.3 lines (L). Hypothesis level, nothing here is medical advice, no dose or amount.

Files used: STANDARD_AND_TASK.md, BRIEF_V1_3.md, CHANGED_LINES_FIRST_READ_TO_V1_3.md. Nothing else opened.

## 1. Paths to a GO

### 1.1 Every sentence that says or implies GO, re-coding, or a lowered priority
- L131 GO gate: "A GO is available for an allele and a readout domain only if all hold: (i) V1(b) passed for that domain; (ii) V3a passed; (iii) V3b passed on that domain's Tier-2 signal ... (iv) the allele and the readout are inside the GO scope". This is the single gate. Ruling (2) is stated in it almost word for word.
- L169 scope: P47T gets WW1 engagement plus Tier 1. G372R gets the WW1-access question only. "Q230P: Tier 1 only; no GO". "A failure of V3a or V3b, or of V1(b), blocks GO only." Matches the standard.
- L172 step 1: "V3a failed, or V3b not shown on the domain's Tier-2 signal → no GO". Consistent.
- L175 step 4: gate not met gives O7 "whatever the labels". If the gate is met, O1 needs "all statements EQUIVALENT at all four ratios and Q4 EQUIVALENT". Otherwise O8 "reporting 'EQUIVALENT up to ratio CR' ... with no CR the result is O8 without a GO".
- L174 step 3: CONFIRMED ADVERSE only above the band gives "O4 (O7 if the GO gate is not met)". A SIGNAL is treated as absent and "can only end in O7 or O8".
- L179 O1 row, L182 O4 row ("with the GO gate met (otherwise the result is O7)"), L185 O7 row, L186 O8 row.
- L192 O1 decision. This is the only place that lowers a priority: "may lower the priority of a mutant-background arm". It is O1 only, so it is gated.
- L193 qualified GO to CR (O4 or O8). It does not lower any priority. "Without the GO gate the same result is O7".
- L254 and L256 in Section 16 repeat L192 and L193. L255 says "A SIGNAL alone changes nothing".
- L100: a Tier-1-only configuration "never a GO". L53 and L35 only discuss what a result would separate. They are not decisions.

### 1.2 Trace of each path
- **O1 (L175, L192).** Needs the gate (L131), which needs qualified Tier-2 for that domain, V3a, V3b on that domain's Tier-2 signal, and P47T or G372R with WW1 engagement. It also needs all four ratios EQUIVALENT for every statement and Q4 EQUIVALENT. Allele and domain are explicit. Condition met.
- **O8 with CR (L175, L193).** Needs the gate and a CR. By L28, CR is a ratio at which every statement run is EQUIVALENT and every lower ratio is too, and NOT SHOWN never counts. Condition met, subject to 1.3(b).
- **O4 with CR (L174, L182, L193).** Needs the gate and a CR. O4 also needs a CONFIRMED ADVERSE only above the band. Condition met, subject to 1.3(b) and the open point in item 5.
- **A SIGNAL not yet repeated (L174).** It cannot give O1, because the ratio is ADVERSE and so not EQUIVALENT. It can give O8 with a CR below the SIGNAL ratio, and then the same gate applies. It is not a separate path.
- **Priority lowered on a no-signal result.** Only through O1 (L192, L254), so only through the gate. No other sentence lowers a priority. The O8 and O4 rows (L193, L254) name the dated line and CR only.
- **Re-coding.** L192 and L254 (O1) and L193 (the dated line for CR). All are inside the gate.
- **Tier-1-only configuration (L100, L169).** Never a GO. Consistent with the standard.

### 1.3 Answer
**Is there any path to a GO that does not require, for the allele and domain, a qualified Tier-2 readout, V3a, V3b shown on that domain's Tier-2 signal, an allele in scope with the engagement readout, and a ratio at which every statement run is EQUIVALENT (not merely NOT SHOWN)? NO.**

I found no sentence that releases a GO without all of these. The wording leaves five places where a reader could still reach a GO without meeting the condition in its intended sense. I rate them as defects of precision, not as paths:

- **(a) "Tier-2 signal" is not pinned to the per-molecule value.** L19 defines Tier 2 as per-molecule engagement. L98 says the signal is read per molecule and un-normalised. L130 V3a says "un-normalised Tier-2 signal". L130 V3b and L131 (iii) say only "that domain's Tier-2 signal". A depressor that only lowers the wild-type amount also lowers the un-normalised Tier-2 signal, and that is the very reason the ruling gives for refusing a Tier-1-only depressor. The brief does not say whether V3b is read per molecule or un-normalised. Under the un-normalised reading, a pure amount depressor passes V3b on "Tier-2" and a no-signal per-molecule result could then license a GO. State which reading counts.
- **(b) CR and Q4.** L28 says "Q4 where it was run". L77 and L120 run D1, D2 and U at their own ratios (D1 and D2 at 1:1 and 3:1, one U condition). They do not run at the four nominal variant ratios. "EQUIVALENT at that ratio" is therefore undefined for Q4 at 1:8 and 1:2. "Where it was run" also lets a reader leave Q4 out of CR. O1 requires Q4 EQUIVALENT (L175) but the O8 and O4 CR route does not say it. A GO to CR could then be reported while Q4 is only NOT SHOWN.
- **(c) V3b's first sentence.** L130 says a candidate reads ADVERSE "on that domain's Tier-2 signal or on Tier 1" and that this is "required for any GO". Read alone, a Tier-1 reading satisfies "V3b". Only the next clause and the gate (iii) restrict it. L53 says the INTERFERENCE explanation is removed by "EQUIVALENT at every ratio for every statement, with V3a and V3b passed", with no Tier-2 qualifier. That is the no-signal inference the ruling forbids. The gate governs actual GOs, so L53 is a wording leak and not a path.
- **(d) V4 additive reading (L132).** "both readings are reported and a GO may rest on the additive one only". The brief does not say which reading enters step 3 and the labels. A reader could take a GO from the additive reading while the R-referenced reading is ADVERSE. It is not stated whether that is allowed.
- **(e) Candidate IC per domain.** L77 carries "one candidate" (the one detected in qualification), but V3b is per domain (L130). The sentence does not say that the carried candidate must have been detected on the domain's Tier-2 signal. L130 does say so for V3b, so this is only a pointer gap.

## 2. Second-round edits: contradictions

Number of contradictions: **3**.

### C1 (step 1, V1(a), O6, L172 against L128 and L85)
- L172: "V1(a) failed for an allele (its statements are UNRESOLVED) → O6 for that allele, stop; another allele is not affected."
- L128 defines V1(a) as TC1 and TC2, N below R, the H1 plateau, the planning SD and k, **and** the variant tag swap. Only the tag swap says "that allele's statements are UNRESOLVED".
- The other V1(a) components are qualification checks with no variant (L79, L128). They govern every allele. A failure of TC1 or N cannot be "for that allele" and cannot leave "another allele" unaffected.
- The phrase "V5 or V6 failed → O6 ... for every allele it governs" handles the all-alleles case, but V1(a)'s non-allele parts are in neither clause. Rewrite as: tag-swap failure → that allele; any other V1(a) failure → every allele.
- Consistent with L85 only for the tag swap.

### C2 (V3b has two meanings, L130 against L131 (iii), L53, L169)
- L130 first sentence defines V3b as ADVERSE "on that domain's Tier-2 signal or on Tier 1", "required for any GO on that domain".
- L131 (iii) says V3b passed on Tier 1 alone does not count for a GO. L172 and L185 follow the gate. L53 and L169 use "V3b" without qualification. A reader cannot tell which "V3b passed" is meant.
- Fix by naming two states, for example V3b(T1) and V3b(T2), and using V3b(T2) in L53, L169 and L246.

### C3 (CR, Q4 and the O1 and O8 rules, L28 against L77, L120, L175)
- See 1.3(b). L28 includes Q4 "where it was run". Q4 has no per-ratio rows against the nominal variant ratios. L175 O1 requires Q4 EQUIVALENT. O8 and O4 use CR with no explicit Q4 clause.
- Make it explicit that Q4 is a condition on the whole allele and domain (not per ratio), and that a CR is void while Q4 is NOT SHOWN, or delete "where it was run".

### Where V3b is mentioned, and whether each place agrees with the new clause
- L53 (INERT counterexample): does not agree, see C2 and 1.3(c).
- L67 heading ("Section 6, V3b") and L67 "(V3a) is not an interference control": agree.
- L77 IC row: agrees but does not say "Tier-2" (1.3(e)).
- L100 Tier-1-only bullet: agrees ("V3b is read on Tier 1", never a GO).
- L130 V3b: agrees with the new clause (the Tier-1 reading is "still reported as a Tier-1 finding").
- L131 gate (iii): agrees, and is the source.
- L169 scope paragraph: "a failure of V3a or V3b ... blocks GO only": agrees if V3b means V3b(T2) (C2).
- L172 step 1: agrees.
- L185 O7 row: agrees.
- L244 (15b D1): history, agrees (names V3a and V3b without the new clause, but 15c says so).
- L246 (15c): lists "GO gate (iii), V3b (one clause), Section 9 step 1, the O7 row and the minimum useful result of Section 16". L253 agrees. L253 says "passed on the domain's Tier-2 signal (V3b)".

### The other second-round edits
- **CR definition (L28) and its uses** (L175, L182, L193, L244, L254): used with the same meaning in step 4, the O4 row, the decisions and Section 16. "No CR means no GO" is stated in L28, L175 and L182. No further contradiction beyond C3. L182 O4 says "no shortfall up to CR" against L28's "EQUIVALENT"; L182 does add "(Section 2: every statement EQUIVALENT ...)", so it agrees.
- **GO gate**: agrees with the standard and ruling (2). The (iv) readout wording agrees with L169 and L193.
- **Step 1 and O6 wording**: see C1. The all-alleles clause for V5 and V6 is right for V5 (a lock covers every allele). V6 in L134 is a well-exclusion rule with no failure condition (3.2).
- **Tier-1-only bullet (L100)**: "V3a is read on PC (Q2) only, V3b is read on Tier 1" is consistent with L130 V3a (which also needs L1/L2 on Tier-2, impossible here), L169 and the O2/O5/O6/O7/O9 list. O3 is correctly absent (no Q3). O4 and O8 end in O7 by the gate. No contradiction.
- **Decisions for O4 and O8 (L193)**: add "for G372R the WW1-access question only" and "with a CR (Section 2)". Consistent with L131 (iv) and L169. L254 matches. See item 5 for O4 with no CR.

## 3. Mechanical checks

### 3.1 Letters and words that mean two things
- **D**. D1 to D10 in L244 are the defect numbers of the ADV-449 read. D1 and D2 are also the conditions "WT + D at ratios 1:1 and 3:1" (L77, L120, L174). "D1 (blocking)" and "D2: V3a, V3b and V1(b) failures block GO only" read as a clash in the same line.
- **N**. L242 says old terms "such as R\*, N and 'function'", and L244 D9 says "the origin tag [N] is [INF]". N is also the current null-floor condition (L77, L98, L128). In L242 a reader cannot tell which N is old.
- **P**. L244 D9 says "the condition P is IC". P is also P47T (L43) and the origin tag [P:S#] (L31).
- **Tier 1 only**. Used for (a) a configuration with no qualified Tier-2 readout (L100, L169) and (b) Q230P as an allele (L131 (iv), L169). For Q230P, whether Tier 2 and Q3 are run is unclear: the 27-condition count in L81 includes all per-allele conditions.
- **Tier-2 signal**. Per molecule (L19), un-normalised (L130 V3a), or either (L130 V3b). See C2 and 1.3(a).
- **V0** is both a condition (variant alone) and the start of a V-numbering (V1 to V7). Mild.

### 3.2 Dangling or leftover
- **V6 "failed"** (L172): V6 (L134) is an exclusion rule with no failure condition, so "V6 failed → O6" has nothing to trigger it.
- **R\*** still appears in L242, L244. The first is marked as old, the second explains it. Acceptable.
- **L246 "version 1.2 is unedited"** and **L3 "version 1.2 repaired by one clause"**. The diff file lists second-round edits (CR definition, step 1, gate scope, Tier-1-only V3a, 15b D1 sentence) that are also new in v1.3. If those were already in the frozen v1.2, "one clause" is right. If they were made later, L3 and L246 understate the change. I cannot decide this from the three files.
- **L246 "Changed places"** lists five. The V3b clause also touches L130 (named), L131 (named) and L253 (named). It does not touch the CR definition or step 1's O6 change. Consistent with a "one clause" description only under the assumption in the previous point.
- **L238 pointer** to `adv451_in_frame_exon_deleted_arm_sci_20261204/ADDENDUM_A1_...md`: not in the file list of L3, so a first-time receiver does not have it.
- **L3 and L169**: "the programme's coordinator" and "programme ruling" are not defined in Section 2 and point to internal records. Internal IDs (ADV-428, ADV-449, ADV-452, ADV-369, ADV-414) appear in L3, L223 to L231 and L244.
- Section references checked and correct: L131 "Section 9" scope, L246 "Section 16" and "Section 9 step 1", L172 "(the GO gate)", L28 "Section 2" from L175, L182 and L193.

## 4. Commitments
No sentence says the sender funds, pays, acknowledges in writing, schedules or starts work. L30 ("this document states no funding, contractual or timetable term") and L211 ("fixes no start condition and no timetable") are explicit, and the order sheet is a list of items with "a contact for questions".

Residual wording to review, all conditional on a result and not on sending the brief:
- L194 (O2 or O3): "the replacement brief set considers an arm ... the ledger's addition-plus-removal design question is opened for it". L255 repeats it. These bind the programme to start something after a result. They are the programme's own actions, not the sender's duty to the laboratory, so I rate them low. If "start anything" should include the programme's own follow-up, change "is opened" to "may be opened".
- L192 and L254 ("may lower the priority"; "the programme re-codes") are the programme's own claims and gated.
- L208 "What the laboratory returns" reads as an obligation on the laboratory, not on the sender.

## 5. Other things a first-time receiver stumbles on (at most five)
1. **O4 with no CR and the gate met has no listed decision.** L193 covers "O4 or O8 with a CR and the GO gate met". L196 covers "O6, O7, O9". L182 says "with no CR there is no GO". O4 or O8 with no CR needs a line saying wording only.
2. **L28 "CR ... one ratio per allele and domain"** while Q1a, Q1b, Q2 and Q4 do not depend on the readout domain. A worked line would help: with two domains, CR for the WW1 domain is the highest ratio at which Q1a, Q1b, Q2, Q4 and Q3 for WW1 are all EQUIVALENT. This is not stated.
3. **15a (L242) keeps "R\*" and "function"** as the old terms while the body uses CR and "partner engagement". A first-time reader meets R\* before D9 explains it in 15b.
4. **L131 (iv)** "an SDR-dependent readout returns no GO unless the programme changes the scope in a dated line" and L169 ("says nothing about SDR function") are both there. The first looks like a route to an SDR GO. The standard says E2 (SDR region partner or kinase readout) is not qualifiable today. Say "not qualifiable today" in L131 as L95 does.
5. **L132 V4**: "a GO may rest on the additive one only" is unexplained (1.3(d)).

I ran at the dispatched sonnet model, medium effort. I could not decide from the three files whether the second-round edits were already in the frozen v1.2 (section 3.2).
