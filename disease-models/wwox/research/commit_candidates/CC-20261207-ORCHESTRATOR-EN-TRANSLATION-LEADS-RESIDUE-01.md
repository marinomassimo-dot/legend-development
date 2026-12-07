# COMMIT CANDIDATE — CC-20261207-ORCHESTRATOR-EN-TRANSLATION-LEADS-RESIDUE-01

**Actor:** `orchestrator` (IT) · **Date:** 2026-12-07 · **target_wm_version:** `WM_v7.29` (unchanged) · **Change class:** MINOR (translation only: bold lead-ins at the start of lines; no status, grade, belief, premise or WM block changed). Hypothesis level; nothing here is medical advice.
**Origin:** check of the 87 keys of `ITALIAN_FIELD_KEYS_20261206.md` table B on the current tree: `BATCH_20261206_015` had translated them except a few, plus lead-ins its word list did not recognise as Italian.

## What changed

35 lines (therapeutic ledger 17, discovery ledger 18), each only inside its leading bold span, by `english_translation_20261206/tools/it_leads_residue_20261207.py` (the map of old and new strings is in the script). Controlled labels (`DATO`, `NON DATO`, `INFERENZA`, `IPOTESI`, `PREMESSA`), backtick spans and digits unchanged. A text search found no script or UI source reading any of the old strings.

## Not changed

One discovery-ledger line whose body is still Italian (`REVIVAL_TRIGGER` lead-in; held-chunk residue). The 16 keys that scripts read and `Priorità rivista 2026-08-06`.

## BATCH DISPOSITION — `BATCH_20261206_017` (2026-12-07, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only

**Status:** PROPAGATED (35 leading-span replacements in two state files). MINOR. No PAPER record added, so no growth-anchor delta.

```yaml
batch_20261206_017_scope: "No version bump, WM_v7.29 preserved, MANUAL trigger, ACTOR_ID orchestrator, mandate IT59 (IT successor 48, English translation of the repository, operator order 2026-12-06 relayed by ADV). Italian bold lead-ins that BATCH_20261206_015 missed and no script reads: 35 lines (therapeutic 17, discovery 18), only inside the leading bold span. The keys that scripts read still wait for the Strategy Lead. MINOR, no status or grade changed; no PAPER record added."
batch_20261206_017_candidates: "CC-20261207-ORCHESTRATOR-EN-TRANSLATION-LEADS-RESIDUE-01 (propagated)"
```
