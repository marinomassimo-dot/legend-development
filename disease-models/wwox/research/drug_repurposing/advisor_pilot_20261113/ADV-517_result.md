# ADV-517 result: repair round on the fingolimod, stiripentol and relutrigine cards after ADV-512

Window: SCI fresh window, own worktree `worktree-sci-adv517`, 2026-12-05. No mandate bound, none touched. No delegate used. Research use only; not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in this record, in the card text or in the dated notes; sources that print such figures were read by targeted search only and are described by class. No individual-level detail. No link on any card was edited. No card outside the three was changed. No classifier or safeguard refusal occurred. The one 403 (the figure host for Zhang Fig. 3C) was recorded by ADV-509 and ADV-512 and was not retried.

## Headline

| item | result |
|---|---|
| Base | landed `main` `98f9de272` (contains ADV-512 and the ADV-514 perampanel repair): 42 files, **242 cards**, section SHA-256 `076a044ccfffa9ba2828717da9c6940e0d66493836f31a6eb4ef28110f088a6d`, 488,815 bytes (the ADV-512 value `22b15400…` is the build before the perampanel repair; the base moved, the three cards did not) |
| After the repair | 42 files, **242 cards**, section SHA-256 `8192dea6fdcd0ed58aec7018078534f0288a04de9a7f1470e3f8af6780a0cec8`, 490,536 bytes. `section_check.py`: added `[]`, removed `[]`, changed `['fingolimod', 'relutrigine', 'stiripentol']` **only**. Valid for a `main` that contains this change and no other change to a card or its register text; if `main` moves in other card text, rebuild first |
| Dosing check | `dose_scan.py --reviewed reviewed_nondosing.txt` on the new build: **unreviewed dosing hits 0**, reviewed non-dosing hits 5 (same as the base), 42 files; the three dated notes carry 0 drug-level unit tokens by the same count as ADV-512. `repurposing_view.py check`: view current (full, it) and (shareable, en) |
| The five that matter most | F-B1 settled (the figure number is gone; the card keeps only the authors' text and says the figure reading is unresolved); F-6 settled ("active phosphate" gone, S1P and first-sheath explained); R-B1 settled (sign and both replicate counts on the card); R-B2 settled; R-B4 settled (two plain clauses, after re-reading the registry record) |
| Not settled | **R-5** (relutrigine strand line and Research question line): needs a new numbered programme row, a scope decision; report only, as the assignment says |
| Page-wide phrasing | counted below, not edited |
| Nothing is claimed live | this is a local build of the working tree; the deploy is ADV's and the operator's |

## Predictions against outcome (file written before any source: `ADV-517/PREDICTIONS_before_reading.md`)

| prediction | outcome |
|---|---|
| Two explanations for the 2.8: (E1) the dossier swapped the two single arms, (E2) the dossier labels are right and the text is loose; prediction E1, text order stands, figure stays behind 403 | **E1 favoured by the text, not proved by the figure.** The Results text reads "~81% and 80% ... in mice treated with FTY720 or NSCs alone, respectively" with PBS "up to 77%"; the dossier's reading (80.0 fingolimod, 81.1 stem cells) is the reverse. The text alone does not rule out E2 (a loose text), which is why the card now says the figure reading could not be settled instead of saying the dossier is wrong. Counterexample sought (a sentence giving stem cells first): not found |
| P1 at least 8 of the 9 text items re-check as written | **9 of 9** re-check against the sources I could open; S-B2 (direction of the threshold) rests on the held reconstruction, which I did not recompute |
| P2 the 5.63 mV counts and sign hold | **held**: knockout -73.62 against control -79.25 (knockout more depolarised); N cells/animals 40/15 and 13/5 (Breton 2021 Table 1) |
| P3 registry record has an eligibility section the card need not restate | **held**: inclusion and exclusion lists exist; inclusion names no gene; the card now says only that, plus that it makes no statement about who could take part |
| P4 R-5 report only; F-1 and R-2 settle by the F-B1 and R-B1 edits | **held** |
| P5 page-wide count agrees with ADV-512 within a few cards | **missed**: my count of cards containing the bare string "defer pediatric" is 60, not 42 (below). The difference is the counting method, which ADV-512 did not state; the whole-card count of the five wordings is given beside its method |
| P6 section_check shows exactly the three cards; 242 cards; 0 unreviewed dosing hits | **held** |

## Per-item state

| item | state | what the card now says, and the source |
|---|---|---|
| F-B1 | **settled** | "about 4 percentage points higher with fingolimod alone than with vehicle (about 81% against up to 77%, as printed in the authors' text; five litters per arm)"; "no obvious increase for either single treatment"; the only test is the co-treatment group against each single arm (p < 0.05, authors' text); the figure reading has the two single arms in the opposite order, could not be settled (figure host 403, route stopped) and is not used. Zhang 2019 (PMID 30804753, PMC6371042), Results on Fig. 3 and Fig. 3C legend; species mouse, unit litters |
| F-B2 | **settled** | programme row 128: "At verified exposure to the active phosphorylated metabolite"; strand "central sphingosine-1-phosphate (S1P) signaling and first-sheath (first myelin wrap) function" |
| F-B3 | **settled** | "treated for one to two months starting at 5 to 6 months of age"; preprint "a recovery of the same readout (treatment from 7 months, tested at 9)". Kartalou 2020 (PMID 33255764); Kalecky preprint (PMID 39868189): "significant recovery of LTP in CA3-CA1" |
| F-B4 | **settled** | both comparators printed: 76% and 45% with the wild-type treatment change subtracted, 85% and 41% against untreated wild type; the authors call the Mecp2 rescue complete and the Cdkl5 rescue partial. Patnaik 2020 (PMID 32349283), Figs. 4G and 5G, cultured mouse cortical neurons, unit neurons within cultures |
| S-B1 | **settled** | "the LDH-activity part is unchanged so far, because the two second-hand reports of a brain LDH change have not been read at source" |
| S-B2 | **settled** | "monotherapy rise in the heat-seizure threshold" |
| S-B3 | **settled (optional item, applied)** | limit first (no concurrent vehicle arm, so a change over time cannot be separated from a drug effect); "the LDH action is one the authors take from earlier reports and did not assay". Ashley 2026 (PMID 42035056), 5 male APP/PS1 mice |
| S-B4 | **settled** | one sentence: stiripentol is reported to act on GABA-A receptors and to inhibit LDH; the transcript results ask whether WWOX loss changes the targets of each; neither tests the drug. The optional glioblastoma-cell lead (PMID 42035940, abstract: LDH inhibition "moderate but not potent") is in the dated note only, not on the card |
| R-B1 | **settled** | "5.63 mV difference in resting membrane potential, the knockout neurons being more depolarised (40 cells from 15 animals against 13 cells from 5 animals ...)"; "10 neurons at each age" for the Mistry preparation; "membrane" so it does not collide with block "at rest". Breton 2021 (PMID 34634460) Table 1, mouse layer II/III pyramidal neurons, unit cells (animals beside); Mistry 2014 (PMID 24434335) Table 4 |
| R-B2 | **settled** | "a different channel and a disease variant, not a WWOX result, kept because a sponsor-slide claim about variant classes could not be checked" (the claim is in the dated note's own sponsor-slide row) |
| R-B3 | **settled** | "persistent (late) current" at first use, "persistent current", "persistent-to-peak ratio" and "absolute persistent-current charge" after; the two-fold arm "a fit whose maximal block is 75%". Kahlig 2022 (PMID 35037706) Table 1 |
| R-B4 | **settled** | "the inclusion lines of that record name no gene. This card makes no statement about who could take part." NCT07010471 API v2, fetched 2026-12-05 (active, not recruiting; updated 2026-08-04; no "WWOX" anywhere in the record) |
| F-1, R-2 (ADV-505) | **settled** | by F-B1 and R-B1 |
| R-5 | **not settled; report** | relutrigine has no numbered row in the programme table; a new row (number, strand title, research question) is a scope decision for ADV |

Where I did not take ADV-512's table at face value: the Mecp2 and Cdkl5 sources were re-read for the 85% and 41% (the unsubtracted values and the authors' own words) and the registry record was re-fetched. Not re-read: the stiripentol held reconstruction and the LDHA/LDHB and Gabra tables (carried from ADV-512, which carried them from held derived tables).

## Page-wide phrasing (counted, not edited)

Method (stated because it explains the difference from ADV-512's 42): on the built `index.html` (242 cards), visible text of each whole card after stripping markup; the string is searched once per card. Same figures hold for the register paragraphs in `continuous_compounds/README.md` (240 bold paragraphs; I did not trace the register lines of the other 2 of the 242 cards).

| wording | cards |
|---|---|
| contains "WWOX trial priority" in any form | **58** (57 as "pediatric WWOX trial priority") |
| "defer pediatric WWOX trial priority" | 31 |
| "Parked for pediatric WWOX trial priority" | 6 |
| "Park for pediatric WWOX trial priority" | 5 |
| "Park pediatric WWOX trial priority" | 8 |
| "Deferred for pediatric WWOX trial priority" | 2 |
| bare "defer pediatric" followed by another noun ("WWOX priority" 16, "WWOX study priority" 5, "WWOX intervention priority" 2, and four singletons) | 60 cards contain "defer pediatric" in total, 31 of them with "WWOX trial priority"; the breakdown by noun above sums to 58, so two occurrences are not classified (my pattern cut them), not traced |
| "Parked for" (any continuation: 10 "pediatric", 5 "an unselected pediatric") | 15 |
| "Park for" | 10 |
| of the three repaired cards | relutrigine ("defer pediatric WWOX trial priority") and stiripentol ("Parked for pediatric WWOX trial priority"); fingolimod does not use it |

**What can be misread.** "Parked for pediatric WWOX trial priority" and "Park for ..." read, to a lay visitor, as "set aside for a pediatric WWOX trial", that is, reserved for it; the intended meaning is the opposite ("no trial priority is assigned now"). "Defer ... trial priority" is clearer but still grammatical in both directions. 58 cards carry the "trial priority" wording and every one of them also carries a Retain/Reopen sentence, so a visitor can read the disposition, but only if they read to the end.

**Proposed wording (one line, page-wide, for ADV and the operator to decide).** Replace every form by: "No pediatric WWOX trial priority is assigned now." keeping the "Retain ..." and "Reopen ..." sentences as they are. A mechanical replacement of the five forms touches 58 cards (and the 2 other wordings with another noun, "WWOX priority" and similar, would need a hand check); it is a generator or register change, not a card repair, so it was not made here. The three repaired cards would need no other change.

## What changed, where

- `continuous_compounds/README.md`: row 128 (title and question), the fingolimod, relutrigine and stiripentol paragraphs only (18 replacements, each asserted to match exactly once).
- Dated additions, appended after the existing text of `fingolimod/`, `stiripentol/` and `relutrigine/reviewed_delta_20261205.md` (history not edited).
- This record and `ADV-517/` (predictions, section check log, dose scan log).
- No generator, link, other card, mandate file or Codex dossier touched.

## Cost

`session_model_census.py --json --dir /home/desktop/.claude/projects/-home-desktop-legend-development--claude-worktrees-sci-adv517`, run before this record was written: 58 turns, model claude-sonnet-5-5 only, effort high, birth context 32,484, peak context 135,727, cache creation 125,021, cache read 5,115,192, output 36,451; no delegate (a few turns follow for the landing and the message to ADV).

## Validation rule

| element | content |
|---|---|
| decision named | whether the three cards go to the deploy with these repairs; the expected live section hash |
| minimum useful result | every REPAIR item re-checked against its source first, every plain wording or limit fix applied, the three changed cards and only those, a no-dosing check, per-item state: **met** (R-5 reported, as agreed) |
| GO action | deploy `main` at or after the landing commit of this change; compare the live compound-analyses section SHA-256 with `8192dea6fdcd0ed58aec7018078534f0288a04de9a7f1470e3f8af6780a0cec8` (rebuild first with `repurposing_view.py package --pages-out <empty dir>` and `ADV-464/section_check.py` if `main` moved in other card text); decide separately the linked-dossier options and the page-wide phrasing |
| NO-GO consequence | the previous build stays live; the fingolimod lead then keeps the "2.8 from means read from a figure" number that may count one measurement twice |
| inconclusive use | the figure image (Zhang Fig. 3C) is the only thing that settles the 2.8; the card no longer depends on it |
