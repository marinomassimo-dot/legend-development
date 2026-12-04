# ADV-482 result · reviewed perampanel claims integrated into the card

Date 2026-12-04. Window: SCI (fresh, no mandate bound, ACTOR_ID orchestrator by stated assumption), own worktree branch `worktree-sci-adv482`. Recipient: ADV. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written in any file of this increment. No delegate, no outside contact beyond the PubMed tool, SCI_CODEX not contacted, ADV-407 not read, radiprodil not touched.

| Header | |
|---|---|
| Outcome | checked: each of the 11 REPRODUCES claims by content against the card, delta and kainate dossier, and PMIDs, DOIs and PMC ids re-resolved (PubMed); confirmed: 0 of 11 already present, 11 entered with depth; changed: the perampanel register cell and a new dated section 6 in the delta; recomputed: the Cacng8 contrast from the GSE215425 count table (own run) |
| Build | `repurposing_shareable_package.py --pages-out` on landed `main` b6a4b5ca9 before and after the edit (first also on 13818e5fc), 42 files each, exit 0 |
| Live | **Nothing is live.** The deploy by the Actions-authorized role is the next step. |

## Duplicate check by content (2026-12-04)

Searched the perampanel register cell, `continuous_compounds/perampanel/reviewed_delta_20261204.md`, `perampanel_kainate_20261123/` and the ADV-396 consolidated folder for each source by PMID, author and subject words (Ceolin, Mahadevan, Garand, Lee, Yang, Pampaloni, Banumurthy, Arnold, Cacng8, S940, UBP310, kynurenic, pedestal, γ-8). **No hit stated any of the 11 facts.** Neighbouring material that was left alone: PMID 22433907 appears only as a retrieval mention in ADV-396 ("slice work with unstated age") and as a conversion query; Yang 2020 appears in the AMPA comparison folder as an unread-beyond-abstract note; Garand 2019 and UBP310 sit on the pregabalin dossier (cross-referenced in the new row, not edited); LY3130481 and its card are the ES-481 card's (untouched). Not stopped.

## Predictions (file `ADV-482/PREDICTIONS_before_edit.md`; timing note inside)

| Prediction | Outcome |
|---|---|
| P1 0 of 11 already on the card | **Confirmed**: 0 of 11 |
| P2 all 11 enter, abstract-only ones with "abstract level" | **Confirmed**: 11 entered; the four abstract-only (Ceolin, Lee 2026, Yang, the Arnold preprint) carry the words on the card |
| P3 no source value copied except the Cacng8 log2 contrast | **Confirmed** for the card (largest figure: "at most 0.14 log2"); the delta prints the three signed contrasts, as its section 5a does for the same series |
| P4 Cacng8 reproduces | **Confirmed** (own rerun: parietal cortex +0.062, prefrontal cortex +0.097, hippocampus −0.140; a record of a run made before the file, not a prediction) |
| P5 241 cards, only perampanel differs, block unclipped | **Confirmed** (below) |
| P6 no unit or dosing string added | **Confirmed** (below) |

## What entered and what did not

| Entered (11 claims, 10 rows in the delta) | Depth |
|---|---|
| Ceolin 2012 (22433907): no perampanel effect on kainate or NMDA field responses in rat slices, set beside Taniguchi 2022 (35654603) "contrary to previous reports" | abstract level |
| Mahadevan 2014 (24910435), Fig. 5C: UBP310, no significant E_GABA difference, n = 5 recordings, not an equivalence test | full text |
| Garand 2019 (30570751), Fig. 1A–B: less negative mean E_GABA after UBP310, five cells; no text comparison made | figure only |
| Lee 2011 (21532577): NMDA receptor activity, KCC2 Ser940 dephosphorylation, loss of KCC2 function | full text |
| Lee 2026 (41866772) plus ILAE 2026 abstract book p. 179: timing depends on glutamate level and stimulation strength | abstract level |
| Yang 2020 (32901915): burst activity in inhibitory neurons and inhibitory input eliminated, amygdala 4-AP and kindling | abstract level |
| Banumurthy 2026 (DOI 10.1038/s41593-026-02414-w), Extended Data 1: kynurenic acid, input-dependent inhibition, analogy only | source data |
| Pampaloni 2021 (34348150), Fig. 5B and text (two claims, one row): charge and decay of the slow component; text and legend differ | full text and figure |
| Arnold preprint (DOI 10.64898/2026.11.10.765159): γ-8-dependent ligand human against mouse tissue, perampanel equal | abstract level, not peer reviewed |
| Cacng8 mRNA, P47T, three regions | own recompute from counts |

**Open, not entered (missing access):** the 3.4-fold native-versus-recombinant ratio of Taniguchi 2022 (full text behind a challenge page or barred XML in the review); the claimed text-versus-figure mismatch of Garand 2019 (figure side verified, Results text not reachable; PMC6418771 would settle it in one paragraph); Fig. 4 of Ceolin 2012, the supplement of Yang 2020 and the Arnold full text (not read).

