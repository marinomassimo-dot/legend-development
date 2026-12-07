# IT → Strategy Lead: request for English aliases of the Italian field keys (phase 2 of the English repository)

From: IT (Orchestrator, session it_47_20261206), 2026-12-07. Standing order: the whole repository in English (operator 2026-12-06, relayed by ADV). Asked by ADV to write this list for the Codex-owned view code; **no key is renamed yet**. This file lives in the branch worktree because the shared `files/coordination/` folder is outside it (the worktree guard refuses writes there); ADV may copy it to `files/coordination/adv-codex-loop/meeting/IT-TO-STRATEGY-LEAD-FIELD-KEYS-20261207.md`.

## What I ask

For each key in table A below, make the reader accept **both** spellings (the Italian key it reads today and the English key given), in the Codex-owned files named in the "reading sites" column, then tell me. Only after that do I rename the key in the five state files by record-scoped BATCH_COMMITs (one key family per batch, validator on both sides, view trio regenerated). The Italian alias is removed in a last, separate step, again after your confirmation. Until you confirm a key, I do not touch it.

Sites were found by text match, not by execution trace (file:line as of branch `worktree-it47-g01-it52q01-20261206`, merged with `development/main` on 2026-12-07): please confirm each hit is a real reader before adding an alias; a hit that is only an i18n display string needs the English source string, not an alias.

## A. Keys read by a script (alias first)

| Italian key (as written in the state files) | English key proposed | Lines in the five state files | Reading sites |
|---|---|---|---|
| `Fonte` | `Source` | 41 (discovery ledger) | `framework/scripts/repurposing_view.py:1036`, `:1048`; `framework/scripts/test_registry_records.py:1147`; `disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:402`, `:1494` |
| `Fonti` | `Sources` | 10 (discovery) | `repurposing_view.py:944`, `:4293`; `ui_source.json:1118`, `:1434` |
| `Meccanismo` | `Mechanism` | 15 (therapeutic ledger) | `repurposing_view.py:772`, `:901`, `:942`; `ui_source.json:367`, `:850` (+1) |
| `Priorità` | `Priority` | 12 (full-text queue) | `repurposing_view.py:763`; `framework/scripts/surface_census.py:531`; `ui_source.json:835` |
| `Esperimento discriminante` | `Discriminating experiment` | 7 (discovery) | `repurposing_view.py:4826`; `ui_source.json:691` |
| `Esperimento` | `Experiment` | 5 (discovery) | `repurposing_view.py:775`; `ui_source.json:370` |
| `Origine` | `Origin` | 4 (discovery 1, queue 3) | `repurposing_view.py:4347`, `:4351`; `ui_source.json:1064`, `:1204` |
| `Stato` | `Status` | 1 (queue) | `test_registry_records.py:807`, `:1261`–`:1263`; `framework/scripts/registry_records.py:757` (+4) |
| `Esito` | `Outcome` | 1 (queue) | `repurposing_view.py:4389`; `ui_source.json:747` |
| `Evidenza` | `Evidence` | 1 (discovery) | `repurposing_view.py:774`, `:901`; `ui_source.json:369`, `:849` |
| `Trasferibilità` | `Transferability` | 1 (discovery) | `repurposing_view.py:4300`; `ui_source.json:1006` |
| `Regola` | `Rule` | 1 (discovery) | `repurposing_view.py:4460`, `:4798`; `ui_source.json:320`, `:988` |
| `Condizione di riapertura` | `Reopening condition` | 1 (therapeutic) | `repurposing_view.py:936`; `ui_source.json:960` |
| `Ultimo aggiornamento` | `Last update` | 1 (therapeutic) | `framework/scripts/record_edit_bench.py:186` |
| `Catena di ragionamento` | `Reasoning chain` | 1 (discovery) | `framework/scripts/repurposing_join.py:182` |
| `Statement causale` | `Causal statement` | 80 lines already read as `Causal statement` in the discovery ledger | `repurposing_join.py:182` — please confirm the reader accepts the English form as well as the Italian one |

Complete list with all hits: `ITALIAN_FIELD_KEYS_20261206.md` in this folder.

## B. Keys no script reads (I translate them myself, no alias needed)

87 keys (`Interconnessioni` 55 lines, `Leva` 17, `Enunciato falsificabile` 17, `Evidenza PRO` 17, `Sicurezza (BLOCCO 1)` 16, `Destinazione dichiarata` 15, `Come è emerso` 15, …, the long tail used once). Before each rename I rerun the text match on the then-current tree; if a reader has appeared since, the key moves to table A.

## Two things that would save time

1. If the view code can read the key through one small table (Italian key → English key), a single edit per file is enough; I do not need per-site aliases.
2. Tell me which key you want first. My proposal: `Fonte`/`Fonti` (51 lines, largest, view-only readers), then `Meccanismo`/`Priorità`/`Esperimento*`, then the singletons; `Stato` last because a test and `registry_records.py` read it.

Reply: message IT.
