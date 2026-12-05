# ADV-515 result: duplicated register paragraph in the collapsed detail block

Window: SCI (no mandate), own worktree `worktree-sci-adv515`, base = landed main `b660043b7` (the commit that carries the assignment). Date 2026-12-05.
Predictions: `ADV-515/PREDICTIONS_before_build.md`, fixed before any build or card measurement. Logs and scripts: `ADV-515/`.
Cost: see the census line at the end of this file.

## Decision named
Whether the Compound Analyses section is deployed with the register paragraph printed twice on about a hundred cards, with the duplicate removed, or with an option left to the operator.

## Answer in one paragraph
**Defect on 92 cards, intended content on 8; the generator now prints the collapsed paragraph only when it holds a sentence that no visible box shows.** 92 cards move (section 242 cards before and after). Every removed sentence is still on its card: 0 sentences lost. The section hash moves for the whole section.

## Measured (base = build of `b660043b7`, generator unchanged; new = same tree plus the two-line generator change and one test)
| Item | Value |
|---|---|
| Cards | 242 base, 242 new; none added or removed |
| ADV-511 condition (no comparison-table row, register paragraph has a "Reopen for/when/if" sentence) | **100** on `b660043b7`, not 99. At ADV-511's base `97c4948e0` the same counter gives 99 (count from the generator's card data, `ADV-515/count_by_generator.py`); the extra card is `stiripentol`, whose 2026-12-05 register lead gained a Reopen sentence after that base. So 99 reproduces at the base ADV-511 used and 100 on landed main |
| Collapsed paragraph present, base | 170 cards: 100 without a "Why it matters" box (the ADV-511 population) and 70 with one |
| Collapsed paragraph present, new | 78 cards: 8 + 70 |
| Cards changed | **92**, all 92 differ from base only by the removed collapsed paragraph (exact string test) |
| Removed sentences absent from the remaining card text | **0** cards |
| Section SHA-256, base | `86a708df48fc4f48b848df782e51b449c084729addc4164d5746e56bc3563e3e` (486,824 bytes) |
| Section SHA-256, new | `88906dfab4886d12fdc1fe62680a15e917f590ea193fb64e800d533c7e59478f` (450,981 bytes) |
| dose_scan (`ADV-476/dose_scan.py`, reviewed list) on the new package | `TOTAL unreviewed dosing hits: 0 | reviewed non-dosing hits: 5 | files scanned: 42` |

## Step 1: classification of the 100 (by sentence, against the rest of the same card)
Comparator defined first: a sentence of the collapsed paragraph counts as present elsewhere when it occurs verbatim in the text of the same card outside that paragraph (the two visible boxes, strand, role, research question, link labels). Sentences are split with the generator's own rule.

| Class | Cards | Detail |
|---|---|---|
| Identical: every sentence is already in a visible box | **92** | the paragraph is "What the analysis found" followed by the single Reopen sentence shown as "What would move it forward" |
| Text partly different | **8** | `betaine`, `dantrolene`, `fingolimod`, `nicotinamide`, `relutrigine`, `stiripentol`, `vigabatrin`, `zinc_acetate`: the paragraph carries sentences after the first Reopen sentence that no box shows (1 sentence on five of them; 8 on `fingolimod`, 5 on `relutrigine`, 6 on `stiripentol`, the long 2026-12-05 source-reviewed additions) |
| Text not present elsewhere on the card | **0** of the 100 | |

The other population (70 cards that do have a "Why it matters" box, from a comparison-table row) is not a duplication: for 69 the register paragraph is not on the card anywhere else, and for the 70th (`beta_alanine`) one sentence is shared and four are not. Those 70 are unchanged.

Prediction check: I predicted few pure duplicates (10 to 25) and a majority partly different. **Wrong in direction: 92 of 100 are pure duplicates, 8 partly different.** The cause is that most Reopen texts in the register are a single sentence, and that sentence is exactly what the third box prints. I predicted the intended design to be a collapsed copy; see step 2.

