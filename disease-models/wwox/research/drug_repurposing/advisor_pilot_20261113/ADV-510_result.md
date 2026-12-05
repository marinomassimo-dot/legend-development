# ADV-510 result: second blind reading of the fenfluramine, pridopidine and diranersen cards after the ADV-504 repairs

Window: SCI, 2026-12-05, own worktree `worktree-sci-adv510`. Measured cost (`session_model_census.py --json`, before the final commit): one transcript, claude-sonnet-5-5, 57 turns, effort high, peak context 146 038 tokens, cache read 4 622 627, cache creation 135 333, output 49 187; no delegate. Research use only; nothing here is medical advice. No dose, regimen, concentration or exposure figure of any drug is written in this record or its folder (source figures were read for verification only). No edit was made to any card or file other than this record and `ADV-510/`. No mandate bound; no delegate used; no outside contact (public PMC XML and one PubMed metadata record were read; one public workbook already held locally by the ADV-499 job was re-run through the ADV-499 script).

## Decision, validation rule

- **Decision changed by this result:** whether the three cards go to the deploy as they are; how links to repository files with exposure figures are treated; the expected live section hash.
- **Minimum useful result:** the three cards read cold before any record, every number of the three cards against its primary record, every remaining finding with exact sentence and exact fix. Reached, with the limits stated under "Not re-opened".
- **Recommendation:** a short repair round on the five items marked must below (F2, F4, P2, P6, D1) before the deploy. Nothing on the three cards is a dosing, availability or treatment claim, and no printed number fails against its primary record, so deploying as is would not be unsafe; but two of the five (F2, P2) are ambiguities **introduced or left by the ADV-499/ADV-504 repairs themselves**, which is the pattern earlier rounds showed.
- **GO action (repair round):** apply items F2, F4, P2, P6, D1 (must) and, as ADV decides, the should and opt items to `continuous_compounds/README.md` lines 668, 804, 811 (card text only; line 306 untouched), rebuild, `section_check.py` (expect three changed cards), `dose_scan.py`, then `repurposing_view.py check`; the expected hash changes.
- **NO-GO consequence (deploy as is):** the live section sha256 is `3d91ae5a95c2c32c204df770ed41b6d4abf7207ea8ccf8f7e97cb274cbccc28b`, 480 363 bytes, 242 cards (matches the ADV-507 landing note, section `3d91ae5a`); the open items stay on the cards.
- **Inconclusive use:** if the live hash differs from the one above, run `ADV-464/section_check.py` between the live page and the build named here before concluding anything.

## Build (landed main, named commit)

- Built from `main` tip **8aa9574a2** (contains ADV-504 landing e88ab9037 and ADV-507 landing; `development/main` fetched at the start, nothing newer): `framework/scripts/repurposing_view.py package --pages-out <empty dir>` → "Audited Pages publication with 42 files". (Note: `--pages-out` is refused together with `--no-write`.)
- Section `compound-analyses`: sha256 `3d91ae5a95c2c32c204df770ed41b6d4abf7207ea8ccf8f7e97cb274cbccc28b`, 480 363 bytes, **242 cards**.
- Previous build = main before ADV-504 (**7c8a0d880**, second parent of e88ab9037), built from a `git archive` copy: sha256 `782ac38a4b2c939dd48dfd19cbc7e2e119bcbbd157092dd43159381cb0fc59a2`, 477 819 bytes, 242 cards. `section_check.py base new`: added none, removed none, **changed: baricitinib, diranersen, fenfluramine, ov329, pridopidine**. The five are the three ADV-504 cards plus the two ADV-507 cards (baricitinib, ov329; ADV-507 landed after ADV-504, commit 2f2d6dada). So **only the three cards differ among the ADV-504 repairs**; the other two differences are ADV-507's.
- `dose_scan.py <pages-out> --reviewed ADV-476/reviewed_nondosing.txt`: **0 unreviewed dosing hits**, 5 reviewed non-dosing, 42 files. `repurposing_view.py check` not run: no receipt or card was added by this window.

