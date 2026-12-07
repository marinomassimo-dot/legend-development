# COMMIT CANDIDATE — CC-20261207-ORCHESTRATOR-EN-TRANSLATION-KEYS-01

**Actor:** `orchestrator` (IT) · **Date:** 2026-12-07 · **target_wm_version:** `WM_v7.29` (unchanged) · **Change class:** MINOR (translation only: bold lead-ins at the start of lines; no status, grade, belief, premise or WM block changed; no meaning changed). Hypothesis level; nothing here is medical advice.
**Origin:** ADV decision of 2026-12-07, phase 2, first half: translate the Italian field keys and bold lead-ins that no script reads, record-scoped, as one batch; the keys that scripts read wait for the Strategy Lead's alias confirmation (`IT-TO-STRATEGY-LEAD-FIELD-KEYS-20261207.md`).

## What changed

1. **188 distinct lead-in strings** (the text inside the first `**...**` of a line) were collected from the five state files; 140 contained Italian words and were translated by a delegate (sonnet, medium) with fixed renderings (`Interconnessioni` → `Interconnections`, `Perché conta` → `Why it matters`, `Leva` → `Lever`, `Enunciato falsificabile` → `Falsifiable statement`, `Evidenza PRO/CONTRO` → `Evidence PRO/AGAINST`, `Sicurezza (BLOCCO 1)` → `Safety (BLOCK 1)`, `Destinazione dichiarata` → `Declared destination`, `Come è emerso` → `How it emerged`, …).
2. **406 lines** changed, each only inside its leading bold span (claim registry 1, paper registry 3, therapeutic ledger 121, discovery ledger 218, full-text queue 63); the rest of every line is byte-identical. Script check per string: backtick spans, digits, controlled labels (`DATO`, `NON DATO`, `INFERENZA`, `IPOTESI`, `PREMESSA`) and underscore tokens unchanged; one string quotes the old key name inside backticks and follows the rename (`Evidenza CONTRO` → `Evidence AGAINST`).
3. **Not translated (waiting for aliases):** the 16 keys that scripts read — `Fonte`, `Fonti`, `Meccanismo`, `Priorità`, `Esperimento`, `Esperimento discriminante`, `Origine`, `Stato`, `Esito`, `Evidenza`, `Trasferibilità`, `Regola`, `Condizione di riapertura`, `Ultimo aggiornamento`, `Catena di ragionamento`, `Statement causale` — and `Priorità rivista 2026-08-06` (read by `surface_census.py`). Listed in `IT-TO-STRATEGY-LEAD-FIELD-KEYS-20261207.md`.

## One test edited

`framework/scripts/test_repurposing_join.py` (`SupersededWordingGoneIT6.test_ledgers_carry_the_updates_and_keep_the_earlier_headings`) asserted two Italian strings of the discovery ledger: the earlier heading of `DL-REPO-002` (`direzione RISOLTA (WWOX-loss → infiammazione ↑ → serve INIBIRE)`, translated by the headings batch `BATCH_20261206_013`) and the earlier wording `dipendenza NMDAR dimostrata (Breton)` (translated by an earlier wave). The two assertions now name the English text of the same strings (`direction RESOLVED (WWOX-loss → inflammation ↑ → INHIBITION needed)`, `NMDAR dependence demonstrated (Breton)`); the append-only check they make is unchanged. The class passes (10 tests).

## Checks

Tests of the code that reads the registries (`test_repurposing_join`, `test_registry_records`, `test_record_edit_bench`, `test_surface_census`, `test_consumer_count`) and the standard batch checks: see the batch disposition.

## BATCH DISPOSITION — `BATCH_20261206_015` (2026-12-07, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only

**Status:** PROPAGATED (406 single-line leading-span replacements in five state files, exact-once). MINOR. No PAPER record added, so no growth-anchor delta.

```yaml
batch_20261206_015_scope: "No version bump, WM_v7.29 preserved, MANUAL trigger, ACTOR_ID orchestrator, mandate IT59 (IT successor 47, English translation of the repository, operator order 2026-12-06 relayed by ADV, phase 2 keys no script reads). 140 Italian bold lead-ins translated (406 lines: claim 1, paper 3, therapeutic 121, discovery 218, queue 63), only inside the leading bold span; the 16 keys that scripts read and their aliases wait for the Strategy Lead. MINOR, no status or grade changed; no PAPER record added."
batch_20261206_015_candidates: "CC-20261207-ORCHESTRATOR-EN-TRANSLATION-KEYS-01 (propagated)"
```
