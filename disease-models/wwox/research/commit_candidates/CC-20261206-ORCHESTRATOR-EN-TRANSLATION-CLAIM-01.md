# COMMIT CANDIDATE — CC-20261206-ORCHESTRATOR-EN-TRANSLATION-CLAIM-01

**Actor:** `orchestrator` (IT) · **Date:** 2026-12-06 · **target_wm_version:** `WM_v7.29` (unchanged) · **Change class:** MINOR (translation only; no status, grade, belief, premise or WM block changed; no meaning changed). Hypothesis level; nothing here is medical advice.
**Origin:** operator order of 2026-12-06, relayed by ADV (ADV-580 family): the whole repository in English. This is the pilot piece for `claim_registry_current.md` and fixes the method for the other four state files.

## Edits

Fourteen record-scoped `replace-within` operations on `disease-models/wwox/registries/claim_registry_current.md` (CLAIM 001 ×3, CLAIM 002 ×5, CLAIM 003 ×1, CLAIM 004 ×5). Each operation replaces one Italian paragraph line by its English translation and touches nothing else. Nothing is added or removed.

Method (tools in `advisor_pilot_20261113/brainstorm_20261116/it_adv566_20261206/english_translation_20261206/tools/`):

- `it_extract.py` finds Italian lines and gives each the record-scoped address of its innermost block; chunks are limited in size.
- The translation is produced by a delegate (one at a time, medium effort); `it_validate.py` accepts a line only when URLs, wikilinks, backticked spans, numbers (decimal comma read as point), symbols, parenthesis and bold counts, controlled ALL-CAPS labels (`DATO`, `INFERENZA`, `IPOTESI`, `PREMESSA`, tokens with an underscore) and repository field keys are identical, residual Italian is at most one function word, and the length ratio is 0.5 to 1.8.
- `record_scoped_edit.py apply` dry run, then `--apply`.
- Blind check: a reader with only the English lines and the cited sources (sonnet, high, separate context) checked 5 lines. Un-blinding against the Italian: every source-level flag (immunofluorescence "quantified" versus "not quantified", Appendix Table S1 "not held", manifest "of 30 locators", supplement "not obtainable", NES about +1.3, the hedge difference between two records, the garbled "read-out., and" sentence, the backticked `crisi`) is present in the Italian original and was kept as the same meaning; they are pre-existing issues of the records, reported to ADV, not repaired here. One translation fault was found and fixed before applying: the calque "in the same gesture" became "at the same time" (CLAIM 002).

Headings are not translated in this batch (wikilink anchors point to them); a dedicated batch will do them with their links.

## BATCH DISPOSITION — `BATCH_20261206_005` (2026-12-06, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only
**Status:** PROPAGATED (claim registry: 14 record-scoped operations, exact-once). MINOR. No PAPER record added, so no growth-anchor delta.

```yaml
batch_20261206_005_scope: "No version bump, WM_v7.29 preserved, MANUAL trigger, ACTOR_ID orchestrator, mandate IT59 (IT successor 47, English translation of the repository, operator order 2026-12-06 relayed by ADV). Claim registry, record-scoped: 14 Italian paragraph lines translated to English (CLAIM 001 to 004), meaning, IDs, PMIDs, numbers, paths and anchors byte-identical; blind check of 5 lines done. MINOR, no status or grade changed; no PAPER record added."
batch_20261206_005_candidates: "CC-20261206-ORCHESTRATOR-EN-TRANSLATION-CLAIM-01 (propagated)"
```
