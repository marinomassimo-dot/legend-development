# COMMIT CANDIDATE — CC-20261129-ORCHESTRATOR-IT45-RP052-01

**Actor:** `orchestrator` (IT, successor 45) · **Task:** ORCH-ROADMAP-IT59-20261119 (portfolio row RP-052, ADV agreement of 2026-11-29) · **Date:** 2026-11-29

> Public, disease-level, de-identified. Hypothesis level; nothing here is medical advice.

## 1 · CHANGE CLASS
**MINOR, no version bump.** Records `CLAIM 005` and `CLAIM 014`; two record-scoped operations (`ops_rp052_it45.json`). Dated qualifiers appended to existing sentences; no status, direction or working-model statement changes, `WM_v7.29` preserved.

| Record | Change |
|---|---|
| `CLAIM 005`, genotype relevance line | the lde rat sentence «GFAP e Iba1 sono ridotti» now says which readout is lower at which age |
| `CLAIM 014`, ages-and-tissues parenthesis | at PND 5: CNP area lower; MBP without measurable area or western band in either genotype, a few signals near white matter; GFAP protein significantly lower only at PND 15; Iba1 protein lower while Iba1-positive cells are not separated |

Outside the record-scoped files, by the ordinary route: a dated parenthesis in `analysis/mechanism_intervention_map.md`, row R-06 (Iba1-positive cells are not lower at PND 5).

Not edited: the IT6 P10 frozen card, packet and integrator note (history); `discovery_ledger_current.md` near the end («GFAP/Iba1 corticali sono ridotti, non attivati», no age and no readout named, true of the means at every age).

## 2 · Source
PMID 31340538, held XML and Figures 4 and 5 (hashes in the deep-dive manifest). Residual wording found by HE (RP-052) after the card J01 repair of 2026-11-28.

## 3 · Blind reader on the composed text (sonnet, effort high; sources only)
20 atoms: 18 supported, 1 contradicted, 1 incomplete, both in the `CLAIM 014` qualifier as first composed («MBP is not visible in either genotype»; no age exception for GFAP protein). Both were rewritten from the reader's locators (Figure 4A, 4B, 4E, 5E). The rewritten sentence was not read by a second blind reader.

## BATCH DISPOSITION — `BATCH_20261129_001`, append-only
**Verdict:** PROPAGATED (two claim records; working model `WM_v7.29` preserved)
**Status:** PROPAGATED by `batch_commit.py propagate`. MINOR.
