# Reconciliation of the 54 Aqeilan PMIDs — 2026-09-09

> **Verifiable, not transcribed.** Every column is derived from the ledger, the manifests, the task
> contracts and the candidate queue. The generator is versioned next to this file as
> [`data/2026-09-09_reconcile54.py`](data/2026-09-09_reconcile54.py) and its raw output as
> [`data/2026-09-09_reconcile54.json`](data/2026-09-09_reconcile54.json). Re-running the script
> regenerates the table; no value here was written by hand.

## 1 · The accounting, verified

| Set | State now | Number |
|---|---|---:|
| 31 excluded from the dispatch | `complete_fulltext_read` | **31** |
| 23 assigned | `complete_fulltext_read` | **19** |
| 23 assigned | `partial_fulltext_read` | **3** |
| 23 assigned | no receipt | **1** |
| | **total** | **54** |

31 + 19 + 3 + 1 = 54. The declaration holds.

**The 31 were not skipped: they were excluded by a gate that I re-verified.** The anti-duplication
gate of 2026-09-08 excluded them because they already carried a complete receipt, and the
check re-run today confirms that **none of the 31 lacks a complete read** — the exclusion
was correct, not an oversight.

## 2 · Why 24 receipts are not 24 papers

The ledger went from 130 to 154 events: **24 receipts appended today**. They do not correspond to 24 reads.

| | |
|---|---:|
| Receipts appended today | 24 |
| of which on studies of the list of 54 | 23 |
| of which on one study **outside the batch** | 1 |
| Unique studies of the 54 touched today | **22** |

The three differences, each with its reason:

- **One study outside the list.** `28373548`, the expression of concern on `16223882`, was read as a
  source in its own right and therefore required a receipt: reading a full text obliges one to attest it. It is not
  one of the 54 and is not counted among them.
- **One study with two receipts.** `31428585` carries `-01` and `-02`, the second a
  legitimate `receipt_correction`, not a second read.
- **One assigned study never touched.** `33914858`: the acquisition cascade was exhausted before
  any read, so no receipt exists and none should exist.

22 studies touched + 1 outside the batch = 23 unique studies; 23 studies + 1 correction = 24 receipts.

## 3 · Local availability of the surfaces

The column «Local evidence» is measured by `evidence_presence.py`, and for the 23 assigned it was not
measured separately because their surfaces were re-acquired during the reading itself.

For the 31 excluded the number is clear-cut: **248 artefacts declared, 248 ABSENT, 0 DIGEST_MISMATCH**.
The cause is structural and verified, not an omission: `files/` is in `.gitignore` and
`git ls-files files/` returns **0**, so not a single byte of evidence is ever versioned and every new
checkout starts without it. The verdict of the tool itself is «expected in a fresh checkout».

**Local absence does not mean the read never happened.** It means that that read, today, is not
re-verifiable here without re-acquiring. The two things are kept separate throughout this table and
no attestation was modified to make them coincide.

## 4 · Table by PMID