## Predictions versus outcome (`ADV-510/PREDICTIONS_before_build.md`)

| Prediction | Outcome |
|---|---|
| 2 of 3 cards still carry a REPAIR item; all clean about 25% | **Wrong direction of error: 3 of 3** carry at least one REPAIR item (must/should items: fenfluramine 2/4, pridopidine 2/3, diranersen 1/1; see Part C) |
| about 1 in 4 that a number fails | **No printed number fails** (0 of the 13 rows I opened); two comparator omissions beside numbers (F4, F6) |
| 242 cards; three cards changed | 242; three ADV-504 cards plus two ADV-507 cards (explained) |
| dose scan 0 unreviewed | confirmed |
| decision.md classified as repository file with exposure figures | confirmed, and **the same is true of the cards' other linked files, section-wide** (Part C) |

## Part A (written first)

`ADV-510/PART_A_blind_reading.md` (with `rendered_cards/*.txt`, the exact text of the three cards as extracted by `extract_card.py`). The file was written before ADV-499, any ADV-504 material, any delta, register row, source or linked file was opened; it was committed (2f52a0340) after the first sources had been opened, so the commit is not a timestamp proof; the file content is. **What I had seen before writing it:** the assignment text, the standing-method bullets, the method lines of ADV-464/ADV-476 (build and scan commands, no card text) and the three rendered cards.

## Part B: numbers against primary records (open depth by me)

Retrieval: PMC efetch XML with `<body>` for PMC13815928, PMC13525583, PMC13768944, PMC6532531, PMC13116552, PMC6726422, PMC13446085; PubMed record for PMID 39119787 (abstract). Replicate unit and species beside each number.

| Card number | Primary record | Unit, species | Result |
|---|---|---|---|
| 11 treated and 8 vehicle assigned, 8 and 8 analysed | Stocker (PMC13815928) Methods group sizes; Results 3.2 "eight animals"; workbook (see below) | animal, male mouse | REPRODUCED. The reason three treated animals are not analysed is in the workbook, not the paper's main text |
| HPD in 7 of 8 vehicle and 5 of 8 treated | Results 3.2 "one vehicle-treated animal and three fenfluramine-treated animals did not develop HPDs" | animal, mouse | REPRODUCED (vehicle 8 minus 1, treated 8 minus 3) |
| 6 of 8 treated had any epileptiform event | Results 3.2 "six of eight (75%) ... seven of eight (88%) in the vehicle group" | animal, mouse | REPRODUCED; **the card omits the comparator 7 of 8 vehicle** (F6) |
| about a quarter when the highest control animal is left out; any other single animal within about a quarter | workbook `Seizure_parameter` via ADV-499 `stocker_stats.py` re-run in this window: ratio 0.264 (ID-41), others 0.95 to 1.21 (vehicle) and 0.93 to 1.26 (treated) | animal means, 8 and 8 | REPRODUCED (a repeat of the ADV-499 script on the same file, not an independent derivation) |
| exact permutation p about 0.25 | same run: 3 240 of 12 870 labellings, p = 0.2517 | animal means | REPRODUCED (same caveat) |
| kindling: no overall treatment effect; some single days higher in the higher group; post-kindling thresholds unchanged; 11 | von Rüden (PMC13525583) 3.4 and Fig. 5 caption "Animal numbers: n = 11" | animal, NMRI mouse | REPRODUCED; **source comparator is "as compared to vehicle-treated mice"; the card leaves it out** (F4) |
| established-seizure kainate: fenfluramine reduced frequency and cumulative duration; E1R no effect; antagonist given first prolonged the effect | PMID 39119787 abstract (Epilepsia 2024, DOI 10.1111/epi.18037) | mouse, abstract depth | REPRODUCED ("enhanced and prolonged" in the source; the card says prolonged) |
| rat electroshock: metabolite contribution unlikely important; its levels low relative to parent | Sheeni (PMC13768944) Discussion | rat | REPRODUCED |
| pridopidine level dependence: amplitude all three, frequency only the middle one | Smith-Dijak (PMC6532531) Discussion | cultured YAC128 mouse cortical neurons, cells within batches | REPRODUCED |
| ALS iPSC progenitors, 3 independent differentiations, protection rose across three levels, antagonist weakened potential and caspase | Meltzer (PMC13116552) 2.4 and 2.5: viability and potential rises at three levels; antagonist reduces potential gain and reverses caspase effect | human iPSC progenitors, one sporadic line | REPRODUCED |
| nearly 90% of cortical-astrocyte Ntrk2 transcript, P28, mouse, PMID 31433295 | Holt (PMC6726422) Results: "nearly 90% of all Ntrk2 expression in cortical astrocytes attributed to TrkB.T1" | mouse astrocyte RNA-seq | REPRODUCED under the **right PMID** (the ADV-499 P1 repair holds) |
| deletion reduced glutamatergic synapse formation and astrocyte-synapse interactions; rotarod better on days 2 and 3 | Pinkston (PMC13446085) Results: "performed significantly better on Days 2 and 3" | mouse | REPRODUCED |
| 3-week-old systemic knockout; S396 and S404; Dravet/chemoconvulsant/kainate; iPSC network; allele graded; CSF Tau; five items | ADV-499 Part B at open depth; diranersen README | mouse, cell-free, iPSC, human | **Not re-opened by me** (see below); taken from ADV-499 and the dossier; no change since ADV-499 except wording |

