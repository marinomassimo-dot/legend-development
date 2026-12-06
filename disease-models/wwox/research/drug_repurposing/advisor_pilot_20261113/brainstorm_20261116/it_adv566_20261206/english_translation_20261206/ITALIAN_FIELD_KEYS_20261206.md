# Italian field keys in the five state files, and which scripts read them (IT, 2026-12-06)

Method: a key is the bold `**Key:**` that opens a line (after bullet or quote marks) in the five state files; it counts as Italian when most of its words are Italian by a short lexicon. A script reads a key when the key text appears next to a quote, backtick, slash, bar, bracket or parenthesis on a code line in `framework/`, `scripts/` or the view i18n source (a text match, not an execution trace: confirm each hit before renaming).

## A. Read by a script (alias needed before any rename)

| Key | Lines using it (all five files) | Per file | First code hits |
|---|---|---|---|
| Causal statement | 80 | discovery_ledger 80 | framework/scripts/repurposing_join.py:182 |
| Fonte | 41 | discovery_ledger 41 | framework/scripts/test_registry_records.py:1147; framework/scripts/repurposing_view.py:1036; framework/scripts/repurposing_view.py:1048; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:402; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:1494 |
| Meccanismo | 15 | therapeutic_hypotheses_ledger 15 | framework/scripts/repurposing_view.py:772; framework/scripts/repurposing_view.py:901; framework/scripts/repurposing_view.py:942; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:367; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:850 (+1) |
| Priorità | 12 | full_text_queue 12 | framework/scripts/repurposing_view.py:763; framework/scripts/surface_census.py:531; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:835 |
| Fonti | 10 | discovery_ledger 10 | framework/scripts/repurposing_view.py:944; framework/scripts/repurposing_view.py:4293; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:1118; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:1434 |
| Esperimento discriminante | 7 | discovery_ledger 7 | framework/scripts/repurposing_view.py:4826; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:691 |
| Esperimento | 5 | discovery_ledger 5 | framework/scripts/repurposing_view.py:775; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:370 |
| Origine | 4 | discovery_ledger 1, full_text_queue 3 | framework/scripts/repurposing_view.py:4347; framework/scripts/repurposing_view.py:4351; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:1064; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:1204 |
| Ultimo aggiornamento | 1 | therapeutic_hypotheses_ledger 1 | framework/scripts/record_edit_bench.py:186 |
| Condizione di riapertura | 1 | therapeutic_hypotheses_ledger 1 | framework/scripts/repurposing_view.py:936; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:960 |
| Regola | 1 | discovery_ledger 1 | framework/scripts/repurposing_view.py:4460; framework/scripts/repurposing_view.py:4798; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:320; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:988 |
| Catena di ragionamento | 1 | discovery_ledger 1 | framework/scripts/repurposing_join.py:182 |
| Evidenza | 1 | discovery_ledger 1 | framework/scripts/repurposing_view.py:774; framework/scripts/repurposing_view.py:901; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:369; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:849 |
| Trasferibilità | 1 | discovery_ledger 1 | framework/scripts/repurposing_view.py:4300; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:1006 |
| Esito | 1 | full_text_queue 1 | framework/scripts/repurposing_view.py:4389; disease-models/wwox/research/drug_repurposing/view/i18n/ui_source.json:747 |
| Stato | 1 | full_text_queue 1 | framework/scripts/test_registry_records.py:807; framework/scripts/test_registry_records.py:1261; framework/scripts/test_registry_records.py:1262; framework/scripts/test_registry_records.py:1263; framework/scripts/registry_records.py:757 (+4) |

## B. Not read by any script found (free to translate by record-scoped edit)

| Key | Lines using it |
|---|---|
| Interconnessioni | 55 |
| Leva | 17 |
| Enunciato falsificabile | 17 |
| Evidenza PRO | 17 |
| Sicurezza (BLOCCO 1) | 16 |
| Destinazione dichiarata | 15 |
| Come è emerso | 15 |
| Traslabilità al modello di malattia | 13 |
| Riflessione di processo | 13 |
| Statement | 12 |
| Tempo-sensibilità | 11 |
| Esperimento minimo di falsificazione | 10 |
| Classificazione | 8 |
| Mappa ABC | 6 |
| il genotipo di riferimento | 6 |
| Falsifiable statement | 4 |
| Destinazione | 4 |
| Perché conta | 3 |
| Come sono emersi | 2 |
| Come è emersa | 2 |
| Generato da | 1 |
| Leve | 1 |
| Che cosa cambia | 1 |
| Che cosa NON cambia | 1 |
| Cosa resta | 1 |
| Nota d'onestà | 1 |
| Esperimento minimo che decide | 1 |
| La leva si sposta | 1 |
| Meccanismo — questo è il punto | 1 |
| Stato attivo | 1 |
| Traslabilità | 1 |
| Esperimento che decide | 1 |
| Esperimento più economico che ribalterebbe il verdetto | 1 |
| Statement causale, riscritto | 1 |
| Stato di acquisizione | 1 |
| Aggiorna | 1 |
| Il numero che conta | 1 |
| Metodo | 1 |
| Statement causale/metodologico | 1 |
| Supporta | 1 |
| Refuta/limita | 1 |
| LIMITI | 1 |
| 🔴 CORREZIONE ALLA FONTE | 1 |
| Perché conta per il modello | 1 |
| Fonte certificata | 1 |
| Lezione di processo, indipendente dal paper | 1 |
| Statement causale | 1 |
| Esperimento falsificante | 1 |
| Come biomarcatore | 1 |
| Statement epistemico | 1 |
| Qualità | 1 |
| INFERENZA — perché conta oltre questo paper | 1 |
| Il contesto | 1 |
| Esperimento discriminante / azione | 1 |
| Perché conta per il metodo, non solo per il fatto | 1 |
| Interconnessioni aggiunte | 1 |
| Cosa è A51 | 1 |
| Il meccanismo che spiega la prima riga è dichiarato | 1 |
| Cosa qualifica | 1 |
| Cosa regge | 1 |
| Che cosa la contraddizione NON è | 1 |
| Come è stato risolto | 1 |
| ⚠️ Nota di calibrazione | 1 |
| Il risultato che cambia il modello | 1 |
| Priorità alzata il 2026-08-04 | 1 |
| Priorità rivista 2026-08-06 | 1 |
| Nota di metodo | 1 |
| Nota di metodo, pagata sul campo | 1 |
| Perché non è stato riparato | 1 |
| Nota di sicurezza già chiusa | 1 |
| Perché conta più dei singoli titoli | 1 |
| Da recuperare | 1 |
| Che cosa manca | 1 |
| La distinzione che conta | 1 |
| Perché è il prossimo | 1 |
| Perché è stata aperta | 1 |
| Perché conta oltre questo paper | 1 |
| Due limiti, da tenere | 1 |
| Debito generato | 1 |
| Cosa è stato letto | 1 |
| Perché «prevalent» | 1 |
| Esito della domanda di apertura | 1 |
| È una review | 1 |
| Ambito, che è stretto | 1 |
| Perché vale più del dato murino | 1 |
| Ciò che la caratterizzazione È | 1 |
| Stato della voce | 1 |
