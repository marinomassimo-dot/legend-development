VERDICT ITEM 1: NO (no path to a GO that skips V3a, V3b for the domain, a qualified Tier-2 readout and an allele in scope; but see C1 and C4, which leave two readings that conflict with the standard). CONTRADICTIONS FOUND IN ITEM 2: 4 (C1 to C4), plus 2 smaller gaps (G1, G2).

Read set: only STANDARD_AND_TASK.md, BRIEF_V1_2.md, CHANGED_LINES_V1_1_TO_V1_2.md. Line numbers are v1.2 lines. Hypothesis level, no medical advice, no dose or amount.

## 1. Paths to a GO

Where GO, "qualified GO", re-coding or a priority drop is said or implied:

- **P1: O1.** L174: "If it is met: all statements EQUIVALENT at all four ratios and Q4 EQUIVALENT -> O1". L191: "O1: GO, for P47T or G372R ... re-codes ... may lower the priority". L251 repeats it.
  - Conditions to arrive: V1(a), V5 and V6 passed (L171 step 1). V2 passed. Step 2 not triggered (D1, D2 and U not ADVERSE). No CONFIRMED ADVERSE (step 3).
  - The GO gate met (L130): V1(b) for the domain, V3a, V3b for the domain, allele in P47T or G372R.
  - All rows EQUIVALENT at four ratios, Q4 EQUIVALENT.
- **P2: O4, qualified GO to CR.** L173: "-> O4 (O7 if the GO gate is not met ...)". L181: "with the GO gate met (otherwise the result is O7)". L192: "O4 or O8 with CR reported, GO gate met: a qualified GO to CR".
  - Conditions: step 1 passed, step 2 not triggered, CONFIRMED ADVERSE only above the band, and the full GO gate.
- **P3: O8, qualified GO to CR.** L174 and L192.
  - Conditions: step 1 passed, no ADVERSE, gate met (L174 "If the GO gate is not met ... -> O7, whatever the labels"), at least one row NOT SHOWN.
  - A non-repeated SIGNAL also lands here or in O7 (L173).
- **P4: V4 additive reading.** L131 says "a GO may rest on the additive one only". This is not a separate path. It still goes through P1 to P3 and so through the gate.
- **P5: priority lowering.** Only L191 (O1) says "may lower the priority", and L251. No negative-looking outcome (O2, O3, O5 to O9) lowers a priority. L192 and L253 say O7 and O8-without-CR carry "wording only; no re-coding and no brief change". Clean.

Q230P is cut off in three places: gate (iv) at L130, O7 at L184, and L168 "no GO under any outcome". A Tier-1-only configuration is cut off at L99, L127 and L168. Step 4 (L174) tests the gate before any label, so a failed V3a or V3b gives O7 "whatever the labels". The D1 defect (a qualified GO through O4 or O8 without V3b) is closed in both L173 and L174, and echoed in L181, L184, L185, L192, L195 and L253.

**Answer: NO.** No path I can trace to a GO skips V3a, V3b for the domain, a qualified Tier-2 readout and an allele in scope. Two weak spots remain at the edge of that question (C1 and C4 below). Neither skips a named condition. Both could let a GO exist that the standard does not allow.

## 2. New contradictions (4)

**C1. The gate scope is by allele only, but the GO scope is by readout.**
- L130 gate (iv): "the allele is inside the GO scope of Section 9 (P47T or G372R ...)". L130 conditions (i) to (iii) are "for that domain", with no restriction to WW1.
- L168: "The only GO this design can return is a GO on WW1 partner engagement ... says nothing about SDR function". The standard says the same.
- If an SDR-dependent Tier-2 domain were ever qualified (L96, L94 "an invitation"), the gate could be met for the SDR domain, and L174 and L178 would give O1 or a qualified GO for it.
- Fix: put "domain = WW1 partner engagement" into gate (iv).

**C2. "CR" has two definitions, and the O4 one allows a GO over ratios that are not shown equivalent.**
- L174: "CR, the ceiling ratio: the highest ratio below the first non-EQUIVALENT one, per statement".
- L181: "CR (the highest ratio below the first ADVERSE)".
- L192 uses the term for both outcomes: "O4 or O8 with CR reported".
- With the L181 definition, an O4 result with NOT SHOWN at 1:1 and a CONFIRMED ADVERSE only at 3:1 gives CR = 1:1. The row at 1:1 is not EQUIVALENT, and the text says "no shortfall up to CR". That is a qualified GO over a NOT SHOWN ratio.
- O4 also does not require Q4 EQUIVALENT, whereas O1 does.
- "Per statement" (L174) also leaves open which statement's CR the dated line names (L192 "names CR and the readout").

**C3. Step 1 sends V1(a) failure to O6 and "stop", but V1(a) and L126 say UNRESOLVED per allele.**
- L171: "V1(a), V5 or V6 failed -> O6, stop".
- L126: "a failed condition makes the statements it governs UNRESOLVED".
- L127(a): the tag swap fails "for every allele it is run for, otherwise that allele's statements are UNRESOLVED".
- It is unclear whether one allele's tag-swap failure stops all alleles (O6) or only that allele. L84 says one allele's result "neither releases nor blocks another".
- "UNRESOLVED" is also not one of O1 to O9. L188 "not settled" may be meant.

