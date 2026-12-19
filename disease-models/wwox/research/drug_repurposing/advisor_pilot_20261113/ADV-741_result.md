# ADV-741 result — four bare tx007 lines and the correction of my own ADV-737 count

Seat: HE (`plan`). Date: 2026-12-19. No gate, no script, no re-measurement. LD and HD only; no dose figure beyond what each file already prints.

**Verified before editing.** All four lines still read as listed and none carried a bracket or a K01 sweep note (three analysis files, last touched by older commits; `git log` shows no 2026-12-19 change). ADV-728 had classed all three files as `HISTORY_OR_DATED`, "pointer only if reused", so these bare lines were a decision of that classification, not a miss; the brief asked for brackets anyway and they were opened.

**The four brackets** (form of ADV-738; limited to the figures; the threshold wording and every other clause untouched; the manifest's 77-versus-79 spread stated and neither chosen; source `PMID42422765.json` entry 40, audited twice):

| line | cell that carries the numbers | bracket scope |
|---|---|---|
| `tx007_dose_challenge_20260922.md` L113 | first cell of the threshold row | «~90 d», «~80 %» |
| `tx007_dose_unit_forensics_20260922.md` L417 | second cell of row (b), «dead by ~90 d» | «~90 d» only |
| `tx007_window_and_ceiling_20260921.md` L94 | the GT-4 results cell | «~80 %», «dead by ~90 d» |
| `tx007_window_and_ceiling_20260921.md` L120 | HD row, which also covers the LD row L119 directly above it | «~90 days» (L119) and «~80 %» (L120) |

L119 was not on the list: the LD row of the same two-row table carries «~90 days» and cannot take a bracket between table rows, so the L120 bracket names both. That is a one-row extension of the perimeter.

**The correction of ADV-737.** A dated paragraph was appended to `ADV-737_result.md` saying what made the count short: one narrow layout (a phrase plus an arm word on the same line) against records written as table rows and bullets, the same sensitivity question as ADV-740's row-versus-sentence finding, and a single pass reported as complete.

**Still carrying the reading, not touched (outside the four lines):** `tx007_dose_challenge_20260922.md` L342 («the LD arm's ~90-day collapse»), `tx007_window_and_ceiling_20260921.md` L339, and `repurposing_early_benefit_20261020_scientist-b.md` L140 («survival is not rescued at all — death moves from about 20 to about 90 days»), all ADV-728 `HISTORY_OR_DATED` files; `claim_registry_current.md` L273 is ADV-739. **A different, older statement sits in the same files and is not a figure:** `tx007_window_and_ceiling_20260921.md` L93 (GT-3, «no WPRE-free arm survives») and L118 («no benefit — death at ~17–25 days»), and `tx007_dose_unit_forensics_20260922.md` L418 (c) («the 8E10 arm dead at ~17 d … still open»). They read against the held three-arm text of ADV-729 like the five false places that batch corrected. They were not corrected here by perimeter and ADV-728 had them as history.

**Checks.** The public-release precheck, lint, receipts and the gate ran at landing; `test_scientific_graph.py` was re-run for the analysis files it reads.