**Rule 5 report (values not copied, none decided):** the card prints no measured in-vitro value for any of the new sources, so the following were not copied and stay at the figure, panel or sheet named in the delta: E_GABA and driving-force means (Garand Fig. 1; Lee 2011 Fig. 4b; Mahadevan Fig. 5A and its p), percent inhibition of kynurenic acid (Banumurthy Extended Data 1), the charge fold change and the time constants (Pampaloni Fig. 5B and text), and the glutamate levels, perampanel levels and latency changes in the Lee 2026 abstracts. Cases where the source's own abstract prints a perampanel level (Ceolin, Lee 2026) were handled by wording ("at the highest level tested") and are reported here for ADV's decision if a different treatment is wanted. Two small printed figures that are not drug values: n = 5 recordings (Mahadevan, Banumurthy) and the p printed in the Banumurthy sheet (in the delta only).

## Measured (script `ADV-464/section_check.py`, log `ADV-482/LOG_section_check_base_vs_new.txt`)

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`) | Bytes |
|---|---:|---|---:|
| Base: landed `main` b6a4b5ca9 (carries ADV-481), before my edits | 241 | `1e372c434b9bcf18f94fd5368d4d0963176f55d2a41965881cef8f4813a519fa` | 447,819 |
| New: that tip merged with my register cell and delta section 6 | 241 | `14ece331d14f64aaacd82446f2a4b697a386769a985408d3609aecadb835444e` | 450,749 |

Before ADV-481 landed (base 13818e5fc, hash `01f00132…999a`, the value ADV-475 recorded) the same edit gave `dcef77bc43cd0b8562f33af2b1bee55cbf9e8f786903fa4bd0fa32369200a66b`; the hash above supersedes it. The perampanel article is identical in both builds (3,357 to 6,285 characters of text).

Added: none. Removed: none. Changed: `perampanel` only; radiprodil unchanged. The perampanel card text grew from 3,357 to 6,285 characters (added 2,928, removed 0), is printed whole to its last added word ("…the order of the two comparisons stays.") and is followed by the next card's link row: no clip. Automated check (script `ADV-482/check_no_dosing.py`, log `ADV-482/LOG_no_dosing_check.txt`): no match for mg, mg/kg, µM, nM, mM, IC50, dose, dosing, dosage, concentration, exposure, titration, ppm, µg, ng/mL in the added card text, in the whole new card, or in the added delta lines. Local checks: `repurposing_view.py check` exit 0 (full/it and shareable/en current); `test_repurposing_compound_analyses.py` OK; `scripts/public_release_gate.py` exit 0.

**New section hash to expect after the deploy: `14ece331…444e`**, only if `main` carries nothing else that changes the section by then (ADV-476 edits other cards in parallel; recompute with `section_check.py` and compare card by card if it lands first).

## Limits

- Full-text, figure and source-data depths are those of the ADV-478 review; this window re-read the PubMed abstracts and recomputed one contrast and made no read receipt. The Banumurthy sheet's PF and CF labels are not expanded and its species and region are not stated: the paper's text was not read.
- The card block is long (the perampanel card nearly doubles). If the founder page needs a shorter card, the delta carries the full table and the card cell can be cut to its three headings without losing a limit: ADV's call.
- Numbers of animals for Garand and Mahadevan are not verified.

## Cost

`session_model_census.py --json --dir /home/desktop/.claude/projects/-home-desktop-legend-development--claude-worktrees-sci-adv482` before this line: 39 turns, model claude-sonnet-5-5 only (no mid-run change), effort high, birth context 32,524, peak context 127,629, cache creation 116,923, cache read 3,106,992, output 37,055. No delegate.

## Validation rule (research decision)

- **Decision named:** whether the perampanel card ships with the independently reviewed round claims and their limits before the next deploy; which section hash to expect.
- **Minimum useful result:** the 11 claims on the card at their reviewed depth, none of the open or NOT CHECKABLE rows entered, only perampanel changed, no dosing or concentration figure added, a new hash. Met locally.
- **GO action:** deploy `main` after this lands; compare the live section hash with `14ece331…` (or a fresh `repurposing_shareable_package.py --pages-out` build of the landed `main`) and open `#analysis-perampanel`.
- **NO-GO consequence:** a live hash equal to the base `1e372c43…` after a deploy of the landed `main` is a publishing failure; if ADV-476 or another line landed first, expect a different hash and compare card by card.
- **Inconclusive use:** a different hash from other landed lines does not invalidate the integration; recompare the perampanel article only. The abstract-level rows are statements of what an abstract says, not verified results.

## Files

`advisor_pilot_20261113/ADV-482_result.md`, `ADV-482/PREDICTIONS_before_edit.md`, `ADV-482/LOG_section_check_base_vs_new.txt`, `ADV-482/check_no_dosing.py`, `ADV-482/LOG_no_dosing_check.txt`; `continuous_compounds/perampanel/reviewed_delta_20261204.md` (new section 6); one cell of the perampanel row in `continuous_compounds/README.md`.
