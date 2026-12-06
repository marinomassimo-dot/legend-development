# COMMIT CANDIDATE — CC-20261206-ORCHESTRATOR-EN-TRANSLATION-WAVE1-01

**Actor:** `orchestrator` (IT) · **Date:** 2026-12-06 · **target_wm_version:** `WM_v7.29` (unchanged) · **Change class:** MINOR (translation only; no status, grade, belief, premise or WM block changed; no meaning changed). Hypothesis level; nothing here is medical advice.
**Origin:** operator order of 2026-12-06 relayed by ADV: the whole repository in English. First wave of translated chunks for four of the five state files; the method and the pilot are in `CC-20261206-ORCHESTRATOR-EN-TRANSLATION-CLAIM-01` (`BATCH_20261206_005`).

## Edits (all record-scoped `replace-within`, one Italian line to one English line, nothing added or removed)

| File | Chunks | Operations |
|---|---|---|
| `registries/paper_registry_current.md` | p01, p02 | 47 |
| `research/therapeutic_hypotheses_ledger_current.md` | t01, t02 | 139 |
| `research/discovery_ledger_current.md` | d01 to d08 | 322 |
| `research/full_text_queue_current.md` | q01 to q06 | 945 |

Total 1,453 operations. Translators: delegates of the SCI windows (ADV-580 to ADV-583), one chunk of at most about 4,200 words each; every line passed `it_validate.py` v2 (URLs, wikilinks, backticked spans, numbers with a decimal comma read as a point, symbols, parenthesis and bold counts identical; controlled ALL-CAPS labels identical; protected field keys that scripts read kept, anywhere in the line; at most one Italian function word left outside wikilinks and backticks; length ratio 0.5 to 1.8).

## Method notes

- Lines the validator held back were translated by the delegates in side files and merged only when they passed the same checks (`it_merge.py`). Italian field keys read by scripts (`Fonte`, `Fonti`, `Esperimento`, `Come è emerso` and others; list in `english_translation_20261206/ITALIAN_FIELD_KEYS_20261206.md`) stay Italian until the scripts accept an English alias (phase 2, ADV decision).
- `reflow: true` was set on 17 operations only (8 therapeutic, 8 discovery, 1 queue) where `record_scoped_edit.py` refused with `CROSS_LINE_MOVE` although the operation is a one-line to one-line replacement with no newline in `old` or `new` (a false positive of its run heuristic on long lines that share a citation). `it_ops_filter.py` tries every operation without the flag first.
- Held, not applied: 7 lines that sit in a section which contains records (`NESTED_RECORD`, the tool refuses to rewrite the section: discovery ledger, two "Run 2026-07-05 / 2026-07-09" section lines; queue, one HANDOFF line and four lines of "APPENDICE 2"), and all headings (translating a heading breaks wikilink anchors; a dedicated batch will do them with their links).
- Blind check of 12 lines (3 per file, sonnet, high effort, English only plus cited sources): 24 source statements checked, 21 supported, 3 cannot be checked, none contradicted; 13 language flags, all low (calques such as "same line", "owns", "sign" for direction; two Italian field labels left; "RECTIFICATION" for "correction"). No inverted negation, no internal contradiction, no change of hedge strength. The flags go to the vocabulary scan that follows the last wave.

## BATCH DISPOSITION — `BATCH_20261206_006` (2026-12-06, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only
**Status:** PROPAGATED (paper registry 47, therapeutic ledger 139, discovery ledger 322, full-text queue 945 record-scoped operations, exact-once). MINOR. No PAPER record added, so no growth-anchor delta.

```yaml
batch_20261206_006_scope: "No version bump, WM_v7.29 preserved, MANUAL trigger, ACTOR_ID orchestrator, mandate IT59 (IT successor 47, English translation of the repository, operator order 2026-12-06 relayed by ADV, wave 1). Record-scoped, one Italian line to one English line, IDs, PMIDs, numbers, paths, wikilinks and protected field keys byte-identical: paper registry 47, therapeutic ledger 139, discovery ledger 322, full-text queue 945 operations; blind check of 12 lines done (no meaning change). Headings and 7 lines inside sections that hold records are held for a later batch. MINOR, no status or grade changed; no PAPER record added."
batch_20261206_006_candidates: "CC-20261206-ORCHESTRATOR-EN-TRANSLATION-WAVE1-01 (propagated)"
```
