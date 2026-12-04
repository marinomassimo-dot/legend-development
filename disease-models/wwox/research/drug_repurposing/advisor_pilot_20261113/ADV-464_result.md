# ADV-464 result · founder dashboard integration of reviewed SCI_CODEX analyses

Window: SCI (fresh, no mandate bound), own worktree branch `worktree-adv464-dashboard-integration`, 2026-12-04. Recipient: ADV. Research use only. Not medical advice. No dose, concentration or exposure figure appears in this folder.

**Cost (session_model_census.py --json on this window's project folder, taken before this file was written):** 65 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,180, peak context 167,774, cache read 7,031,041, output 49,133. No delegate was used.

**Status line for the 21:00 recap.** Part A: the two reviewed analyses that had no card (amlexanox, BTX-A51) are integrated in the repository and appear in a local Pages build (241 cards, section hash below). Not yet on the founder's live page until the content is on `main` **and** the deploy is re-run (Part B, separate, owner: the role holding Actions authorization). Residual: 8 reviewed deltas to existing cards and 30 closed dossiers on SCI_CODEX branches, each with an owner below.

## Predictions fixed before the build

File `ADV-464/PREDICTIONS_before_build.md`. Explanation A (integration gap) predicted: build of unmodified main reproduces the online hash; after the two dossiers the section has 241 cards, +2 exactly, nothing else changed. Explanation B (deploy only) predicted the opposite for a re-run. Counterexamples named in the file.

## Measured (script `ADV-464/section_check.py`, log `ADV-464/LOG_section_check_base_vs_new.txt`)

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`, UTF-8 bytes) | Bytes |
|---|---:|---|---:|
| `development/main` at 6eea84644, built here from a `git archive` copy | 239 | `25e41d5c7efe18c517794715c705efa24170be16f59b3f872d9dc04afebefc57` | 434,809 |
| This branch (two new dossiers, two checkpoint entries, two comparison rows) | 241 | `1531c6e736d396e1d4d7b5de798fc928574f32b891c0c469f70f122ab863ba73` | 437,953 |

Added card ids: `amlexanox`, `btx_a51`. Removed: none. Changed card bodies among the 239: none. The first row independently reproduces the hash Strategy Lead recorded for the online page: Explanation A confirmed, Explanation B (content already current) rejected. Local checks: `repurposing_view.py check` exit 0 (full/it and shareable/en current), `test_repurposing_compound_analyses.py` OK, `scripts/public_release_gate.py` exit 0 (only existing REVIEW notices in other files).

## What was integrated, by which path

Path used: the repository's own public route for compound content, the SCI_CODEX programme register `continuous_compounds/README.md` (checkpoint entries and the comparison table) plus one dossier per compound, which is the only input the card generator reads. It is not one of the four scientific current files, so no `BATCH_COMMIT` was involved or needed. Nothing here edits a ranking, a registry current file, the 3+3 count, the frozen RP-045 prediction or the sealed ADV-174/175 material.

| Card | Dossier | Review basis | Sources (public) | Limits stated on the card | Effect on decisions |
|---|---|---|---|---|---|
| amlexanox | `continuous_compounds/amlexanox/README.md` | producer replay plus Strategy Lead recomputation of S2 row 26, S3 row 4530 and Source Data Fig. 2a, both at targeted depth | Toledano 2024 (PMID 39174735), Iacomino 2020, ClinVar VCV000241105, Lima Cunha 2023 | no amlexanox value on the WWOX reporter row; pilot validation negative; reporter ≠ endogenous yield | conditional, nonsense-only, low organoid priority; experiment ordered RNA, then product, then function |
| btx_a51 | `continuous_compounds/btx_a51/README.md` | producer analyses plus Strategy Lead re-read of Fig. S7F–G and reagent | Steinberg 2026 Brain, phase I pharmacodynamics, Arbour 2009 | one clone, one differentiation, no treated wild-type arm, no patient line, denominator inconsistency in S7F | conditional benchmark; adds joint SOX2/NEUN absolute-count test |

Numbers carried into the dossiers were labelled by sheet, row and panel as in the sources (Toledano S2 row 26, S3 row 4530; Source Data Fig. 2a; Steinberg Fig. S7F–G). Replicate unit and species are stated beside them. BTX-A51 values are graphical readings. This window read no primary full text: it integrated two written verification records. No read receipt was issued for that reason.

## Checks before writing "not held" (roadmap clauses 1–5, applied)

- Amlexanox "no card": negative carries date 2026-12-04, query = card ids of the built section (239 and 241) and the register files; PMID 39174735 / DOI 10.1038/s41588-024-01878-5 / PMC11387191 resolved in the dossier.
- Diranersen "no card, no review": corpus = private loop folder names and text of the verification notes (grep, 2026-12-04), the card ids above and the research portfolio (one portfolio row mentions it; no analysis). Result: one producer round, no independent review. Not promoted.
- Duplicate check by content: grep of the repository for `MDT_3` / `MDT-3` outputs under `disease-models` found no consumer record of MDT_33 or MDT_35 before this work.

## Residuals and next owner of each

| Residual | Next owner | Older than 24 h? |
|---|---|---|
| Eight reviewed deltas to existing cards (MDT_26, 28–32, 34, and the peficitinib arm of MDT_29), listed in `ADV-464/COVERAGE_TABLE.md` §2 | GSK-3 deltas (MDT_28, MDT_34): the ADV-364 window. Perampanel/radiprodil/kainate (MDT_26, 31): ADV-396 line owner. Others: next SCI window chosen by ADV | MDT_26, 27 are from 2026-12-03 evening; the rest under 24 h |
| 171 of 174 campaign round folders with no independent review | listed, not promoted; ADV chooses which to send for review | no |
| 30 closed continuous-programme dossiers on the SCI_CODEX branch chain (11-29 to 12-02), no review record, branch tip carries an operator pause | the operator (the pause); then SCI_CODEX through its own landing path. Conflict note in `COVERAGE_TABLE.md` §4 | **yes, up to five days** |
| Deploy re-run and live-page check | the role with Actions authorization (operator or Strategy Lead), after this commit is on `main`: `ADV-464/PARTB_DEPLOY_NOTE.md` | the failed run is from 2026-12-03/04 |

## Validation rule (research decision: which reviewed analyses sit on the founder page)

- **Decision named:** whether the founder page can be called current for reviewed SCI_CODEX analyses, and whether the next deploy can make them readable.
- **Minimum useful result:** the live section contains the two new cards, readable, and its hash equals the locally built hash of the landed `main`.
- **GO action:** record the live hash and time in the 21:00 recap; the next owner then takes the eight deltas.
- **NO-GO consequence:** if the live hash still equals `25e41d5c…` after a deploy that ran on the new `main`, the failure is in publishing, not in content; Part B owner reads the run log.
- **Inconclusive use:** if a deploy is green but the live hash matches neither build, compare card ids with `section_check.py` before concluding anything.

## Files

`ADV-464/PREDICTIONS_before_build.md`, `COVERAGE_TABLE.md`, `PARTB_DEPLOY_NOTE.md`, `section_check.py`, `branches_readonly.py`, `LOG_section_check_base_vs_new.txt`; dossiers `continuous_compounds/amlexanox/`, `continuous_compounds/btx_a51/`; register edits in `continuous_compounds/README.md`. Private (not in git): `files/coordination/adv464_coverage_20261204/coverage_wooree_rounds.tsv`.

## Landing (added after the push)

Landed on `development/main` as 514eef6b4 (gate PASS on the exact SHA, verified by ls-remote). A fresh build from a `git archive` of that commit gives 241 cards and section SHA-256 `1531c6e736d396e1d4d7b5de798fc928574f32b891c0c469f70f122ab863ba73`, identical to the pre-push build (no added, removed or changed card ids). The live page is not yet updated: that needs the deploy in Part B.
