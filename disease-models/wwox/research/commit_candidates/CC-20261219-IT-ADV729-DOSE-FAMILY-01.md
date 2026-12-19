# COMMIT CANDIDATE — CC-20261219-IT-ADV729-DOSE-FAMILY-01

**Actor:** `orchestrator` (IT) · **Task:** ORCH-ROADMAP-IT59-20261119 (ADV-729, adjudicated by ADV; text drafted in ADV-723, repaired by ADV-726, follower list from ADV-728) · **Date:** 2026-12-19
**Target WM version:** `WM_v8.1` (MINOR increment, WM_v8.0 → WM_v8.1)
**Status:** PROPAGATED, applied in `BATCH_20261219_007` (see the disposition below)

> Public, disease-level, de-identified. No individual-level record, no dose, no concentration. Nothing here is medical advice. The vector arms are named LD and HD, as the paper names them.

## 1 · What and why
Two pieces, in this order. **(A) A false statement of the source.** Four editable living records say that no treated arm survives at the two Figure 2 doses of the AAV9 paper (PMID 42422765). The held text says the higher of the two was associated with rescue of lethality, and the paper's own persisted manifest has carried that correction since 2026-10-23. Part A corrects the four records and appends the correction to the two append-only places (the deep-dive manifest of PMID 42128308, entry 25, and the full-text receipt ledger, a linked `receipt_correction` event). **(B) The dose wording.** The working model, `CLAIM 011`, the mirror row and ten superseded records assert a threshold from two long-term arms (LD and HD). The source gives «dose-dependent» and, for survival, «a clear dose-response relationship», and the word «threshold» occurs nowhere in it; nothing between LD and HD was tested; the one lower dose followed long enough postponed death. The wording becomes a stated absence of data with two refused inferences. `CLAIM 011` moves from `flagged for review` to `in observation`. The C04 card and packet lose the sentence that lists body weight among the endpoints that are not dose-graded.

## 2 · Change class
**MINOR** (ADV's adjudication of ADV-723): claims modified, none created or reversed; WM_v8.0 → WM_v8.1. The WM header keeps a short «Previous update» line for the previous batch.

## 3 · Operations
Record-scoped (`batch_commit.py propagate`): `CLAIM 011` (one correction bracket for part A; Status, a pointer after the flag sentence, a pointer after «a step, not a gradient», the weight-leg note, two clauses in the PREMISE_TAG and the Extension); `working_model_current` (the AAV9 bullet and the dose-calibration bullet of BLOCK 1, the floor copy, mirror row 011, the BLOCK 3 AAV9 bullet and the TX-007 SAFETY 1 line; header and history). Direct edits, one dated line each: `discovery_ledger_current` (Interconnections of the entry that cites `CLAIM 011`, not record-scoped), the ten superseded analysis records, and four analysis rows for part A (including the second-pass DOSAGE row, which carries the same false statement and was listed by ADV only as superseded). Cards: `C04_aav9_endpoint_families` card and packet. Append-only: manifest `PMID42128308.json` entry 25 (`contradicts_locator` to entry 4, blind audit UNSUPPORTED), ledger event `FTR-20261219-42422765-01` (prior `FTR-20260810-42422765-03`). Derived, regenerated: pathograph, coverage, ranking, join, ten view pages, DEPLOY.md, shareable package.

## 4 · Evidence
`advisor_pilot_20261113/ADV-723_result.md` §§2-4 (drafted text), `ADV-726/ADV-726_result.md` (the five repairs), `ADV-728/` (follower table). Held text of PMID 42422765 re-read for every quoted sentence (text only; no photograph and no Figure 4B of any paper opened). One blind text-only audit by a `legend-delegate` on the Figure 2 clause (verdict UNSUPPORTED; its report: the text says the lower WPRE-free arm was insufficient, the WPRE-containing arm at the same dose gave survival comparable to wild type, the higher WPRE-free arm was associated with rescue of lethality; no follow-up window is stated).

## 5 · What this does NOT do
No claim created or reversed; the absence of a ceiling and the revival trigger of `CLAIM 011` are unchanged; the unreconciled P90 labelling of the supplement (text: LD did not survive to P90; supplement Figure S5 labels LD tissue at P90) stays a stated caveat; the K01 «mimic» direction-control repair is queued after this batch and does not ride in it; the ex-post Mirror consultation owed by batch 2 is recorded against its own record and does not gate this one. The receipt of the append-only ledger and the manifest entry 4 are not edited.

## 6 · Supersedes
`CC-20261120-ORCHESTRATOR-WM103-DOSE-WORDING-01` Part 2 (still PROPOSED): replaced by this candidate, so Part 2 is not left to be applied against the text that has since changed.

## BATCH DISPOSITION
**Status:** PROPAGATED in `BATCH_20261219_007` (2026-12-19, MINOR, `WM_v8.1`): operations as listed above; the append-only entries are the manifest entry 25 of PMID 42128308 and the ledger event `FTR-20261219-42422765-01`. Account: `advisor_pilot_20261113/ADV-729_result.md`.