**Not re-opened by me:** Chang, Wang, Shao, DeVos, Moseley, Ng and Mummery (diranersen card), Lenoir and Mackay abstracts, the GEO table GSE126075 (the delta's shift correction line is ADV-504's). The diranersen card's numbers rest on ADV-499 (24 of 26 rows REPRODUCED there) and carry no new number since.

Label count of what I opened: 13 REPRODUCED, 0 NOT REPRODUCED, 0 DIFFERENT NUMBER, 2 comparator omissions (F4, F6).

## Part C: REPAIR items (exact sentence, exact fix; no edit made)

Items marked **must** can mislead a reader; **should** are legibility or limit order; **opt** are optional. All fixes are register text on `continuous_compounds/README.md`; no generator change.

### Fenfluramine (register line 668)

- **F2 (must). "parked for a ... trial" reads as pending or planned.** Sentence: "none changing the disposition (parked for a WWOX disease-modification pediatric trial; follow-up deferred)". The register's own bold lead is "parked for WWOX disease-modification trial **priority**"; the ADV-499 F4 fix text dropped the word "priority", and "parked for a trial" can be read as awaiting or planned for a trial. Fix: "(parked: not advanced as a priority for a WWOX disease-modification pediatric trial; follow-up deferred)".
- **F4 (must). Comparator missing.** Sentence: "seizure severity and seizure durations were higher on some single stimulation days in the group given the higher of its two tested levels". The source says "as compared to vehicle-treated mice". Fix: "... were higher on some single stimulation days than in vehicle-treated mice in the group given the higher of its two tested levels". ("levels" stays undefined by amount; no number needed.)
- **F1 (should). "establish exposure"** (the ADV-499 minor, not applied). Sentence: "The pediatric plasma contrast, adult human brain spectroscopy and conflicting sigma assays establish exposure but leave the active species ... unresolved." Fix: "bear on exposure and on the active species but leave the active species and WWOX-specific functional response unresolved".
- **F3 (should). "about a quarter" twice with two meanings.** Sentence: "falls to about a quarter of its size when the control animal with the highest frequency is left out (leaving out any other single animal changes it by no more than about a quarter either way)". Fix: "(leaving out any other single animal changes it by less than 30% either way)". Source: the other single animals give 0.93 to 1.26 of the full difference.
- **F5 (should). Undefined: "preventive reading", "the metabolite".** Fixes: "lowers the weight of a reading that early treatment prevents the later events"; "the metabolite (norfenfluramine)" (named in the rat paper; no amount).
- **F6 (should). Vehicle comparator for any-event.** "(6 of 8 treated animals had any epileptiform event, discharge or sharp wave)" → "(any epileptiform event, discharge or sharp wave: 6 of 8 treated against 7 of 8 vehicle)".
- **F7 (opt). Exclusions.** "11 treated and 8 vehicle animals assigned, 8 and 8 analysed" leaves three treated animals unexplained; the workbook lists technical issue, death, or no status epilepticus (ADV-499). Fix: "(3 treated animals not analysed: reasons in the deposited workbook)".
- **F8 (opt). Limit beside the favourable result.** "At abstract depth only (PMID 39119787), in established-seizure kainate mice fenfluramine reduced ..." → add "mouse model, not a WWOX model" after "kainate mice"; delete the closing sentence "Claims that need the full text of PMID 39119787 (not read here) stay open." (repeats the limit already stated six lines above).

