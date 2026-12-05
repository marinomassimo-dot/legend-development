# ADV-507 result (SCI window, 2026-12-05): baricitinib PDF label and ov329 title

Cost (session_model_census, own project folder, measured before this file was written): 21 turns, all claude-sonnet-5-5, effort high; peak context 60,374; cache read 1,006,157; output 7,840; no delegate used.

Predictions: `ADV-507/PREDICTIONS_before_build.md` (fixed before the builds). Explanation A (source-local) predicted; Explanation B (title reaches other views) predicted the view check to go stale or a third card to change.

## The two edits (nothing else)

1. `framework/scripts/repurposing_compound_analyses.py` line 10, `PDF_LABEL_NOTES["baricitinib"]`: from "version of 28 November 2026, not updated for the 2026-12-04 corrections" to "earlier version of the report, 28 November 2026". Baricitinib only; no PDF generated, no link removed.
2. `continuous_compounds/README.md` register row 118, title cell: from "OV329, persistent GABA aminotransferase inhibition and developmental GABA direction" to "OV329, GABA aminotransferase inhibition over time and developmental GABA direction". The question cell of the row is unchanged (it still asks whether inhibition persists; the word is a question there, not a claim in the title). No amount anywhere.

## Measured (base = build of landed main ac75026e7 with this window's merge; new = same tree plus the two edits; script `ADV-464/section_check.py`, log `ADV-507/LOG_section_check_base_vs_new.txt`)

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`) | Bytes |
|---|---|---|---|
| base (landed main) | 242 | `782ac38a4b2c939dd48dfd19cbc7e2e119bcbbd157092dd43159381cb0fc59a2` | 477,819 |
| new (this branch) | 242 | `be6e1e2c3c21c08e4d857c2638b400648ffe8fe1ce40463a8f6ae8eaef869d68` | 477,794 |

Card count 242 on the base tree `ac75026e7` (ADV-464 recorded 241 at 514eef6b4; the commit messages of ADV-493, ADV-495, ADV-500 and ADV-502 already state 242 cards; the one added card was not traced to a single commit here, and the count is the measured one of this build). Added none, removed none, **changed exactly `baricitinib` and `ov329`**.

Exact changed fragments (character-level diff inside each card, base to new):
- baricitinib, PDF anchor text: `Research report (PDF; version of 28 November 2026, not updated for the 2026-12-04 corrections)` becomes `Research report (PDF; earlier version of the report, 28 November 2026)`.
- ov329, `<p class="ca-strand">`: `persistent GABA aminotransferase inhibition and developmental GABA direction` becomes `GABA aminotransferase inhibition over time and developmental GABA direction` (the `<h4>` stays "OV329"; the old text appeared only in the strand line).

Other differences between the two Pages packages: only `manifest.json`, whose index.html entry carries the new bytes (5,614,948 to 5,614,923, minus 25, equal to the section byte change) and new sha256; the other 40 files are identical.

Checks:
- No-dosing: `ADV-476/dose_scan.py <new> --reviewed ADV-476/reviewed_nondosing.txt` gives `TOTAL unreviewed dosing hits: 0 | reviewed non-dosing hits: 5 | files scanned: 42` (same reviewed count as ADV-476's record).
- Generator tests: `framework/scripts/test_repurposing_compound_analyses.py` Ran 3 tests, OK.
- `repurposing_view.py check`: "view is current (full, it)" and "view is current (shareable, en)", exit 0, so the title does not feed another derived view (Explanation B rejected; A confirmed).

Expected live section hash after the Pages workflow is re-run from the commit that carries this result: `be6e1e2c…d68` if main has not moved the register or generator again; a later landing that touches a card changes it, and a build from the exact landed commit is the reference.

## Validation rule

- **Decision named:** whether the baricitinib and ov329 cards still carry the stale-PDF label and the "persistent" title at deploy.
- **Minimum useful result:** two edits, two changed cards, nothing else, hash given. Met.
- **GO action:** the role with Actions authorization re-runs the Pages workflow after this commit is on `main`; compare the live section hash with `be6e1e2c…` (or with a fresh local build of the landed commit).
- **NO-GO consequence:** if the live section keeps the old label or title the deploy did not take this commit.
- **Inconclusive use:** if the hash differs but only these two cards differ from a build of the landed commit, a later commit moved another card; compare with `ADV-464/section_check.py`.

Not claimed: nothing is live. The baricitinib PDF itself is still the 28 November file; regenerate/keep/remove remains the operator item of ADV-502.

## Landing note (2026-12-05)

Landed on `development/main` as `440d81743` (gate PASS on the exact SHA, verified by ls-remote; the landing lock merged other windows' commits first). A fresh build of that commit gives 242 cards and section SHA-256 `3d91ae5a95c2c32c204df770ed41b6d4abf7207ea8ccf8f7e97cb274cbccc28b` (480,363 bytes). Against this window's pre-merge build, only `diranersen`, `fenfluramine` and `pridopidine` differ (other assignments' cards); `baricitinib` and `ov329` are byte-identical to the build measured above, so the two edits survived the merge. The expected live hash is the one of the landed commit at deploy time, not `be6e1e2c…`, which is the hash before the merge.