| PMID | Set | Actor | State before | State now | Receipts today | Manifest | Dossier | Local evidence | Drift flag | Candidates | Integrated |
|---|---|---|---|---|---|---|---|---|---|---:|---|
| `15070730` | 23 assigned | scientist-a | partial | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `16223882` | 23 assigned | scientist-c | none | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `18460020` | 23 assigned | scientist-c | none | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `18674750` | 23 assigned | scientist-b | partial | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `20146584` | 23 assigned | scientist-b | none | **partial** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `20530675` | 23 assigned | scientist-c | partial | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `21115974` | 23 assigned | scientist-c | none | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `21731849` | 23 assigned | scientist-c | none | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `24510053` | 23 assigned | scientist-a | none | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `25238781` | 23 assigned | scientist-b | none | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `25245215` | 23 assigned | scientist-b | none | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `25331887` | 23 assigned | scientist-a | partial | **partial** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `26499798` | 23 assigned | scientist-a | none | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `27551470` | 23 assigned | scientist-b | none | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `29724996` | 23 assigned | scientist-b | partial | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `30470736` | 23 assigned | scientist-b | none | **complete** | 1 | yes | yes | not measured (in batch 23) | - | — | no candidate |
| `31428585` | 23 assigned | scientist-a | none | **complete** | 2 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `33914858` | 23 assigned | scientist-a | none | **none** | 0 | NO | no | not measured (in batch 23) | - | — | no candidate |
| `33916893` | 23 assigned | scientist-a | partial | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `34268881` | 23 assigned | scientist-a | partial | **partial** | 1 | yes | yes | not measured (in batch 23) | - | 2 | no - queued for BATCH_COMMIT |
| `38355659` | 23 assigned | scientist-c | none | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `38499540` | 23 assigned | scientist-b | partial | **complete** | 1 | yes | yes | not measured (in batch 23) | - | — | no candidate |
| `41562193` | 23 assigned | scientist-c | partial | **complete** | 1 | yes | yes | not measured (in batch 23) | - | 1 | no - queued for BATCH_COMMIT |
| `17360458` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/5 | no | — | no candidate |
| `17575124` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/3 | no | — | no candidate |
| `18487609` | 31 excluded | - | complete | **complete** | 0 | yes | no | 0/17 | no | — | no candidate |
| `18974271` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/6 | no | — | no candidate |
| `21318118` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/4 | no | 1 | no - queued for BATCH_COMMIT |
| `22634283` | 31 excluded | - | complete | **complete** | 0 | yes | no | 0/10 | no | — | no candidate |
| `23254685` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/6 | no | — | no candidate |
| `23370280` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/8 | no | 1 | no - queued for BATCH_COMMIT |
| `24550385` | 31 excluded | - | complete | **complete** | 0 | yes | no | 0/9 | YES | — | no candidate |
| `24871327` | 31 excluded | - | complete | **complete** | 0 | yes | no | 0/7 | no | — | no candidate |
| `25012504` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/17 | no | 1 | no - queued for BATCH_COMMIT |
| `25491415` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/3 | no | — | no candidate |
| `26256646` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/5 | no | — | no candidate |
| `26675548` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/18 | no | 1 | no - queued for BATCH_COMMIT |
| `27308416` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/2 | no | — | no candidate |
| `27308504` | 31 excluded | - | complete | **complete** | 0 | yes | no | 0/4 | no | — | no candidate |
| `27550453` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/4 | no | 1 | no - queued for BATCH_COMMIT |
| `30082886` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/4 | no | 1 | no - queued for BATCH_COMMIT |
| `30370248` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/4 | no | 1 | no - queued for BATCH_COMMIT |
| `30755385` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/16 | no | — | no candidate |
| `31075076` | 31 excluded | - | complete | **complete** | 0 | yes | no | 0/2 | no | — | no candidate |
| `32300104` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/5 | no | 1 | no - queued for BATCH_COMMIT |
| `34634460` | 31 excluded | - | complete | **complete** | 0 | yes | no | 0/7 | no | — | no candidate |
| `34747138` | 31 excluded | - | complete | **complete** | 0 | yes | no | 0/10 | no | — | no candidate |
| `34831305` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/3 | no | 1 | no - queued for BATCH_COMMIT |
| `36572673` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/4 | no | 1 | no - queued for BATCH_COMMIT |
| `38182577` | 31 excluded | - | complete | **complete** | 0 | yes | no | 0/12 | no | — | no candidate |
| `41984841` | 31 excluded | - | complete | **complete** | 0 | yes | yes | 0/7 | no | 1 | no - queued for BATCH_COMMIT |
| `42128308` | 31 excluded | - | complete | **complete** | 0 | yes | no | 0/6 | YES | — | no candidate |
| `42397075` | 31 excluded | - | complete | **complete** | 0 | yes | no | 0/22 | no | — | no candidate |
| `42422765` | 31 excluded | - | complete | **complete** | 0 | yes | no | 0/18 | no | 1 | no - queued for BATCH_COMMIT |
**Legend.** «State before» = depth attested before 2026-09-09. «Local evidence» =
artefacts present / declared, measured only on the 31. «Drift flag» = outcome of
`manifest_flag_drift.py`, measured only on the 31. «Integrated» = presence of the candidate in the four
current files, not in the queue.

## 5 · Anomalies detected by the mechanical audit on the 31

| PMID | Anomaly | Nature |
|---|---|---|
| `24550385` | `multihop.performed: false -> true` with no note in the same edit | advisory: a question, not an accusation |
| `42128308` | `multihop.performed: false -> true` with a note in the same edit | advisory; whether the note concerns the flag is for a reader to judge |

29 of the 31 pass without findings. **A mechanical green is not proof of scientific correctness**: it says
that the declared flags did not improve without a trace of work, and nothing else.

## 6 · Integration state

**33 commit candidates** exist on the 54 PMIDs. None is integrated: the four scientific current files
move only through `BATCH_COMMIT`, which had not yet been run at the time of this
reconciliation. «Queued» and «integrated» remain distinct columns precisely so as not to confuse them.
