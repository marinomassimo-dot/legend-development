# COMMIT CANDIDATE — CC-20261207-ORCHESTRATOR-EN-TRANSLATION-HELD-HAND-01

**Actor:** `orchestrator` (IT) · **Date:** 2026-12-07 · **target_wm_version:** `WM_v7.29` (unchanged) · **Change class:** MINOR (translation only; no status, grade, belief, premise or WM block changed; no meaning changed). Hypothesis level; nothing here is medical advice.
**Origin:** ADV decision of 2026-12-07, step 2: the lines that `record_scoped_edit.py` refused (`NESTED_RECORD`, `ANCHOR_AMBIGUOUS`) and the validator false alarms are done by hand against the Italian original, same meaning.

## Edits

1. **Held operations applied by exact line match (55).** The translations of the lines refused by the tool (discovery ledger 34, full-text queue 21) had already passed the validator in their chunks; each was applied only where its Italian text occurred exactly once in the file at that moment (an absent or ambiguous text was skipped and reported: none ambiguous, 75 absent because a later wave or the headings batch had already replaced them). Nothing else in those files changed.
2. **Hand translations (19 strings).** Discovery ledger: the KFERQ remark, a reference-genotype guardrail line, the calpain correction to the source (its wikilink to `DIS-008` kept byte-identical, Italian anchor included), a tag line, the A-T / Gli-1 bridge paragraph, and three quotations that point at text now translated (the heading `direction RESOLVED`, the quoted description of the DONG alleles, the labels `acceptor-site` and `missense`). Full-text queue: ten stray lines (`CLOSED AS NOT RECOVERABLE BY THESE ROUTES`, `must be downloaded BY HAND`, `IS FALSIFIED AS IT WAS FORMULATED`, `WHAT IT CLOSES`, the PAPER 007 sentence, the fragile-sites sentence, the HGNC-name sentence, `METADATA ALONE`, `CORRECTION — 22:00`). Each old string occurred exactly once; the script refuses otherwise.

## What remains Italian (not delivered, not retried)

Paper `p03` and `p04`, discovery `d11`, claim `c09`, queue `q08`, `q11`, `q12` (safety classifier stops and one window without output): see `english_translation_20261206/SAFETY_STOPS_TRANSLATION_20261206.md`. Italian field keys read by scripts or kept for a later phase: `IT-TO-STRATEGY-LEAD-FIELD-KEYS-20261207.md`. After this batch, lines outside those chunks that still hold an Italian function word are false alarms (an English line with a token such as `IL-6`, or an Italian author name).

## BATCH DISPOSITION — `BATCH_20261206_014` (2026-12-07, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only

**Status:** PROPAGATED (discovery ledger 34 + 8 and full-text queue 21 + 11 single-line replacements, exact-once). MINOR. No PAPER record added, so no growth-anchor delta.

```yaml
batch_20261206_014_scope: "No version bump, WM_v7.29 preserved, MANUAL trigger, ACTOR_ID orchestrator, mandate IT59 (IT successor 47, English translation of the repository, operator order 2026-12-06 relayed by ADV, hand pass). 55 lines the record-scoped tool had refused (nested records, ambiguous anchors) applied by exact unique line match from their validated translations, plus 19 hand translations of stray lines and of quotations that point at text now translated; wikilinks and ids byte-identical. MINOR, no status or grade changed; no PAPER record added."
batch_20261206_014_candidates: "CC-20261207-ORCHESTRATOR-EN-TRANSLATION-HELD-HAND-01 (propagated)"
```