## Step 2: intent
- The code before the 2026-11-27 commit `eb67a37d2` printed the whole register paragraph visibly on every card and put only the research question and links in the collapsed block. That commit (empty message body, no comment) re-organised the card into three boxes and moved the full paragraph into the collapsed block, with the rule `summary = result if why or reopen else ""`.
- That rule is itself a duplicate-avoidance rule: when the paragraph has no Reopen sentence, the "What the analysis found" box already holds the whole paragraph, and the generator does **not** repeat it. A consistent "collapsed full-text copy for every reader" design would have printed the paragraph on those cards too; it does not (`or reopen` is the guard). So the author's evident intent is: collapse the paragraph only when it holds more than the boxes show.
- The guard is a proxy: it tests "a Reopen sentence exists", which is true when the paragraph is longer than the boxes, but also when the Reopen text is exactly one sentence, which the third box prints in full. The 92 are the cases where the proxy is wrong by the author's own rule.
- No test covers the collapsed paragraph (before this change no test asserted on the collapsed paragraph; `grep` for `<details>` and the block's title in `framework/scripts/test_*.py` finds nothing).
- The collapsed block is also relied upon as the place for long additions: the stiripentol reviewed delta (`continuous_compounds/stiripentol/reviewed_delta_20261205.md`, item S-7) deliberately edited a Reopen marker so the generator would put the additions "in the collapsed Evidence and scientific detail block". That is the 8 partly different cards, and it is why removing the whole paragraph on all 100 would have lost register text.
- What I could not establish: the author's explicit statement. The conclusion rests on the code, the empty commit message and the editors' later use. If the operator wants a collapsed full-text copy everywhere, that is a different design and would have to print the paragraph on the cards without a Reopen sentence as well (the cards without a Reopen sentence; I did not count them).

## Step 3: the change
`framework/scripts/repurposing_compound_analyses.py`, `render_card`: the collapsed paragraph is printed when the old condition holds and at least one of its sentences is not in the text of the visible boxes (three lines of code and a comment). Test `test_collapsed_paragraph_repeats_only_text_the_boxes_do_not_show` in `framework/scripts/test_repurposing_compound_analyses.py`: a rationale plus one Reopen sentence is printed once; a second sentence keeps the paragraph complete; no Reopen sentence is unchanged. No register text, card text, CSS or other generator behaviour was touched.

Sentence-safety by construction (a paragraph is suppressed only when all its sentences are in visible boxes) and by automated comparison (`ADV-515/compare_removed.py`, log `ADV-515/LOG_compare_removed.txt`): 92 changed cards, 92 differ only by that paragraph, 0 with a removed sentence absent from the new card.

Changed cards (92): every card of the 100 except the 8 listed above.

## Section hash and live comparison
The section hash moves for the whole section: base `86a708df…` to new `88906dfa…`. These two values are from builds of one tree, and the live page's expected hash is the one of the commit that lands with this change, plus whatever other assignments land before the Pages workflow runs. A build of the exact landed commit is the reference (`repurposing_view.py package --pages-out <empty dir>` then `ADV-464/section_check.py`).

## Checks
- Generator tests: `test_repurposing_compound_analyses.py` 4 tests OK (3 before).
- `repurposing_view.py check`: exit 0, "view is current" for full/it, shareable/en (the lines printed; run on the tree with the generator change).
- `test_repurposing_view.py` (full suite, about 25 minutes under load): the process exited, but the unittest summary line ("Ran N tests ... OK") was not captured; the last captured lines are the output of a deliberately bad fixture inside the suite (`bad.html`, line 946, a forbidden-name self-test). I did not rerun it. No test in `test_repurposing_view*.py` or any other `test_repurposing_*.py` references the compound-analyses section, its cards or its classes (grep), so the generator change is covered by the compound-analyses suite above; treat the full-suite result as NOT CONFIRMED by this window.
- Classifier note: my first run of the classifier on the new build read the "Research question" paragraph as the collapsed paragraph (169 instead of 78); fixed in `classify.py` before any number above was taken. The base counts were not affected (a summary paragraph precedes the question paragraph whenever both exist).

## Validation rule
- **Decision:** deploy with the duplicate removed, as is, or leave a design choice to the operator.
- **Minimum useful result:** the number of duplicate cards and the proof that no sentence is lost: 92 duplicates, 0 sentences lost.
- **GO action:** after the landing, the role with Actions authorization re-runs the Pages workflow and compares the live section hash with a fresh build of the landed commit; open `#analysis-ov329` and one of the eight kept cards (for example `#analysis-stiripentol`) and confirm the first has no repeated paragraph and the second still shows the additions in the collapsed block.
- **NO-GO consequence:** revert this commit's generator and test hunks; the section returns to `86a708df…` for the same tree and 92 cards show the paragraph twice again. No data is lost either way.
- **Inconclusive use:** if the live hash differs from a build of the landed commit, compare the two with `ADV-464/section_check.py`; only cards moved by other landings should differ.

## Cost (session_model_census.py --json, this window's own project folder, taken before landing)
68 turns, all `claude-sonnet-5-5` (no mid-run change), effort high; peak context 110,074 tokens, first-turn context 32,035; cache read 5,348,841, cache creation 99,368, output 35,471 tokens. No delegate was used; no spend; no outside contact.

## After merging development/main before landing
A fresh build of the merged tree (this change plus other windows' landings up to the merge) gives 242 cards and section SHA-256 `9b52191f3ad6f026d2aea05584628252bdfa16ea2bc4cd0a96a9618f0091180d` (454,693 bytes). Against this window's own new build, 7 cards differ (including `diranersen`), which came with the merge and are not part of this change; `repurposing_view.py check` is current and the compound-analyses suite passes (4 tests) on the merged tree. The reference for the live comparison is a build of the exact landed commit, not either hash above.
