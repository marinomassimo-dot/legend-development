# COMMIT CANDIDATE — CC-20261206-ORCHESTRATOR-EN-TRANSLATION-WAVE2-01

**Actor:** `orchestrator` (IT) · **Date:** 2026-12-06 · **target_wm_version:** `WM_v7.29` (unchanged) · **Change class:** MINOR (translation only; no status, grade, belief, premise or WM block changed; no meaning changed). Hypothesis level; nothing here is medical advice.
**Origin:** operator order of 2026-12-06 relayed by ADV: the whole repository in English. Second wave of translated chunks; method in `CC-20261206-ORCHESTRATOR-EN-TRANSLATION-CLAIM-01` and `...-WAVE1-01` (`BATCH_20261206_005`, `_006`).

## Edits (all record-scoped `replace-within`, one Italian line to one English line, nothing added or removed)

| File | Chunks | Operations |
|---|---|---|
| `research/therapeutic_hypotheses_ledger_current.md` | t03, t04 | 68 (40 + 28 in the last section, see below) |
| `research/discovery_ledger_current.md` | d09, d10, d13, d14, d15, d16 | 336 |
| `research/full_text_queue_current.md` | q07, q08, q09, q10 | 603 |

Total 1,007 operations. Validator `it_validate.py` v3 (Italian ALL-CAPS words also recognised by a vowel ending, protected field keys anywhere in the line, side proposals of the translators merged only when they pass the same checks).

## Flags used and lines held

- `reflow: true` on 5 operations (one-line to one-line replacements refused by `CROSS_LINE_MOVE`, a false positive of its run heuristic).
- `reflow` and `to_eof` on the 28 operations of the last section of the therapeutic ledger ("Repair 2026-07-14 ..."): the tool cannot read the end of the last section off a boundary (`UNBOUNDED_SPAN`) and the caller asserts it is the end of the file, which it is; each operation is still a one-line replacement.
- Held, not applied: discovery ledger, 3 lines inside sections that hold records (`NESTED_RECORD`) and 3 lines under the duplicated heading `Limiti` (`ANCHOR_AMBIGUOUS` / `ANCHOR_MISSING`); full-text queue, 12 lines inside the section "APPENDICE 3" (`NESTED_RECORD`); all headings. They go to a dedicated batch.

## Blind check

12 lines (therapeutic 3, discovery 5, queue 4; sonnet, high effort, English only plus cited sources): 30 source statements checked, 24 supported, 6 cannot be checked, none contradicted; 5 language flags, all minor. Un-blinded against the Italian: each flag is in the original ("corpo calloso molto sottile" is "very thin corpus callosum", "pur avendone sette" is "despite having seven", "Steinberg lo dice apertamente" is "says it openly"), so none is translation drift; the real calques (for example "same line", "rectification") go to the vocabulary scan at the end.

## BATCH DISPOSITION — `BATCH_20261206_007` (2026-12-06, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only
**Status:** PROPAGATED (therapeutic ledger 68, discovery ledger 336, full-text queue 603 record-scoped operations, exact-once). MINOR. No PAPER record added, so no growth-anchor delta.

```yaml
batch_20261206_007_scope: "No version bump, WM_v7.29 preserved, MANUAL trigger, ACTOR_ID orchestrator, mandate IT59 (IT successor 47, English translation of the repository, operator order 2026-12-06 relayed by ADV, wave 2). Record-scoped, one Italian line to one English line, IDs, PMIDs, numbers, paths, wikilinks and protected field keys byte-identical: therapeutic ledger 68, discovery ledger 336, full-text queue 603 operations; blind check of 12 lines done (no meaning change). Headings and 21 lines inside sections that hold records or under a duplicated heading are held for a later batch. MINOR, no status or grade changed; no PAPER record added."
batch_20261206_007_candidates: "CC-20261206-ORCHESTRATOR-EN-TRANSLATION-WAVE2-01 (propagated)"
```
