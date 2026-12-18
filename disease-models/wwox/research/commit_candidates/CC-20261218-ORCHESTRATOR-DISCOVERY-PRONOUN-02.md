# COMMIT CANDIDATE — CC-20261218-ORCHESTRATOR-DISCOVERY-PRONOUN-02

**Actor:** `orchestrator` (IT 58) · **Task:** ORCH-ROADMAP-IT59-20261119 (ADV-637, item found while reading the publication-gate REVIEW lines of the 2026-12-18 landings) · **Date:** 2026-12-18 · **State:** NOT APPLIED until `BATCH_20261218_002` writes its disposition below.

> Public, disease-level, de-identified. Nothing here is medical advice.

## 1 · CHANGE CLASS
**MINOR, no version bump.** Two words in two records of `discovery_ledger_current.md`; no claim, status or number changes. Same reason as `CC-20261218-ORCHESTRATOR-THERAPEUTIC-PRONOUN-01`: a gendered pronoun for the reference genotype points at one person, and this edition reasons about a genotype class.

| Record | Old (verbatim) | New |
|---|---|---|
| `DL-MECH-008` | `the Wnt axis is relevant for her; if partial residual function` | `the Wnt axis is relevant for the reference genotype; if partial residual function` |
| `DL-MECH-012` | `the inflammatory axis is relevant for her. Note:` | `the inflammatory axis is relevant for the reference genotype. Note:` |

The Italian originals read «rilevante per lei»; the translation kept the gender of «lei». The subject of both sentences is already the reference genotype.

## 2 · Consumer
None beyond the two records. Dependants to regenerate on landing: the pathograph surfaces (`pathograph.py --verify`), and any card or view copying either sentence (`copied_card_sentences.py`).

## BATCH DISPOSITION — `BATCH_20261218_002` (2026-12-18, ACTOR_ID `orchestrator`, MANUAL, mandate IT59, ADV-637), append-only

**Status:** PROPAGATED (MINOR, WM_v7.29 preserved)

Two record-scoped replace-within ops on `discovery_ledger_current.md` (`DL-MECH-008`, `DL-MECH-012`) exactly as in section 1; nothing else changed.
