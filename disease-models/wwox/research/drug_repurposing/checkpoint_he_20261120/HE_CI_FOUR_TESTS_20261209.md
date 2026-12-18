# HE record: the four red tests of the Public release gate (2026-12-09)

Assignment: ADV accepted HE option A on 2026-12-09. Limits: tests and expectations only; no scientific wording, ranking
data or card text; whatever protects scientific wording or a claim label goes back to ADV unchanged; SCI_CODEX is
neither edited nor woken. Reference genotype class only; not medical advice.

Before this work: 50 completed runs of the gate in 32 h 36 m, 50 failures (`ci_runs.py queue`, 2026-12-09 about 21:45Z).
Common origin of the four: the interface source became English on 2026-12-06 (`338b2aa5f`).

## Changed (one line per assertion)

- `framework/scripts/test_repurposing_view.py:test_goal_tiles_count_every_position_link` — `All {n} candidate-to-need links are counted` → `The {n} candidate–need links are all counted`; the page sentence (`goal_cross`) was reworded, the count checked is the same (49).

## Held for ADV, then approved ("yes ABC", 2026-12-09) and applied (`HE_CI_FOUR_TESTS_HELD_20261209.patch`)

Before the approval the four tests passed with the patch applied (run by name). On applying it, the views and the
shareable package were rebuilt: on the five shareable pages the only difference is the placeholder (23 occurrences per
page, Italian to the page language; in French the apostrophe is HTML-encoded). The full views did not change.

1. `test_repurposing_view.py:test_wording_fixes_hold`, protects scientific wording.
   - `before considering the hypothesis` → `before the hypothesis is considered`. Page text (`fam_C_txt`): "a neutral,
     mixed or unfavourable result must be clarified before the hypothesis is considered". It keeps counter-evidence
     ahead of the hypothesis.
   - `design a test` → `before a test can be designed`. Page text (`rk_gp_GU`, position `P1`): "a datum is missing
     before a test can be designed". It keeps the meaning of an abstention.
2. `test_ranking_it8.py:test_italian_orientation_is_complete`, protects two claim labels.
   - `Graduatoria provvisoria`, `non è consiglio medico`, `Gruppi di priorità`, `Elenco completo`, `Evoluzione` →
     `Provisional ranking`, `not medical advice`, `Priority groups`, `Complete list`, `Evolution`. The first two keep
     the ranking marked as provisional and as not medical advice; the other three are headings.
3. `view/shareable_sources.json`: **the test is right and the data is stale**, so this is not a test edit.
   `test_prose_policy_pairs_names_status_and_paths_are_gone` expects the policy's own `withheld_phrase`; 16
   replacement texts still quote it in Italian. This is IT's patch of 2026-12-07
   (`view_placeholder_it52_20261207/`, which counts 23 Italian placeholders on each shareable page). Applying it also
   needs the views (`--lang all`) and the shareable package rebuilt.

## Seen and not changed

**DEAD ASSERTION** (left as is on ADV's instruction): the `assertNotIn` list in `test_wording_fixes_hold` holds Italian phrases only. On an English source it cannot fail,
so those earlier wording fixes are currently unguarded. Writing the English equivalents is a wording decision.

## Outcome

Landed on `main` at `eb34037026d5c7a54eb8e09cbf6eadcf25012b33` (gate PASS). Public release gate run #3850: success.
Pages publication run #677: success; the served page answered 200 with 0 Italian placeholders and 23 English ones.
The gate listed 11 REVIEW findings on added lines, all on line 542 (the single data line of each rebuilt page); the
tree total stayed at 290.