### Pridopidine (register lines 804 and 306)

- **P2 (must). "its control, where WWOX is not lower" inverts easily.** Sentence: "SIGMAR1 reads are higher in the knockdown progenitor library than in its control, where WWOX is not lower". The nearest antecedent of "where" is "its control"; the source fact is that WWOX is not lower in the **knockdown** library (2.90 against 3.35 TPM in the delta B9). Fix: "SIGMAR1 reads are higher in the knockdown progenitor library than in its control, although WWOX is not lower in the knockdown library".
- **P1 (should). "so cortex-and-organoid 'lower' should name stage"** is an instruction to the card's author in visitor text, and the unqualified "lower in cortex and organoids" of "Why it matters" and the details paragraph stays ~1 100 characters away. Fix: replace by "so the direction of SIGMAR1 differs between the two stages in this one deposit, and 'lower in cortex and organoids' is not extended to a stage".
- **P6 (must for clarity). The abstract-depth context item states no finding.** "and, as context that is not a pridopidine experiment, YAC128 miniature versus evoked glutamate release (PMID 36944490)". The delta (B3) states it: higher miniature-current frequency in YAC128 cortical cultures and slices with evoked release similar to wild type. Fix: "...; and, as context that is not a pridopidine experiment, YAC128 mouse cultures and slices show higher miniature-current frequency with evoked glutamate release similar to wild type (PMID 36944490)".
- **P7 (should). "from the review", "is left out of this card"** are editorial. Fix: delete the sentence from the card (it is kept in the delta section 3 "Inference, not a source fact"), or "A mature-BDNF receiver control is a design idea of an internal review round, not a finding of any source."
- **P3 (should). Link label.** The sentence says "the L-ergothioneine card's development note" but the link opens a repository file, not a card. Fix: "the L-ergothioneine plasma-and-development note (linked below)".
- **P4 (opt). "levels"** in "three tested levels" is undefined (nominal cell-culture levels, not amounts). Fix: "three tested nominal levels in culture".
- **P5 (opt). Species tag** for Pinkston: "improved rotarod latency in mice on days 2 and 3" (the card says "mouse" only in the first PMID parenthetical).
- **P8 (open from ADV-499/504). Length.** The "What is still uncertain" block is ~1 900 characters; the structural move is still open, as ADV-504 reported.

### Diranersen (register line 811)

- **D1 (must). The definition sentence cannot be parsed by a visitor.** Sentence: "Diranersen is an antisense oligonucleotide that targets the Tau gene (MAPT); its trial paper calls the compound MAPTRx (ISIS 814907 / BIIB080), a pairing with the register name that is taken from the register and not stated in that paper." The flat first clause claims an identity whose pairing the second clause says is not in the paper; "the register" is internal. The dossier (README, "Name") says the same, and ADV-499 corroborated the name at snippet depth only. Fix: "Diranersen is the name this project uses for a Tau-lowering antisense oligonucleotide (target gene MAPT); the trial paper calls the compound MAPTRx (ISIS 814907 / BIIB080) and does not print the name diranersen, so the link between the two names rests on sponsor and database pages read only at title and snippet depth."
- **D2 (should). Absence without corpus.** "No source read here states the status of any later-phase programme; five items are listed as not read in the dossier (one is the sponsor update)." The dossier records that two sponsor pages returned HTTP 403 on 2026-12-05. Fix: "No source read states the status of any later-phase programme (two sponsor pages returned HTTP 403 on 2026-12-05); five items are listed as not read in the dossier, one of them the sponsor update."
- **D3 (opt). Direction of the human CSF result is not on the card.** "Its own human data are change from baseline in cerebrospinal fluid (CSF) total Tau ..." → "... total Tau (reported as a fall from baseline) ..." only if the dossier row says so; open Mummery before adding (not re-opened here).
- **D4 (opt). "Depletion"** has no object: "Depletion of Tau in the human iPSC panels is marked ...".
- **D5 (opt). "see the lithium card in this section"** has no link; the generator cannot link inside text.

