# COMMIT CANDIDATE — CC-20261207-ORCHESTRATOR-IT53-CLAIM028-01

**Actor:** `orchestrator` (IT, successor 53) · **Task:** ORCH-ROADMAP-IT59-20261119 (ADV approval of 2026-12-07) · **Date:** 2026-12-07 · **State:** NOT APPLIED. No `BATCH_COMMIT` while the translation branch (`worktree-it47-g01-it52q01-20261206`) is unlanded.

> Public, disease-level, de-identified. Hypothesis level; nothing here is medical advice.

## 1 · CHANGE CLASS
**MINOR, no version bump.** One record: `CLAIM 028`. Status stays `flagged for review` (ADV lifts it). No ranking, working-model statement or card changes.

| Record | Change | Kind |
|---|---|---|
| `CLAIM 028`, `Genotype/model relevance` and `Source` | replace «papers 207, 218, 206, 214» by identified, read groups (five clean, one partial after the second reader): PAPER 023, PAPER 031 with PAPER 061, PAPER 056, PAPER 102, PAPER 383, CORPUS P206 (PMID 15070730); keep the 2026-11-28 pointer as history | **edit** |
| `CLAIM 028`, `Wikilinks` | add the paper records above; leave `CORPUS P207`, `P214`, `P218` linked as history | **edit** |

## 2 · Sources
`drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/it_claim028_20261207/`: `PREREG_CLAIM028_IT_20261207.md` (rule fixed before reading), `delegate_blind/TABLE_D1_CLAIM028.md` (blind reader, sonnet, medium), `RESULT_CLAIM028_IT_20261207.md`.

## 3 · Proposed wording (English; the claim lines carry no new numbers)
«Inferred from the convergence of identified, read records in which one WWOX manipulation changes sign, loses its effect or is reduced with a partner or setting: PAPER 023 (oxygen and glucose condition, without insulin, text level), PAPER 031 and PAPER 061 (brain region; tissue), PAPER 056 (loss with the GSK3β-binding mutant L404A), PAPER 383 (stimulus: poly(I:C)), CORPUS P206 (Y33R and p73β) and, partly, PAPER 102 (c-Jun silencing and a JNK inhibitor reduce the rise without removing it). Five clean groups and one partial, two in neural cells; registry-linked sources, not a literature search.»

## 4 · Reader and checks
One blind reader (Results and figure legends only, no figure image). Decisive sentences of PAPER 031, 056, 383 and CORPUS P206 re-checked by IT in the extracted texts. Not re-checked: PAPER 102 cytokine direction, PAPER 023 numbers. The second reader ran on 2026-12-07 (RESULT, section Second reader): PAPER 102 downgraded to partial, PAPER 056 cited for L404A only; PAPER 023 and PAPER 383 remain text-level. No further reader is owed.

## 5 · Consumer
The two `CLAIM 028` lines above only. `RP-050` row text is ADV's to update. On landing the translation branch: apply the two edits through `batch_commit.py` with the record-scoped operations, regenerate dependants.

## BATCH DISPOSITION — `BATCH_20261218_001` (2026-12-18, ACTOR_ID `orchestrator`, MANUAL, mandate IT59, ADV-635), append-only

**Status:** PROPAGATED (MINOR, WM_v7.29 preserved)

Edits as written in the candidate; the wording of the candidate was applied through record-scoped replace-within, no status change.