**C4. V3b can pass on Tier 1 for a Tier-2 GO.**
- L129: V3b is met if a candidate "reads ADVERSE ... on that domain's Tier-2 signal or on Tier 1". Gate (iii) at L130 reads "V3b passed for that domain".
- A candidate that only lowers wild-type amount (Tier 1) would then let a GO on partner engagement per total tag A through. The standard asks for a depressor of the engagement readout.
- The wording "or on Tier 1" is old (v1.1), but it is now the only thing that decides the GO gate for the engagement GO. I cannot tell from the three files whether this is intended.
- It is not a skipped V3b, so it does not change the verdict of item 1.

**Gaps, not contradictions.**
- **G1.** L192 and L251 (O4 and O8 qualified GO) do not repeat "G372R: the WW1-access question only" as L191 does for O1. L168 covers it generally, but the decisions list could be read as broader.
- **G2.** V3a is defined on the "un-normalised Tier-2 signal" (L129), so in a Tier-1-only configuration it is not defined. L99 says "V3b is read on Tier 1" but says nothing of V3a. Harmless, because there is never a GO there, but the Tier-1-only configuration is not fully specified against V1 and V3.

**Checked and consistent.**
- Step 4 against O7 (L184) and O8 (L185): O7 covers a gate not met "whatever the labels", O8 requires the gate met. O7 and O8 agree with step 4.
- Step 1 against the gate: V3a, V3b and V1(b) failures "block GO only" at L130, L168 and L171.
- A Tier-1-only configuration against the outcome table: O2, O5, O6, O7 and O9 are listed at L99 and L168. O3 cannot occur (no Q3). O1, O4 and O8 cannot occur (the gate cannot be met).
- Allele scope against the validation table: L251 "Q230P and any Tier-1-only configuration: no GO". L250 and L253 agree with L130 and L168.
- A SIGNAL treated as absent (L173) cannot reach O1. The signalled row is ADVERSE, not EQUIVALENT, so it ends in O8 or O7.
- The numbers in the changed lines are consistent:
  - the 1.4 bins (L16);
  - the 11 shared plus 8 per-allele conditions = 19, and 27 and 35 (L76, L77, L80);
  - 12 to 14 qualification conditions per run (L78);
  - the row counts 35, 28 and 21 (L122, L148);
  - the Table 4 examples (L160);
  - 138, 230 and 322 conditions (L80, L162).

## 3. Mechanical checks of the changed lines

- **Renamed terms.** In the live text of v1.2 there are no leftover "I", "N", "C" explanation labels, "P" (now IC at L76 and L78), "R\*", "[N]" or "Table 2b". The only occurrences are historical on purpose: L3 ("Table 2b counts 20 rows"), L148 ("called Table 2b in version 1.1"), and L241 (15a, which keeps R\*, "function readout" and "Table 2b" as the account of version 1.1).
  - A reader may take the L241 R\* as a leftover, because the text does not say "historical". Suggest a clause there.
- **"CR".** It is used at L130 and L173 before it is defined (L174), and it is not in the Section 2 glossary. It also has two meanings (C2).
- **Table references.** The L124 "Table 3" and "Table 4" and the L142 mapping of tables to scripts agree. L146 says the full Table 2 is "in the output file", which is the v1.1 design-table output.
- **Section references.** L3 to Section 15, L76 and L66 to "Section 6, V3b", L99 to Section 9, L127 to Section 5.2: all resolve.
- **One word, two meanings.**
  - "L1" and "L2" are the reduction controls in the brief but the line labels in the changed-lines list. This only matters inside that list.
  - L180 (O3): "interface or competition" is a leftover of "interference", unchanged from v1.1.
  - "function" is not used for what Tier 2 reads. The standard's wording "equivalence of partner engagement" appears at L7, L19, L98, L168 and L178. Remaining "function" uses are about the ledger or literature (L29, L34, L94), which is fine.

## 4. Commitments

No sentence now funds, pays, acknowledges in writing or schedules anything. L29: "this document states no funding, contractual or timetable term". L209: "this document fixes no start condition and no timetable". "funder" no longer appears. I looked for these in the following, which may still bind the sender to act:

- L191 to L193 and L251 to L252: "The programme re-codes ...", "the replacement brief set considers an arm ...", "the ledger's addition-plus-removal design question is opened". These are the programme's own actions on its own claims after a result. They do not commit it to start the experiment, but they are phrased as things it does. L243 says "the register of the remaining operative sentences (a separate list waits for the choice)" is not changed. So the author knows they are not yet reworded.
- L209: the order sheet item "(5) a contact for questions", and L215 "(b) fix the order sheet", imply the sender provides things. They are not funding or a start commitment.
- L124 (1) now needs only "a dated written line ... naming who proposed it and why". No acknowledgement by the sender is required.

## 5. First-time receiver stumbles (changed lines only)

1. L3, L36, L168, L243: ADV-428, ADV-436, ADV-449 and ADV-452 are internal ticket numbers with no gloss. L168's "Scope of a GO (ADV-436)" is the least clear.
2. L130, L173, L181: "CR" appears before its definition at L174, and it is absent from Section 2 (item 3).
3. L180: "interface or competition" (item 3).
4. L241: R\*, [N] and "function" read as live terms (item 3).
5. L130 and L168 place the GO scope in two places that do not say the same thing (C1). A receiver reading only Section 6 would think any domain can give a GO.

Model and effort I ran at: sonnet (Sonnet 5.5), medium effort, as dispatched.