### Nothing found (checked)

No dose, regimen, mg/kg, concentration or exposure figure on any of the three cards; no efficacy, availability or recommendation claim about any of the three drugs for WWOX; "(a priority for laboratory work, not advice about treating anyone)" and "Nothing here proposes it for WWOX disease" are in place; no raw enum other than none (badges "Follow-up deferred", "Targeted comparison", "Assessment available" read naturally); `#INV-07` and `#INV-09` anchors resolve in the build; the 90% figure sits under the right PMID.

## (e) Links on the three cards, classified (not judged)

All links are GitHub blob URLs on the moving branch `main` (not commit-pinned) or in-page anchors; no external page and no package page is linked from the cards (the scan found 0 external hrefs in the 242 cards). "Amount match" = a line of the file carries a number with a mass, molar or volume unit (counts only; heuristic; includes concentrations, binding constants, cell-culture levels and plasma levels, not only administered amounts).

| Card | Link label | Opens | Amount match |
|---|---|---|---|
| fenfluramine | Full dossier | repository file `fenfluramine/README.md` | yes (7): pediatric plasma peak and derived levels, in vitro effect level |
| fenfluramine | Decision and reopening condition | repository file `fenfluramine/decision.md` | yes (11 matches, 4 lines): paired pediatric plasma peaks and unbound estimates, brain spectroscopy level, rat exposure, binding constants; also names a "nominal weight-based regimen" without an amount |
| fenfluramine | Reviewed additions of 2026-12-05 | repository file `fenfluramine/reviewed_delta_20261205.md` | no; states that no dose or exposure figure is written |
| pridopidine | Dossier and replay | repository file `pridopidine/README.md` | yes (12): nominal culture levels and adult plasma maxima with unit conversions |
| pridopidine | Reviewed additions of 2026-12-05 | repository file `pridopidine/reviewed_delta_20261205.md` | no |
| pridopidine | Development contrasts of NTRK2 | repository file `l_ergothioneine/plasma_and_development_20261126.md` | yes (21): ergothioneine plasma, whole-blood and tissue levels, culture levels; the file is another compound's note |
| diranersen | Full dossier | repository file `diranersen/README.md` | no (it states that it carries no dose, schedule or exposure figure) |
| all three | Link to this analysis, Related investigation | in-page anchors `#analysis-...`, `#INV-07`, `#INV-09` | not applicable |

**Section-wide measurement (`ADV-510/linked_file_scan.py`, log `LOG_linked_file_scan.txt`):** the 242 cards link **434 distinct repository files**; **317 of them** carry at least one amount-with-unit match and **226 of the 242 cards** link at least one such file. So the fenfluramine `decision.md` link is one instance of a section-wide pattern, not an exception, and the dose scan of the rendered package cannot see any of it. ADV-499 flagged `decision.md` only; the fenfluramine and pridopidine dossier links carry the same kind of figure. How linked repository files fall under the no-exposure-figure rule is ADV's decision; my classification stops here.

## Method notes

Part A before any record; the one soft spot is the commit timestamp (stated above). The numbers of Part B are my own open-depth reading except the two workbook rows (script of ADV-499 re-run on the same public file) and the diranersen rows (ADV-499). Source XML and the two build trees were kept in the job's temporary directory (not in git). No classifier or safeguard event; no 403 or challenge page was met by me (the 403 on sponsor pages in D2 is the dossier's record of 2026-12-05).

## Classifier and safeguard events

None. No Write was refused.
