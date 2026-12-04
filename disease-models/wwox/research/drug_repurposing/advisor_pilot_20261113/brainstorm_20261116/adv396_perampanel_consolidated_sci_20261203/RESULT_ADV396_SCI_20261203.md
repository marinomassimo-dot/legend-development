# ADV-396 result: consolidated Claude-side perampanel addendum (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug in this folder (sources print some; none copied; the source-line files carry `[amount removed]`). No mandate bound, mandate_watch not touched, SCI_CODEX not contacted (its five perampanel packages read only), no spend, no outside contact, no external report (no report hash applies). Frozen RP-045 and sealed ADV-174 and ADV-175 untouched. Predictions fixed before ADV-382 to ADV-385 were opened: `PREDICTIONS_ADV396_FIXED_BEFORE_READING_382_385.md` (ADV-386 and the Codex packages were already read; stated in that file).

## Decision first

1. **Deliverable**: `ADDENDUM_PERAMPANEL_CONSOLIDATED_ADV396.md` (about 2,660 words with tables, a little over four dense pages): 11 questions with best evidence, depth, competing explanation, discriminating measurement and HELD/NEW/MERGE/CORR marks; 12 corrections; the one decision question; what stays outside any claim.
2. **The one question that would most change a decision: the AMPAR arm (Q1)**, at a block verified at g of at least 0.9, do the P13 to P17 bursts persist. Not the myelin design (second choice), not the interaction map. Prior unchanged (0.6 reduction or abolition, 0.3 partial persistence, 0.1 rise). Only 0.4 of that mass is a decisive branch; the blind reader agreed "narrowly" and I kept the counter-consideration in the addendum.
3. **New findings the five packages did not contain**: (a) two different human-tissue perampanel papers, each cited on one side only (ADV-382 cites the focal cortical dysplasia series, the Codex dossier the resected paediatric series; PMIDs 34653311 and 32426918); (b) the labels E1, E2, E3 mean four different things across ADV-382, ADV-383/386 and ADV-385 (key in the addendum); (c) ADV-383 section 6 cites two rows by the delegate's numbers; (d) the rabbit n and Fig 8 reading are Codex figure-level, and ADV-383 row 2 is also not "BODY-held" (partial receipt plus bar reading).
4. **Corrections landed as dated lines** appended at the end of the result files of ADV-382, ADV-383, ADV-384 and ADV-385 (`DATED_CORRECTION_LINES_ADV396.md`); nothing above them edited. No portfolio or roadmap row edited (the assignment names none): proposed line for ADV in section 6.

## Predictions scored (failures first)

| # | Prediction | Outcome |
|---|---|---|
| P1.3 | ADV-384 or ADV-385 reuse the myelin framing, 1 or 2 sentences need a line | **MISSED.** Neither file has any myelin or oligodendrocyte string; their corrections are clinical (clobazam, cannabidiol, immature animals); the myelin corrections fall on ADV-383 only |
| P1.4 | ADV-382 needs no correction | **MISSED in part**: four label-level lines (decay genotypes, Digby 89% and 80.5% as different preparations, a second human slice paper, the E-label key); no sign or depth change |
| P2.6 | about 60% held, 30% new, 10% correction | **MISSED**: 3 of 11 questions HELD only, 2 NEW only, 6 mixed (HELD+NEW or MERGE); the 12 corrections are a separate list |
| P1.1 | at least 2 literal "BODY-held" for the rabbit | Partly: one literal label (ADV-383 row 3) plus two carriers ("in the held read", section 2b) |
| P1.2 | E2a sign without slice qualifier in table and design paragraph | Partly: decision 3 lacks it; the section 4 table names slices in its source column |
| P1.5 | 1 to 3 Codex-Claude numeric differences, all labelling | Met: Miao 124 enrolled against 119 analysed; about 25% (all oligodendrocytes) against about 26% (Enpp6+) are different quantities; a fourth crude rate missing from ADV-385's warning |
| P2.7 | no Claude package contradicts a Codex number | Met; the cross-package gap found (two human papers) is an omission, not a contradiction |
| P3 | AMPAR arm outranks myelin design and interaction map | Met as a choice; falsifier (a held Wwox AMPAR datum) not found |
| P4.8 | one more BODY mislabel beyond the rabbit row | Met: ADV-383 row 2 |

## Blind reader

