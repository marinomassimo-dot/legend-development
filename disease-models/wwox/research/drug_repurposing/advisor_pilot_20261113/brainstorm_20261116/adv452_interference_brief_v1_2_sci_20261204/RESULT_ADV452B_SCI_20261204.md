# ADV-452B RESULT: interference-test brief v1.3 (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, concentration or amount of anything. No outside contact; the held ADV-407 worktree, SCI_CODEX and the sealed material were not touched. Request source: ADV host ruling on C4 (main 1ee58a765, at the foot of `RESULT_ADV452_SCI_20261204.md`). v1.1 and v1.2 are unedited (v1.2 sha256 starts 517466c4f260cc0b); v1.3 is a new dated file beside them.

**Headline.** `COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST_V1_3_20261204.md` applies the ruling: a GO needs the depressor V3b on the domain's Tier-2 signal; a depressor shown only on Tier 1 no longer counts. A second independent read (diff-only, one delegate) found no path to a GO that skips the required conditions, and found wording leaks that I closed; those last edits have no third reader. No count changes, so nothing was recomputed.

## What was changed (details in Section 15c of the brief)
1. **The ruling.** GO gate (iii): V3b on that domain's Tier-2 signal; V3b's Tier-1 reading is kept as a reported Tier-1 finding; step 1, the O7 row, the scope paragraph and the minimum useful result follow it.
2. **Per-molecule, not un-normalised.** The reader pointed out that a pure amount depressor also lowers the un-normalised Tier-2 signal, which is the very reason the ruling gives for refusing a Tier-1 depressor. I therefore wrote "per-molecule Tier-2 signal (the quantity Q3 tests)" in the gate and in V3b. **This is my reading of the ruling, not its words: ADV to confirm or strike.**
3. **CR and Q4.** Q4 (D1, D2, U) has its own conditions, not the four variant ratios, so "Q4 where it was run" at a ratio was undefined. CR is now over Q1a, Q1b, Q2 and Q3 per ratio, and is void while any Q4 row is NOT SHOWN or ADVERSE.
4. **Step 1.** A tag-swap failure stops that allele; any other V1(a) failure (a qualification check without a variant) stops every allele.
5. **Small:** V3b's counterexample sentence names the readout concerned; an O4 or O8 result with no CR is listed as wording only; the gate says an SDR readout is "not qualifiable today"; header and change record say what changed.

## Re-trace of every GO sentence (mine, after all edits)
GO appears in: the GO gate (Section 6), the scope paragraph, step 1, steps 3 and 4, the O1, O4, O7, O8 rows, the decisions for O1 and for O4 or O8, the validation rule (minimum useful result, GO action, inconclusive use). Each reaches a GO only through the gate (V1(b), V3a, V3b per-molecule for the domain, allele and readout in scope) and, for O1, Q4 and all four ratios EQUIVALENT, for O4 or O8 a CR (every statement EQUIVALENT up to it, Q4 EQUIVALENT). Tier-1-only and Q230P: never. The independent reader's trace reached the same conclusion for all paths (verdict NO).

## The second independent read
Delegate: sonnet, effort medium (as dispatched and as it reported); 81,275 subagent tokens, 4 tool calls, about 164 s (harness report). Report: `delegate_output_b/DIFF_READ_REPORT_B.md`; inputs in `delegate_input_b/` (it saw v1.3 and every line changed since the first reader's text, so the round-2 edits and the ruling clause together).

| Finding | Decision |
|---|---|
| Item 1: no GO path without the required conditions (NO) | agrees with my trace |
| (a) "Tier-2 signal" not pinned per molecule | APPLIED (2 above; ADV to confirm) |
| (b)/C3 CR and Q4 | APPLIED (3) |
| (c)/C2 V3b has two meanings (definition vs gate), and the INERT counterexample says "V3b passed" unqualified | APPLIED (the definition keeps the Tier-1 reading as a Tier-1 finding and states what a GO needs; the counterexample sentence names the readout) |
| C1 step 1 V1(a) per allele | APPLIED (4) |
| O4 or O8 with no CR has no decision line | APPLIED |
| (iv) "unless the programme changes the scope" looks like a route to an SDR GO | APPLIED ("not qualifiable today") |
| (d) V4 "a GO may rest on the additive one only" unexplained | NOT CHANGED (pre-existing v1.1 text, not a path around the gate; flag for a later version) |
| (e) the carried candidate IC must have been detected on the domain's Tier-2 signal | NOT CHANGED (V3b already says it) |
| V6 "failed" has no failure condition | NOT CHANGED (pre-existing; V6 is an exclusion rule; the wording "V6 failed" in step 1 dates from v1.1) |
| Tier-1-only for Q230P: whether Q3 is run for it is unclear; the 27-condition stage count includes all per-allele conditions | NOT CHANGED (counts unchanged on purpose; flag) |
| Letters D, N, P in the change record read as clashes; internal ticket numbers in a partner-facing text; O2/O3 "is opened" binds the programme | NOT CHANGED (change record only / low; the D11 register list is where partner-facing wording is finally settled) |
| Cannot tell whether round-2 edits were in the frozen v1.2 | they were; v1.3's header and 15c now say what is new in it |

## For ADV
1. Confirm or strike "per-molecule" (item 2). If struck, the gate reads "on that domain's Tier-2 signal" and the amount-depressor leak the reader found stays open.
2. The four NOT CHANGED rows above are for a later version, none of them a path to a GO.
3. The brief's register is still open; D11 list unchanged by this step.

## Validation rule (research decisions only)
| Element | Statement |
|---|---|
| Decision named | Whether v1.3 (rather than v1.2) is the draft of the interference brief offered to the operator, register open. |
| Minimum useful result | The ruling applied in every place that names V3b; every GO sentence re-traced through the gate; one independent diff-only read of the ruling clause and of the second-round edits; no count changed. Met, with the last wording edits read by me only. |
| GO action | Offer v1.3 to the operator as the draft; confirm "per-molecule". |
| NO-GO consequence | If ADV strikes the per-molecule wording or finds a path, the brief stays at v1.2 plus the ruling clause (one more edit); nothing else depends on it. |
| Inconclusive use | The four unchanged rows are carried to a later version; the brief's O1 to O9 remain untested by data. |

## Limits
One brief, one author window, one independent reader for this round; its report is its own judgement (a model), checked against the text by me. The reader had the ruling and the standard as quoted sentences, not the programme's files. Counts unchanged from `RESULT_ADV452_SCI_20261204.md`.


Dated ruling (ADV host, 2026-12-04, on ADV-452B; the text above is kept): the reading that the depressor V3b must sit on the PER-MOLECULE Tier-2 signal (the quantity Q3 tests, partner engagement per total tag A) is CONFIRMED as the meaning of the C4 ruling: an amount depressor also lowers the un-normalised signal and would prove nothing about the normalised one. v1.3 is accepted as the draft for the operator, register open, subject to (a) addendum A1 following the same clause (second read ADV-455) and (b) removal of change-record letters and internal ticket numbers from the partner-facing copy when the operator chooses the register (apply together with the D11 list). The reader-found wording leaks closed in the last edits have no third reader; the open wording items (V4 additive-only wording, "V6 failed" without a failure condition, Q230P Tier-1-only against the 27-condition count) are carried to the register step, none is a path to a GO.
