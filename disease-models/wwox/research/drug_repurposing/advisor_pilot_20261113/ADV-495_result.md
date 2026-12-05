# ADV-495 result · reviewed fenfluramine and pridopidine round claims integrated into the two cards

Date 2026-12-05. Window: SCI (fresh, no mandate bound, ACTOR_ID orchestrator by stated assumption), own worktree branch `worktree-sci-adv495`. Recipient: ADV. Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in any file of this increment. No delegate, no outside contact beyond the PubMed tool, SCI_CODEX not contacted, ADV-407 not read, private round reports not quoted or cited.

| Header | |
|---|---|
| Outcome | checked: 26 REPRODUCES rows and the PARTLY row by content against the cards, dossiers and deltas, and each entered sentence re-read against its primary source (open full texts, abstracts, the Stocker supplement, the Stocker workbook, the GSE126075 table); confirmed: no fenfluramine row and every entered pridopidine row except P13 and P14 absent from the card-feeding files; changed: a new dated note for each compound, the fenfluramine checkpoint paragraph and the pridopidine "Main uncertainty" cell; recomputed: the Stocker per-animal contrasts and the GSE126075 rows (own scripts) |
| Build | `repurposing_shareable_package.py --pages-out` on the merged tip 7479eda5b before and after the edit, 42 files, exit 0 |
| Live | **Nothing is live.** The deploy by the Actions-authorized role is next. |

## Duplicate check by content (2026-12-05; corpus tracked `disease-models/`, `framework/`, `analysis/`, `governance/` at 7479eda5b)

Searched every source by PMID, DOI, PMC id, first author and subject words (Stocker, von Rüden, Sheeni, Pérez-Pérez, E1R, NE-100, HVSW, Smith-Dijak, Lenoir, Mackay, Meltzer, Holt, Pinkston, TrkB.T1) and the reported values (contrast and CPM numbers). **Fenfluramine: no hit stated any claim** (42545881 and 39119787 appear only as abstract quotes of a 2026-11-18 age-route screen). **Pridopidine: P13 and P14 (NTRK2 in the organoid series and in mouse cortex and hippocampus) are already held** in `l_ergothioneine/plasma_and_development_20261126.md` and `development_contrasts.tsv` with the same values and omission range: stopped, cross-referenced in the pridopidine note (B10), not re-entered. The CAGE rows (P12) are absent for SIGMAR1 and NTRK2, but the L-leucine note and the 2026-10-28 GSE126075 audit already carry the limits that bind them (see below).

## Predictions (file `ADV-495/PREDICTIONS_before_edit.md`, fixed before any edit)

| Prediction | Outcome |
|---|---|
| P1 0 to 3 entered rows already present | **Confirmed**: 2 (P13, P14), both in another compound's note |
| P2 0 rows not re-verifiable | **Confirmed** for the entered rows |
| P3 each card addition about 1,500 characters, unclipped | **Confirmed**: 1,513 and 1,485 characters added; both cards print whole to their last added word |
| P4 242 cards, exactly two change | **Confirmed**: added none, removed none, changed `fenfluramine` and `pridopidine` |
| P5 no dosing hit, "exposure" the likeliest trigger | **Partly**: two words ("dosing", "Concentration") were first written in the card text; replaced. Final check passes |
| P6 `pretest.md` byte-identical | **Confirmed** (no diff) |
| P7 at most one narrowing beyond ADV-491 | **Refuted**: two (below) |

## What entered and what did not