One delegate (`legend-delegate`, sonnet, effort medium as dispatched; it read back "claude-sonnet-5-5, effort medium"), given only `delegate_in/ADDENDUM.md` and `delegate_in/SOURCE_LINES.md` (hashes c4ff1598... and 63d2de23..., the versions it saw; after the reader finished, the markdown links inside the copied source lines in `delegate_in/SOURCE_LINES.md` were rewritten to `<link target: ...>` text because the publication gate blocks relative links that do not resolve from that folder: presentation only, no content changed). Report: `delegate_out/READER_REPORT.md`. Verdicts: Q1, Q7 to Q10 SUPPORTED; Q2 to Q6 and Q11 PARTLY (cited lines lacked a carried detail, not a contradiction); C1 to C3, C6 to C8, C10 to C12 SUPPORTED; C4, C5, C9 PARTLY (two wrong line references, one unsourced row number); no drug amount found. **Fixed after the reader** (sourcing and labels only, not re-read by a second reader): "n = 5" tied to the right preparation in Q2; line references of C4 and C9; extra cited lines for Q3 to Q6; the structural claim in Q11 backed by a string search (V9); C10 note that the authors' "complete blockade" is a separate condition; a sentence on why abolition is non-informative while silence is S-E1's own prediction. The corrected addendum and its final source-line file (`SOURCE_LINES_FINAL.md`, including SCI's own checks V1 to V9) are the ones to read.

## Source checks done by SCI (strings in `SOURCE_LINES_FINAL.md`, V1 to V9)

Breton decay values with genotypes; Digby block fractions by preparation; the two human-slice papers resolved by DOI to PMID; ledger status for the rabbit PMID (empty) and Miao (partial receipt, DOI 10.1002/acn3.51828); Kougioumtzidou abstract (about 25% and about 20%); search for structural strings over the five Claude packages (none).

## Access results and refusals (recorded, not retried)

- The auto-mode classifier refused my first write of a separate verification-strings file (reason given: sensitive information leakage). The cause was mine: one copied locator string carried a drug amount. I did not retry that file; the same checks were rewritten without amounts into the reader's source-line files (V1 to V9), which carry the amount-redaction step. Flagged so the operator can see the sequence.
- Europe PMC returned HTTP 503 for the eLife full text (PMC5484614) once; the abstract was read through PubMed instead; no retry loop.
- Bodies of the rabbit paper and other gated records stay at the depth recorded by ADV-386; no PDF was requested from the operator (standing preference).

## Absence sentences

Dated 2026-12-03. "No Claude package carries a myelin or oligodendrocyte claim in ADV-384 or ADV-385": strings myelin, oligodendro, OPC, Olig2 over the two result files, 0 hits. "No Claude package mentions the GluK2/GluK5 structural question": strings 8FWW, 9OSF, Asn557, Asp540, N557D, D540N over the result and addendum files of ADV-382 to ADV-386, 0 files. Corpus: those files only; not "never".

## Proposed dated line for ADV (I edited no portfolio row)

"ADV-396 (2026-12-03, SCI): RESULT_ADV396_SCI_20261203. Consolidated perampanel addendum beside the five SCI_CODEX packages: 11 questions, 12 corrections (rabbit depth is ABSTRACT; the myelin sign is carried by the absolute newly-formed count; two human-tissue perampanel papers were each cited on one side only; E1/E2/E3 labels collide across packages). Next perampanel question: the AMPAR arm persistence test at a verified block in the P13 to P17 slice panel (RP-016, RP-024; laboratory, outside LEGEND); myelin Stage 1 (wild-type P8, 24 animals, SV2A-type comparator) second. Perampanel: caution and opportunity, both unproven in Wwox; no treatment claim."

## Cost

`session_model_census.py --json --dir <own project folder>`, read before this section was written: 50 turns, model claude-sonnet-5-5 on every turn, effort read back `high`, no model change, first-turn context 32,402, peak context 226,548 (below the 250k line), mean context 137,713, cache read 6,669,754, cache creation 215,842, output 68,730 tokens. One delegate (blind reader, sonnet, medium): 65,665 subagent tokens, 5 tool uses, about 90 s, not included above. No paid service; no spend. `repurposing_view.py check` not needed: no card, receipt row or ranking input added.

## Files

Folder `advisor_pilot_20261113/brainstorm_20261116/adv396_perampanel_consolidated_sci_20261203/`: `PREDICTIONS_ADV396_FIXED_BEFORE_READING_382_385.md`, `ADDENDUM_PERAMPANEL_CONSOLIDATED_ADV396.md`, `DATED_CORRECTION_LINES_ADV396.md`, `RESULT_ADV396_SCI_20261203.md` (this file), `SOURCE_LINES_FINAL.md`, `DELEGATE_BRIEF_BLIND_READER.md`, `delegate_in/`, `delegate_out/READER_REPORT.md`, `receipts/build_source_lines.py`. Plus four appended correction blocks in the ADV-382 to ADV-385 result files.

> **Dated line (ADV host, 2026-12-04, from ADV-437; the text above is kept).** Dohare 2016 (PMID 26985043) read on the PMC article page: confirms D14, n = 5 per group, MBP area and MBP and MAG protein higher than vehicle (p = 0.004; 0.001 each), GFAP and vimentin unchanged. Adds: no perampanel measurement of OPC survival or maturation exists in the paper (the "enhanced OPC maturation" sentence rests on the NBQX arm); the "no IVH" comparator is glycerol-treated; perampanel starts 18 to 20 h after injury against NBQX from day 1; behaviour n = 8 per group. No receipt recorded.
