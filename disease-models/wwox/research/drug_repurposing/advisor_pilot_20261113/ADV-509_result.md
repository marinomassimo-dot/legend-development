# ADV-509 result: repair round on the fingolimod, stiripentol and relutrigine cards after ADV-505's blind reading

Date 2026-12-05. Window: SCI (fresh, no mandate bound, ACTOR_ID orchestrator by stated assumption), own worktree branch `worktree-sci-adv509`. Recipient: ADV. Research use only; not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in any file of this increment (levels are named by order only). No individual-level detail. No delegate used. No refusal by the auto-mode classifier occurred; one figure-image host returned HTTP 403 and that route was stopped (below).

| Header | |
|---|---|
| Outcome | **checked:** all 18 ADV-505 REPAIR items against the primary text (open full text from PMC for 10 papers (Zhang, Kartalou, FINGORETT, Brunello, Soder, Breton, Mistry, Berecki, Kahlig, Hawkins), PubMed record for Gu and for the 2026-04-25 date, registry API for NCT07010471, held tables for the stiripentol rows); **confirmed:** every ADV-505 source claim reproduces at the claim level; **changed:** the three register cells in `continuous_compounds/README.md` (3 lines) and a dated section appended to each of the three `reviewed_delta_20261205.md` notes; no frozen dossier, pretest, generator or other card touched |
| Source-of-truth caveat | the 18 items are ADV-505's, a window of the same model family; nothing was imported from it as a verdict: each sentence, number and quote was re-read in the primary text first (labels per item in the notes: REPRODUCED, plus one DIFFERENT NUMBER at F-1) |
| Build | `repurposing_view.py package --pages-out` before (HEAD 7e83adc68 = landed `main` incl. ADV-500, ADV-507) and after the edit: 42 files each, exit 0 |
| Live | **Nothing is live.** The deploy by the Actions-authorized role is next. |

## Predictions (`ADV-509/PREDICTIONS_before_reading.md`, fixed before any source was re-opened)

