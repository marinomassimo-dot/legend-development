# ADV-740 result — does a dated bracket correct a clause and leave the number beside it?

Seat: HE (`plan`). Date: 2026-12-19. Measurement only; nothing corrected, no gate, no script landed (the extraction script stayed in the job's temporary folder). No figure was opened. No dose figure appears here.

## 1. Answer

**Rare in the corpus, concentrated in one batch, and the cause is the brief.** Eight of 175 dated correction brackets leave a number beside them that had a measured replacement; all eight are ADV-729's, all eight carry the same Figure 3B survival numbers, and none was found among the 152 brackets written before 2026-12-19. Inside ADV-729's own batch the rate is 8 of 20 (40 per cent). So tonight was one brief's defect, not a drift of the corpus; the mechanism (a brief that names the wording and not the numbers) is not specific to ADV-729, but this count gives no second case of it. Whether to turn "name every quantitative claim in the sentence you are correcting" into a standing line is ADV's call; the evidence for it is one batch, and its cost in this batch was eight records plus one unbracketed paragraph repaired in ADV-737 and ADV-738.

## 2. Population and counts

Definition. Living records: `.md` files under `registries/`, `analysis/`, `therapeutics/` and the top level of `research/` of the WWOX model (33 files carry at least one bracket); excluded are result and assignment files, commit candidates, dossiers, locator audits, the history file for the working model's retired text, structured data (jsonl, json, tsv) and the view pages. Bracket: a balanced «[…]» whose first 50 characters hold a date, at least 60 characters long, containing a correction word (withdrawn, superseded, corrected, replaced, narrowed, wrong, no longer, unsupported and similar). Beside a number: a quantitative token (percent, fold, days, n of m, p value, a tilde number, a decimal) in the sentence before the bracket or anywhere in its row or bullet, after removing dates, identifiers, PMIDs and claim numbers.

| step | count |
|---|---|
| dated correction brackets examined | **175** (in 33 files) |
| written before 2026-12-19 / on 2026-12-19 | 152 / 23 |
| of the 152, beside a number (sentence or row rule) | **106** |
| of the 106, number left unaddressed with a measured value existing | **0 found** |
| of the 23 dated today: ADV-729 batch / others (ADV-727 one, ADV-738 one, working-model S9 one) | 20 / 3 |
| of ADV-729's 20, beside a number **and** the number affected by the corrected clause **and** a measured value existed and was not carried | **8** |
| of ADV-729's 20, beside a number the correction does not touch | 5 |
| of ADV-729's 20, no number on the line, or the sentence was replaced in place with the measured numbers carried | 7 |
| beside a number nobody has re-measured (the honest case) | **0 found** in either group |

Reading of the 106 older brackets: about 45 correct the number or count itself (a stale locator total, a section reference, a corrected value); 20 or so more are the same kind in other registries; the rest correct a wording, a title, a quotation or a citation while a year, an n or a percentage in the row is a different claim that the correction does not affect. I read the sentence-level candidates (43) and row-level candidates (13) in context and the echo group (52) by its bracket headers; I did not read the 46 brackets that sit on lines with no quantitative token.

The eight (all ADV-729, all Figure 3B survival numbers «~90 d» or «~80%», «~75–80%»): mechanism map item 1 (fixed in ADV-737); dismech crosswalk L563, repair package L335, repair candidates L259, second pass L544 and L586 (fixed in ADV-738); `claim_registry_current.md` L224 (routed to the Orchestrator as ADV-739) and **L273**, the dose-ceiling premise bullet, whose clause «the one in vivo result in the corpus is ~80% survival to 300 days at the high dose» sits under a bracket about the wording «clearing a threshold». The measured value (76 to 77 percent) existed in the manifest since 2026-10-23 for all eight.

## 3. What the instrument could and could not see

The sentence rule alone found only 2 of the 8 known positives; the row rule found all 8. The older-bracket count of zero therefore rests on the row rule plus reading, and is a lower bound on a heuristic, not a proof: a number placed after the bracket in another cell, a quantity written in words, or a bracket nested in another bracket would be missed. Corrections written without brackets ("Dated note 2026-11-25 (ADV-265 …)" in the working model's dose bullet, the "[IT 2026-11-28 …]" form with no correction word) were not counted. Brackets are not uniform: the form «[date, batch, ADV-NNN: …]» exists in 23 places; the older corrections are a mix of "ref corrected" stamps, locator-total updates and wording corrections, which are not the same act.

## 4. Two things for ADV that this measurement turned up

1. **My ADV-737 list undercounted.** It named eight records and missed `claim_registry_current.md` L273 (bracketed, above) and four bare lines in three `tx007` files with no ADV-729 bracket and no note: `tx007_dose_challenge_20260922.md` L113, `tx007_dose_unit_forensics_20260922.md` L417, and `tx007_window_and_ceiling_20260921.md` L94 and L120 (the old ~90 d and ~80 % reading). The ADV-737 sweep grep required a vector-arm word on the same line, which these lines lack in places. Not corrected here by perimeter; the dated correction of the ADV-737 count in my own result file and the repair of those four lines are for ADV to assign.
2. **Where the hole sat.** The eight had nothing in common but the batch: six files (the mechanism map, the dismech crosswalk, the repair package, the repair candidates, the second pass and the claim registry) and two shapes (table row, bullet). A standing line would have caught them; so would a one-line check at landing that greps the corrected sentence's numbers in the bracket. The second is a script and was not built here.
