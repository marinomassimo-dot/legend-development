# ADV-558 — blind re-read, as rendered, of the 12 cards that ADV-554/555/556 changed (result)

Measured cost (session_model_census.py --json on this window's project folder, at writing): 60 turns, claude-sonnet-5-5, effort high, peak context 133,760 tokens, cache read 4.82 M, output 39.2 k; no delegate, no sub-agent call.
Window: SCI (orchestrator by stated assumption), no mandate bound, own worktree `sci-adv558`, main `32881245d` merged. Predictions committed before any card was opened: [`ADV-558_predictions.md`](ADV-558_predictions.md). No card, register, generator or test edited. No dose, regimen, concentration or exposure figure of any drug is written here (figures read in papers are described, not copied; a membrane potential and a cell count are not exposures).

**Breach of blindness, declared:** looking for the result format I read the head and section 3 of `ADV-555_result.md` (the three replaced phrases) and the head of `ADV-545_result.md`. So the verdicts for carisbamate, felbamate and fenfluramine are not fully blind as to *what changed*; their text was still read cold on the page. For lamotrigine and the eight Decision-box cards nothing of any delivery result was read; the ADV-554 and ADV-556 results were not opened at all.

## 1. Verdict in one block

No source-level fault on any of the 12 cards: every added clause says what its source says (bodies for 34634460, 43106051, 17980555, 28230232; abstracts for 16498613, 21824485, 14742679), and all eight Decision boxes are word for word the register label of their compound and contradict no found box. Two cards carry a wording fault that a repair introduced and that a cold reader reads differently from what was meant: **felbamate** (the repair removed who assumed the availability curve) and **fenfluramine** ("not in the paper" can be read as applying to the figshare deposit that the paper itself prints). Both are KIND A, one string each. Five further reader notes are optional (section 5). A further repair round is needed for two strings, not for a source re-check; after that the 12 cards can be called read as rendered.

## 2. What was read, and how

| Item | Value |
|---|---|
| Live page | https://marinomassimo-dot.github.io/legend-development/ fetched 2026-12-05, HTTP 200, 5,622,766 bytes; section `id="compound-analyses"` sha256 **a8cbe5ee471a64f22dc35601b2cbeb1b2c4d27d1dfe0e551c961ef2112eb04bf** (485,637 bytes) |
| Build from main `32881245d` | `repurposing_view.py package --pages-out` into an empty directory; section hash identical (same 485,637 bytes). So the live page is the build: nothing read here differs from main |
| How the cards were read | (a) the live section text, every card, as the page prints it (HTML to text, all fold contents); (b) a real Chromium (`/usr/bin/chromium-browser`, probe line 2, `TMPDIR` under `$HOME`) rendering of the 12 cards extracted from the live HTML with the page's own `<head>`/CSS into a standalone file, three screenshots viewed (cards 1-4, 5-8 and 9-12). Limit: in the standalone file I forced every "Evidence and scientific detail" fold open (live default is closed), and a first attempt to screenshot the full live page at `#analysis-clemastine` returned a blank page within the screenshot time budget, so the full page was not browser-rendered in this window. The page text and the 12 rendered cards agree |
| Register | `continuous_compounds/README.md` lines for each compound (labels; clemastine lines 338 and 702, dated by `git log -S`: line 702 label first present at `dc7635dfb` 2026-11-23, line 338 at `30f6b33b7` 2026-11-27) |
| Source bodies (efetch PMC / Europe PMC XML, read by pattern search) | PMID 34634460 (PMC8609180, Table 1 read cell by cell), 43106051 (PMC13815928), 17980555 (PMC2496957), 28230232 (PMC5386822) |
| Abstract only (efetch record with abstract, no body read) | 16498613 (no PMC record), 21824485, 14742679 |
| Not re-opened | 21770922 (carisbamate spasm study) and the felbamate/fenfluramine clauses that no repair touched, except where named below; ADV-545 had confirmed 21770922, 28230232 and 21824485 |
| Not acquired | the figshare dataset page and workbook (403 for the previous window; not retried, no workaround). The DOI redirect was read once without following it: HTTP 302 to a figshare article slug that carries the paper's exact title |

## 3. Predictions against outcome

| # | Prediction (P) | Outcome |
|---|---|---|
| 1 | Carisbamate wording fault (0.35) | **Refuted.** The sentence prints twice because the closed fold repeats the found paragraph and the reopen sentence under "Evidence and scientific detail", the same on every card that has a long found paragraph; both prints are identical, nothing diverges |
| 2 | Felbamate: "assumed" has no owner (0.4) | **Hit** (section 4.3) |
| 3 | Fenfluramine: source fault (0.15) / wording (0.3) | Source fault **refuted** (the DOI is the paper's own); wording **hit** (4.4) |
| 4 | Lamotrigine over-reads its abstract (0.3) | **Refuted** at source level; one relevance note (section 5, N1) |
| 5 | A Decision box contradicts its found box or register label (0.6; clemastine 0.5) | **Refuted for all eight**: each box equals the register label; clemastine's older-line phrase does not contradict the newer text |
| 6 | At least 2 cards need a KIND A fix, at most 1 a source-level fix (0.6) | **Hit**: 2 KIND A, 0 source-level |

Two explanations: E1 (referent drift) held for felbamate and, as scope drift of a parenthesis, for fenfluramine; E2 (label drift) was not found on any of the eight boxes. Counterexamples sought: for E1, carisbamate's "both levels lie inside the range" has its antecedent in the same paragraph (the clause stands); for E2, clemastine's box carries the older line's phrase and the body is still consistent with it.

## 4. Per card

Verdict labels: confirmed (the clause says what the source says) · wording fault · source fault · none. Origin of a fault: R = introduced by a repair, I = inherited.

### Group 1, added wording (KIND A)

**4.1 Lamotrigine (PMID 16498613, abstract only).** Clause: "In rat prefrontal-cortex slices, lamotrigine inhibited field-potential amplitude and propagation concentration-dependently". Abstract: "inhibited the amplitude and propagation of fEPSP and PrV in a concentration dependent manner" (rat PFC slice, multi-electrode dish). **Confirmed**; abstract depth stated on the card. Fault: none. Unit and species: rat slices; the card says so. See N1 (relevance of a presynaptic finding to a dendritic strand).

**4.2 Carisbamate (PMIDs 21770922 not re-opened, 28230232 body, 21824485 abstract).**
- "initial excitatory and inhibitory recruitment" is a reopen condition, not a result. The dentate study measured both evoked excitatory and evoked inhibitory currents (the abstract reports inhibitory currents unchanged), so naming both arms is supported. Printed twice: the "What would move it forward" box and the fold paragraph, identically. **Fault: none.**
- "Recombinant human CaV3.1 current (tsA-201 cells, six cells per level) fell by about 17% and 29% at the only two levels tested": body Fig. 6 legend: remaining current 83.2 ± 1.9% and 71.2 ± 4.2%, n = 6 each, paired t-test, two levels. **Confirmed.**
- "both levels lie inside the range tested in a rat dentate granule-cell synaptic study, over which evoked excitatory currents fell by about a fifth (abstract only)": the two CaV3.1 levels both lie within the range the abstract names (the higher one at its upper edge); the abstract states the 20% for evoked AMPA and NMDA currents over that range, without a per-level figure, which is exactly what the card says ("over which"). **Confirmed at abstract depth.**
- Reader note N2: the fold's "Research question" says "initial recruitment" while the reopen box says "initial excitatory and inhibitory recruitment".

**4.3 Felbamate (PMID 34634460 body; 14742679 abstract; 17980555 body).**
- Numbers in the added sentence reproduce from Table 1 of 34634460 (neuron-specific Wwox knockout, neocortical slices, mouse; unit = cell, animals listed): pyramidal resting potential knockout −73.62 mV (40 cells / 15 animals) against wild type −79.25 mV (13 / 5), asterisk "p < 0.05 as compared to S-WT"; interneurons knockout −71.52 (6 / 5) against pooled wild type and heterozygote −67.11 (5 / 4), no asterisk, knockout more negative (so "the other way" is right). **Confirmed.**
- "assumed availability curve ... not measured": the body of 34634460 has no paragraph on channel availability, inactivation or sodium channels (search on those words returned nothing), so the curve is indeed not the paper's. Own recompute of "about 93% against about 97%" with the card's stated midpoint and slope: 0.9346 and 0.9697. **Confirmed.**
- **Wording fault (R):** "so on an assumed availability curve (midpoint about -55 mV, slope about 7 mV; not measured)" no longer says who assumed it. A cold reader sits in a paragraph full of the paper's numbers and can read "assumed" as the authors' assumption. The next clause ("sensitivity arithmetic, not a measurement") does not name the author either. Passage: fold paragraph, felbamate, "Resting potential is a named confound ...".
- Other felbamate clauses read while there (not changed by a repair): "at one level in seven neurons" for 17980555 is right (felbamate was occluded by the NMDA antagonist in three neurons in one order and four in the reverse order, one felbamate level); the 14742679 statements match its abstract.

**4.4 Fenfluramine (PMID 43106051 body).**
- The identifier: the paper's Data Availability Statement prints exactly `https://doi.org/10.6084/m9.figshare.35002810`. The DOI resolves (HTTP 302) to a slug with the paper's title. **Identifier confirmed.**
- "sheet Seizure_parameter": the sheet name is not in the paper text (no hit) and the workbook was not acquired: **not testable here**. "gives p about 0.25": not reproduced here for the same reason; the paper reports only descriptive statistics ("only descriptive statistics were applied"), so the permutation test is indeed not the paper's.
- The count clauses the card carries, checked while there: HPD 5/8 treated against 7/8 vehicle and HVSW 6/8 against 7/8 are the abstract's; "six of eight ... against seven of eight" developed any epileptiform event and "three fenfluramine-treated animals did not develop HPDs" are in the body, so the card's "6 of 8 treated against 7 of 8 vehicle" (any event) and "5 of 8" (HPD) are right. Assignment 11 treated and 8 vehicle: the Methods give n = 11 and n = 8.
- **Wording fault (R):** "recomputed from the authors' deposited figshare workbook (doi ..., sheet Seizure_parameter; not in the paper), gives p about 0.25". The parenthesis ends with "not in the paper", which a reader attaches to the DOI and the sheet; but the paper prints the DOI. What is not in the paper is the test. Source-level fault: none.

### Group 2, new Decision boxes

All eight boxes were compared with (a) the register label in `continuous_compounds/README.md` and (b) the card's own found box.

| Card | Decision box as rendered | Register label (line) | Found box agrees? | Fault |
|---|---|---|---|---|
| acetylcysteine | "Parked for trial prioritization, retained as a mechanistic probe." | l. 704, identical | yes; the found box has no contrary sentence | none (N3: bare "trial prioritization") |
| cenobamate | "Parked for pediatric WWOX trial priority." | l. 576, identical | yes ("Retained for symptomatic circuit comparison" is a comparator role, not a trial priority) | none |
| dantrolene | "Parked for pediatric WWOX trial priority." | l. 582, identical | yes | none (N6) |
| ivabradine | "Parked for systemic WWOX trial priority." | l. 682, identical | yes | none at source; N4 ("systemic", no "pediatric") |
| bexicaserin | "Parked for pediatric WWOX trial prioritization." | l. 448, identical | yes, but the found box then opens with "no pediatric WWOX trial priority is assigned now": the same decision printed twice in two forms | display, N5 |
| sultiame | "No unselected pediatric WWOX trial is proposed now, and it is retained as a mechanistic comparator." | l. 590 first sentence, identical; the found box no longer repeats it | yes | none; N7 (the remaining first sentence is opaque) |
| sodium_dichloroacetate | "No unselected pediatric WWOX trial is proposed now, and it is retained as a PDK comparator." | l. 592 first sentence, identical | yes | none |
| clemastine | "Parked for trial prioritization." | l. 702 (2026-11-23, the older line), identical | see below | none; N3 |

**Clemastine, the case the brief named.** The card's found text and reopen sentence come from the newer line 338 ("Completed targeted follow-up: clemastine", 2026-11-27, "Clemastine stays a preclinical comparator"); the box carries the label of the older line 702. They do not contradict: line 338 never withdraws the parking, "preclinical comparator" is compatible with "parked for trial prioritization", and the reopen condition shown on the card is line 338's. The older line has a different reopen condition (functional improvement at measured attainable exposure and compatible glial survival) which the card does not show; a reader sees one reopen condition under a box whose own register line names another. That is a visible difference only for someone who opens the register, not a contradiction on the page. E2 is therefore not supported. The box, like acetylcysteine's, has no object (which trial), unlike its six siblings.

## 5. Reader notes (optional, none a fault of a repair unless marked)

- **N1 lamotrigine:** the card's only finding is an excitatory, presynaptically read effect on field potentials in rat slices (the abstract's own conclusion is a predominantly presynaptic action), while the strand is "dendritic HCN current and inhibitory recruitment". A reader cannot see what the sentence implies for that strand; the card does not say it is a competing explanation (presynaptic) rather than support. The register label also reads "WWOX pediatric", the six siblings "pediatric WWOX".
- **N2 carisbamate:** research question "initial recruitment" against reopen "initial excitatory and inhibitory recruitment".
- **N3 acetylcysteine, clemastine:** "Parked for trial prioritization" names no trial, unlike the other six boxes.
- **N4 ivabradine:** the dossier decision reads "Park systemic ivabradine for WWOX-specific pediatric trial prioritization" (`ivabradine/decision.md`, line 3); the register label shortens it to "systemic WWOX trial priority", losing "pediatric". The word "systemic" is deliberate, but unexplained on the card.
- **N5 bexicaserin:** Decision box and the first sentence of the found box state the same decision twice (display; the generator suppresses only an identical first sentence).
- **N6 dantrolene (not opened at source):** "the reported free CSF ratio exceeds the corresponding brain ratio by 2.82-fold" is a ratio of ratios; the card does not say so.
- **N7 sultiame (not opened at source):** "A low nominal sodium-current bath might be reachable under some adult transfer scenarios" does not say what is reached; a cold reader cannot tell what "bath" refers to.

## 6. Proposed repairs (nothing edited in this round)

KIND A (one string each, in `continuous_compounds/README.md`):

| Id | Card | Old | New | Why |
|---|---|---|---|---|
| R1 | felbamate | "so on an assumed availability curve (midpoint about -55 mV, slope about 7 mV; not measured)" | "so on an availability curve assumed here (midpoint about -55 mV, slope about 7 mV; not measured)" | restore the owner of the assumption |
| R2 | fenfluramine | "recomputed from the authors' deposited figshare workbook (doi 10.6084/m9.figshare.35002810, sheet Seizure_parameter; not in the paper), gives p about 0.25" | "recomputed from the authors' deposited figshare workbook (doi 10.6084/m9.figshare.35002810, sheet Seizure_parameter), gives p about 0.25; this test is not in the paper, which applied descriptive statistics only" | the paper prints the DOI; what is absent is the test |

Optional KIND A, lowest priority: O1 ivabradine label "Parked for pediatric WWOX trial priority of the systemic drug"; O2 carisbamate research question aligned to the reopen box; O3 acetylcysteine and clemastine labels gain "pediatric WWOX" (check each register line first; clemastine's older line carries its own reopen); O4 lamotrigine one clause saying the abstract's reading is presynaptic; O5 sultiame first remaining sentence rewritten from the dossier (needs its owner to open `sultiame/disposition`). KIND B (generator): treat a found-box first sentence that restates the register decision as the Decision box does (bexicaserin), only if more cards than one show it; carisbamate and felbamate show the same restatement but carry no box.

## 7. Limits

Page text of all 12 cards read; Chromium rendering of the 12 cards from the extracted page file, not of the whole page. Not re-derived: any figure on these cards that no repair touched, except where named. The fenfluramine permutation p and the workbook sheet are not testable without the dataset (403, not retried). A fault found only by a reader who opens the dossiers is outside this round by design.

## 8. Validation rule

- **Decision named:** whether a further repair round is needed on these 12 cards, and whether the page can be called read as rendered after the last repair.
- **Minimum useful result:** per card, a fault or none with the passage; reached for all 12.
- **GO (a further round):** apply R1 and R2 (two strings, KIND A), rebuild, run `section_check`/`card_compare`/dose scan, and re-read only those two cards; the optional notes can be bundled but need no source work.
- **NO-GO (no further round):** if R1 and R2 are judged not worth a build, the page stays correct at source level on all 12 cards; the residual risk is that "assumed" in felbamate and "not in the paper" in fenfluramine are read the wrong way.
- **Inconclusive:** not the case for any card; the only untestable item is the fenfluramine p value (dataset 403), already stated on the card as recomputed, and the use of an inconclusive state would be to leave that clause as is and record the 403.