| Prediction | Outcome |
|---|---|
| P1 at least 15 of 18 re-verify at primary level, 0 to 3 differ in detail | **All 18 re-verify at the claim level; one detail differs:** the held fingolimod dossier's figure-read arm means (80.0 fingolimod, 81.1 stem cells) are in the reverse order of the Zhang text (about 81 and 80). Not settled here: the figure image sits behind HTTP 403 |
| P2 13 to 16 items settled, S-2, S-7, R-5 the likeliest "partly" | **16 settled, 1 partly (F-1), 1 not settled (R-5).** S-2 and S-7 settled (S-7 by a one-word fix, "Reopen on" to "Reopen for", that triggers the generator's own split; I had predicted a structure problem) |
| P3 242 cards, only the three change | **Held** |
| P4 no unreviewed dosing hit; the two linked dossiers are repository pointers, not package pages | **Held** (details below) |
| P5 the hash differs from `66f566d0...` | **Held**; and the base itself moved (below) |
| Counterexample to E1 (wording debt only): a primary text that supports "added" | **Did not occur.** Zhang's prose says "no obvious increase" and, in the Discussion, "did not obviously affect myelination" |
| E2 (a source itself misread) | **Found once, in a held dossier, not in a source:** the F-1 arm-order point |

## Measured

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`) | Bytes |
|---|---:|---|---:|
| Base: landed `main` 7e83adc68 (before the edit) | 242 | `3d91ae5a95c2c32c204df770ed41b6d4abf7207ea8ccf8f7e97cb274cbccc28b` | 480,363 |
| New: that tip plus this edit | 242 | `22b15400ec10b4115ead17447cda61e712330db1d80b1f6311f5dd4df01713a4` | 484,646 |

- ADV-464 `section_check.py` base against new: added `[]`, removed `[]`, **changed `['fingolimod', 'relutrigine', 'stiripentol']` only** (`ADV-509/LOG_section_check_base_vs_new.txt`).
- ADV-476 `dose_scan.py ... --reviewed reviewed_nondosing.txt` on the new build: **unreviewed dosing hits 0**, reviewed non-dosing hits 5, files scanned 42 (`LOG_dose_scan_new_build.txt`).
- ADV-500 `check_no_dosing.py` (added card text, whole new cards, the three dated notes): **digit-plus-unit hits 0 everywhere**. Its word pattern prints the word "exposure" twice in the added stiripentol text (the assignment asks for that limit "in plain words and no exposure figure") and the words dose, concentration and exposure in the disclaimer sentence of each note (as in the earlier notes); the script therefore prints `RESULT FAIL` on words alone. It counts no figure. Log: `LOG_no_dosing_check.txt`.
- `repurposing_view.py check`: "view is current (full, it)" and "(shareable, en)".
- Card text characters, base to new: fingolimod 2,705 to 4,181; stiripentol 2,055 to 3,615; relutrigine 2,281 to 3,499 (the whole text sits in the collapsed block; the visible lead is shorter on stiripentol than before).
- **Expected live section hash:** `22b15400...01713a4` if `main` has not moved in other card text; the base itself moved since ADV-505 (`66f566d0...` was for `f3f75a5b3`), so rebuild from the landed tip before comparing with the live page. The new hash differs from `66f566d0...` as predicted.

## Per-item state (18 items; each re-checked at the primary first; detail and locators in the dated sections of the three notes)

| Item | What was done | State |
|---|---|---|
| F-1 | Lead rewritten: healthy newborn mice, not WWOX, five litters per arm; "about 3 to 4 points above vehicle" with both numbers named (2.8 from figure-read means of the held dossier, about 4 from the percentages in the authors' text); "the authors report no obvious increase"; no single-arm figure-read number carried | **partly:** wording repaired; the 2.8 itself is not testable here (figure host HTTP 403, route stopped) and the dossier's arm order differs from the text by about one point |
| F-2 | Between-group contrast, 8 slices from three animals per APP/PS1 group, wild-type values 133.4 and 116.8 and "not significant" | settled |
| F-3 | Immunoassay association separated from the failed mass-spectrometry confirmation; "the round" dropped | settled |
| F-4 | N2A cells for dimerisation, rat embryonic cortical neurons for the other readouts | settled ("mouse" for N2A is the line's known origin, not stated by the paper) |
| F-5 | Concern limited to the post-injury state of excessive TrkB activation; "untested" outside it | settled (abstract depth, kept) |
| F-6 | Non-WWOX limit moved to the first sentence of the additions and into the lead; supplementary-panel limit added; MBP/NFH, first-sheath, active phosphate, late LTP glossed or replaced | settled |
| S-1 | "plausible, not established"; six mice per age, rounded-number reconstruction, no age-matched vehicle; independent laboratory protection only above the human range (no figure) | settled |
| S-2 | "was found", with query, date, 11 records, six tumour papers not opened at body depth, two second-hand reports unread | settled (my re-run of the query on 2026-12-05 returned the same 11 records and the same classes by title) |
| S-3 | Published online 2026-04-25 (received 2025-12-22, accepted 2026-04-16); the earlier note named as a search note; lactate part superseded, LDH part stands | settled |
| S-4 | Rat organotypic slice cultures; glucose lowered and lactate added; 13 slices from 5 animals without the blocker, 11 from 2 with it | settled |
| S-5 | Contrast defined; library counts 4 v 2 (organoids), 3 v 2 (hippocampus), 3 v 4 (cortex, sign changes on leave-one-out) | settled |
| S-6 | Gabra3/Gabra1, mouse, bulk rises and two nuclear pools fall, one pool per genotype | settled |
| S-7 | "Reopen on" changed to "Reopen for"; a one-sentence disposition opens the lead; the additions now sit in the collapsed block as on the other cards | settled (side effect: "What would move it forward" now shows the reopen sentence and the research question moves into the collapsed block) |
| R-1 | System (human NaV1.6, HEK-293), toxin-induced persistent current, "potency ratio, not a safety or therapeutic margin" | settled (peer-reviewed table, not a sponsor row) |
| R-2 | The 5.63 mV named as measured (13 cells from 5 animals against 40 from 15, postnatal days 13 to 17); the 20% lower peak named illustrative; relative terms; the Mistry preparation named | settled |
| R-3 | "Broader" removed; population stated (developmental and epileptic encephalopathy in general, ages 2 to 65 years); registry state re-fetched today and unchanged | settled |
| R-4 | Depolarising direction; peer-reviewed table named as the basis; sponsor slides introduced first with the HTTP 403 reason; "SEC" written out | settled |
| R-5 | Not changed | **not settled:** the strand line needs a new numbered row in the programme table (a scope decision, not wording); the repeat of the whole lead inside the collapsed block is the generator's design on every card |

## Reported without editing: the two linked dossiers

- **Are they in the Pages package?** No. The 42-file package holds no `.md` or `.tsv` beyond its own README, notice and comparison files. Each card links the dossier as a repository pointer: `https://github.com/marinomassimo-dot/legend-development/blob/main/disease-models/wwox/research/drug_repurposing/continuous_compounds/{fingolimod/development_and_disposition_20261127.md, relutrigine/state_selectivity_and_disposition_20261127.md}` (one link each in the rendered `index.html`). Whether that repository page is publicly readable was not tested.
- **What they print (counts only, no figure copied):** the relutrigine dossier carries 15 drug-level unit tokens on eight lines (11 to 15, 17, 19 and 33); the fingolimod dossier carries 7 on one line (22). `dose_scan.py` scans the package, not these files; neither path appears in the 81-line ADV-476 source scan output.
- **Options for ADV (not taken):** (a) leave as is; (b) a dated split or redaction of the figure-bearing lines in the two frozen dossiers (a decision on frozen files); (c) point the two card links at the reviewed-delta notes only, a one-line change in the same cells, which would also drop the strongest context from the card.

## Limits

- Zhang Fig. 3C was not read (HTTP 403 from the figure host on 2026-12-05; route stopped, no retry). F-1 is therefore partly settled.
- Gu is at abstract depth; Kartalou's supplementary panel was not read (stated on the card now); Deogracias has no body in PMC and no card number depends on it.
- The stiripentol "plausible" reading rests on the held reconstruction (`stiripentol/model_comparison.md`), which this window did not recompute; the Hawkins statement was read in the paper.
- The "mouse" label for N2A cells is not in the paper's text.
- Rows carry the depth of this window's re-read; no read receipt was made.

## Cost

`session_model_census.py --json --dir /home/desktop/.claude/projects/-home-desktop-legend-development--claude-worktrees-sci-adv509` before this line: 69 turns, model claude-sonnet-5-5 only, effort high, birth context 32,551, peak context 179,529, cache creation 168,823, cache read 7,634,923, output 50,682.

## Validation rule (research decision)

- **Decision named:** whether the fingolimod, stiripentol and relutrigine cards go to the deploy after a short blind check of the changed sentences; which section hash to expect.
- **Minimum useful result:** every one of the 18 items re-checked at the primary and a state per item; the three card sentences that overstated their sources repaired; exactly the three cards changed; no figure added: **met locally** (16 settled, 1 partly, 1 not settled).
- **GO action:** the short blind check reads the changed sentences of the three cards in the rebuilt package (the lead of each card, F-1, S-1, R-1, R-2), then deploy `main` after this lands and compare the live section hash with `22b15400...01713a4` (or the recomputed value if `main` has moved); decide the three options on the two linked dossiers; decide R-5 (a programme-table row for relutrigine) separately.
- **NO-GO consequence:** deploying the previous build (`66f566d0...`) leaves the three overstated lead sentences live (F-1 "added", S-1 "credible", R-2 "hypothetical").
- **Inconclusive use:** if the F-1 figure arm order matters to a decision, a figure-level re-read of Zhang Fig. 3C settles only the 2.8 and the arm labels, not the wording, which is already limited to what the text supports.

## Files in `ADV-509/`

`PREDICTIONS_before_reading.md`, `LOG_section_check_base_vs_new.txt`, `LOG_dose_scan_new_build.txt`, `LOG_no_dosing_check.txt`. Source files fetched for reading (PMC XML, registry JSON, PubMed XML) live outside git in the job tmp folder.
