# ADV-578 result: English translation, slice C (governance and learning)

Window SCI-ADV578, 2026-12-06. Operator order of 2026-12-06. Text translation only; no scientific
content decision.

## Outcome
All seven files of the slice are translated in place; none skipped (no owner and no English edit on
`main` before the work). The Italian originals stay in git history at `28613dd37`. Each file carries
a dated translation note.

* `governance/GOVERNANCE_v3.1.1.md`
* `governance/annex_a_task_contract.md`
* `governance/design_records/prior_art_review_v3.1.md`
* `governance/candidates/HARNESS-SCOUT-2026-W40.md`
* `learning/orchestrator/LEGEND_DEVELOPMENT_BOOTSTRAP_AUDIT_v1.md`
* `learning/plan/SLR-plan-20260911-quota-resume.md`
* `learning/plan/SLR-plan-20260911-quota-panel-audit.md`

## Consequence to know: governance fingerprints changed for every role
The body and Annex A are hashed into the per-role fingerprint. Under GOVERNANCE §36.2, a checkpoint
that stored an old fingerprint is not resumed on it.

| role | before (first 8) | after (first 8) |
|---|---|---|
| advisor | 172f176f | 32529a41 |
| junior-harness | cc1af9cb | d82868c6 |
| mirror | 4709430a | 43d19204 |
| orchestrator | 6294c00c | 65568915 |
| plan | 877ec3d7 | ec855798 |
| scientist | 0fcac98a | 0036cfe0 |

## Departures from the "byte-identical" instruction
1. Italian prose inside fenced blocks and inline code spans (schema templates, GUARANTEE/FAILURE
   blocks, flow strings, three state labels) was translated: leaving it would keep the files Italian.
   Commands, identifiers and the `<contratto>` placeholder in the one shell block are unchanged.
2. Two Italian quotations in Annex A are kept verbatim, each followed by a bracketed English gloss.
3. Numbers are unchanged, including the Italian decimal comma and thousands point in the scout file
   (stated in its translation note).
4. The two frozen-text notes of the governance body and Annex A still say "exactly as supplied";
   the translation note above them says this now refers to the history commit. The MAT-002 hash
   table in `ANNEX_INDEX.md` is a dated snapshot and was not edited.

## Checks
* Invariant comparison per file against the original (numbers, link targets, URLs, identifiers, code
  spans, headings, fences, table rows, list items, section references): the only differences are the
  translated prose spans, translated heading words and the glosses.
* Blind back-check: 55 of 472 translated units (seeded sample, 11.7 percent; replicate unit: one
  paragraph, list item or table row). One reader (`legend-delegate`, sonnet, medium) saw only the
  English and restated it; the producer compared with the Italian. No difference in a number,
  negation, condition or obligation. Four wording repairs for English ambiguity ("conditions are
  passed", "reads it first", "saves a function", "limit" meaning limitation).
* Found by the producer outside the sample: the class token `IPOTESI` had been rendered as
  HYPOTHESIS in the scout file; restored.
* No drug concentration or dose figure in the seven files (unit-pattern scan: 0 lines).
* Tests passed: governance fingerprint, section references, mandate continuity, link targets,
  structured data integrity, repository surface determinism, release surface, harness session start;
  receipt chain verified; LINT verdict WARN (exit 0; the lines read were registry linkage notes,
  none on these files).