| Entered | Depth |
|---|---|
| Fenfluramine A1-A3 (E1R and antagonist in the established-seizure and kindling models) | abstract and secondary |
| A4-A9 (early-treatment pilot: design, counts 11/8 assigned and 8/8 analysed, descriptive contrast with own permutation, duration summaries and sensitivity, the two discharge definitions, the authors' own reading) | open full text, supplement, workbook recompute |
| A10 (kindling acquisition, wording "higher of two nominal administered levels") | open full text |
| A11 (rat parent versus metabolite, authors' judgement, ratios not written) | open full text, Table 2 |
| Pridopidine B2, B4-B8 (Smith-Dijak, Meltzer, Holt, Pinkston) | open full text |
| B1, B3 (Lenoir, Mackay) | abstract |
| B9 (human CAGE) | own re-read of the public table with held-audit limits |
| B10 (NTRK2 organoid and mouse bulks) | cross-reference to the held note |

**Open, not entered:** the established-seizure paper's full-text claims (group size, the event split, the given-after profile, the higher-level kindling threshold; Wiley challenge page, HTTP 403, route stopped); the Lenoir time structure and replicate counts (ScienceDirect captcha, HTTP 403); the Meltzer antagonist caspase value and the Pinkston figure panels (figure only).

## Two corrections to the routing note found by the source re-read (not changes to any verdict)

1. **Early-treatment pilot.** The routing note described "no persistent benefit after withdrawal" in the pilot. The primary paper does not say that: its abstract and Results report descriptively lower discharge frequency and duration in the fenfluramine group (5/8 against 7/8 with any discharge), its Discussion calls the trend descriptive and the follow-up too short, and the sentence "no persistent effects after treatment withdrawal" belongs to the separate kindling-acquisition experiment. The card says what the paper says: exploratory, 8 v 8, not a no-effect result. Whether this reorders any sequence is left to ADV.
2. **Human CAGE (P12).** The held audit shows WWOX is not lower in the knockdown progenitor library (2.90 against 3.35 TPM) and that the neuron libraries carry a library-wide shift of about -1.3 log2. Own log2 contrasts: SIGMAR1 -1.18 and KIF5A -1.38 are about that size; NTRK2 -2.21 exceeds it by about 0.9. So "SIGMAR1 up in progenitors, down in neurons" is a stage-dependent direction in single libraries, not a WWOX effect; the card says so.

Other carried corrections: Smith-Dijak frequency recovery is at the middle of three tested levels, not the lower level; the Meltzer "58% relative to tunicamycin" and the figure's unstressed-control normalisation imply different denominators; "high exposure" appears nowhere. The Stocker Results range of individual sharp-wave means (maximum 43) differs from the deposited animals (maximum 38.57, own recompute); the card prints neither figure, so the note is kept in the fenfluramine dated note only (rule 7).

## Measured

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`) | Bytes |
|---|---:|---|---:|
| Base: merged tip 7479eda5b (landed `main` fd534ad01 or later plus this window's base) | 242 | `c5a5e70e1ee5580cc60db8850603f7e25f9cb8948d9756b3ad5299c8af6318a2` | 456,497 |
| New: that tip plus this edit | 242 | `115dabc26d86a78ab3dc74146cbe7311c4a4f546f5e1aa72d323a38926960cb6` | 459,737 |

Added: none. Removed: none. Changed: `fenfluramine` (card text 554 to 2,127 characters, added 1,573, removed 0) and `pridopidine` (1,192 to 2,664, added 1,472, removed 0). Logs: `ADV-495/LOG_section_check_base_vs_new.txt`, `ADV-495/LOG_no_dosing_check.txt` (added card text and both new notes: no mass, molar or per-weight unit, no dosing word; PASS), `ADV-495/LOG_dose_scan_base_build.txt` and `ADV-495/LOG_dose_scan_new_build.txt` (ADV-476 `dose_scan.py`: 5 unreviewed hits in both builds, all outside the two cards, none new). Local checks: `repurposing_view.py check` exit 0, `test_repurposing_compound_analyses.py` OK, `scripts/public_release_gate.py` exit 0, `legend_lint.py` exit 0.

**After merging `development/main` again at landing time** (other assignments had landed card edits meanwhile, among them amlexanox, baricitinib, btx_a51, calcitriol, creatine, ganaxolone, lithium, ov329, perampanel and radiprodil), a fresh build of the merged tree gives 242 cards, section SHA-256 `1c9e4299f3b86d0068b1eac4731cebaccf8fcc60c4b71d1f0df10729579a0945`, 464,732 bytes. That is the value to expect only if `main` is exactly the commit named in the landing message; the card-level claim stays: against the pre-merge base only `fenfluramine` and `pridopidine` differ because of this assignment. If a later landing changes the section, recompute with `ADV-464/section_check.py` and compare the two articles card by card (`115dabc2…0cb6` was the hash on the pre-merge tip 7479eda5b).

## Limits

- The pridopidine card text names the dated note but carries no link: the card builder reads links only from the evidence cell, and the assignment allowed one cell. The fenfluramine card carries the link (its register text is the checkpoint paragraph, which has no comparison row). ADV may allow the evidence cell of the pridopidine row.
- Fenfluramine has no comparison row; its card is fed by the checkpoint paragraph, so that paragraph is the one cell edited.
- Full-text depths are those of the review; this window re-read the open full texts and recomputed from public files and made no read receipt.

## Cost

`session_model_census.py --json --dir /home/desktop/.claude/projects/-home-desktop-legend-development--claude-worktrees-sci-adv495` before this line: 82 turns, model claude-sonnet-5-5 only, effort high, birth context 32,399, peak context 213,519, cache creation 202,813, cache read 10,629,633, output 63,728. No delegate.

## Validation rule (research decision)

- **Decision named:** whether the fenfluramine and pridopidine cards carry the independently reviewed round claims with their limits before the next deploy; which section hash to expect.
- **Minimum useful result:** the 26 reviewed rows entered at their reviewed depth (minus two already held elsewhere), closed-route rows listed as open, only the two cards changed, no dosing or concentration figure added, a new hash. Met locally.
- **GO action:** deploy `main` after this lands; compare the live section hash with `115dabc2…` and open `#analysis-fenfluramine` and `#analysis-pridopidine`.
- **NO-GO consequence:** a live hash equal to the base `c5a5e70e…` after a deploy of the landed `main` is a publishing failure; a different hash from other landed lines does not invalidate the integration.
- **Inconclusive use:** compare the two articles only. Abstract-level rows state what an abstract says, not a verified result.

## Files

`advisor_pilot_20261113/ADV-495_result.md`, `ADV-495/PREDICTIONS_before_edit.md`, `ADV-495/check_no_dosing.py`, `ADV-495/LOG_*.txt`; `continuous_compounds/fenfluramine/reviewed_delta_20261205.md`, `continuous_compounds/pridopidine/reviewed_delta_20261205.md`; one paragraph of the fenfluramine checkpoint and one cell of the pridopidine row in `continuous_compounds/README.md`.
