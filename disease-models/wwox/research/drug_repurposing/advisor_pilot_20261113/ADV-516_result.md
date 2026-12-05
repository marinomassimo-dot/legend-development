# ADV-516 result: third blind reading of the fenfluramine, pridopidine and diranersen cards

Window: SCI (Scientist), fresh window, one bounded increment, no delegate, no mandate bound. Own worktree `worktree-sci-adv516`, from landed `main` `02f9a7d90` (= `development/main` at the start). Nothing outside this file is edited: no card, no register row, no link.

## 0. What I had seen before Part A (stated exactly)

Seen: the ADV-516 assignment in full (it names the ADV-513 outcome in one line: 19 of 19 wording items settled; P8 pridopidine block length 2,218 characters and D5 unlinked "lithium card" mention open; D1 corrected: no ChEMBL/PubChem entry under "diranersen"); the standing-method bullets (external contributions; three checks before writing "not held"); the build outputs of the three scripts (section hashes, card counts, names of the changed cards, dose-scan counts). **Not seen before writing the predictions and Part A:** the text of any of the three cards, ADV-499, ADV-510, ADV-513 results, any delta, register row, source or link list.

## 1. Build (measured)

| Item | Value |
|---|---|
| Built from | landed `main` `02f9a7d90` (`framework/scripts/repurposing_view.py package --pages-out`), 42 files |
| Cards | **242** |
| Section SHA-256 (`#compound-analyses`) | `f3fb4152939cd572555e701526cef54f0d0f95b4730de1234f23bd00c3d74489`, 487,433 bytes |
| Previous build | `3c708ebbe` (the parent of the ADV-513 repair commit `66fa79da7`): section `86a708df48fc4f48b848df782e51b449c084729addc4164d5746e56bc3563e3e`, 486,824 bytes, 242 cards |
| `section_check.py` previous vs new | added `[]`, removed `[]`, changed `['diranersen', 'fenfluramine', 'pridopidine']` only |
| Note on the base | against the older ADV-512 build `8c8668468` (section `22b15400…`) seven cards differ; the other four (amlexanox, btx_a51, creatine, ov329) are the ADV-511 repairs that landed in between and are not part of this assignment |
| `dose_scan.py <pages-out> --reviewed reviewed_nondosing.txt` | unreviewed dosing hits **0**; reviewed non-dosing 5; files scanned 42 |

## 2. Predictions (written before reading any card text)

- **How many of the three still carry a REPAIR item:** 3 of 3, at least one each, none of them an efficacy, availability or dosing over-read; mostly length, clipped or misordered limits, undefined terms. (Round base rates: ADV-512 left 12 REPAIR items on three cards, none an over-read.) Pridopidine certainly, because P8 was left open.
- **Whether any number fails against its primary record:** none fails (0 of all numbers); at most one label or attribution unresolved (the Ntrk2 attribution or the diranersen identity wording are the likeliest places).
- **Two explanations for any residue after a "19 of 19 settled" round.** (H1) The repairs themselves introduced new over-long, clipped or reordered text. (H2) The repairs are sound and the residue is only the two items ADV-513 left open (P8, D5) plus long-standing structure. **Predicted observable:** under H1 the new REPAIR items sit in sentences that ADV-513 changed (the diff between the two builds); under H2 they sit only on the pridopidine block length and the lithium-card mention. **Counterexample:** a REPAIR item in text the repair did not touch would show that the earlier readings missed it, which supports neither H1 nor H2 and says the cold read finds what repaired-and-rechecked does not.

## 3. PART A, blind: written from the rendered cards only (nothing else opened)

Extraction: the whole of each card as a visitor sees it from the rebuilt `index.html` (`#analysis-<id>`), including the collapsed "Evidence and scientific detail" block. Block lengths measured (characters of visible text): fenfluramine "What the analysis found" 2,700 (previous build 2,546); pridopidine "What is still uncertain" **2,218** (previous 2,036); diranersen "What is still uncertain" 1,453 (previous 1,165). All three blocks grew with the repair.

### A.1 Fenfluramine (tag "Follow-up deferred")

**(a) What a visitor learns.** Fenfluramine is parked: not advanced as a priority for a WWOX disease-modification pediatric trial, follow-up deferred. Exposure and active species stay unresolved. A descriptive early-treatment kainate pilot in male mice shows no clear prevention; a kindling experiment in mice shows no overall effect; at abstract depth only, a mouse established-seizure kainate model shows reduced seizure events; a rat electroshock study argues the metabolite matters little. The open question is whether any WWOX-selective response exists independent of serotonin release at attainable exposure. The card never says why fenfluramine was examined for WWOX (there is no "Why it matters").

**(b) Readable as a claim, or stronger than its limit?**
- No sentence reads as an availability, recommendation or dosing claim.
- Efficacy: the abstract-depth sentence ("fenfluramine reduced the frequency and cumulative duration of electrographic seizure events") is a stated efficacy finding in a non-WWOX mouse model. It is bounded before and after ("At abstract depth only", "a mouse model, not a WWOX model", "full text, which is not read here"), so I read it as inside its limit; it gives no comparator ("reduced" against what).
- The descriptive 8 v 8 contrast: the card says "descriptive statistics only", then adds a permutation "p about 0.25" run in the review. The limit is stated; the outcome tested is not ("animal means" of what).
- "Parked" is not stronger than planned, but "follow-up deferred" (tag and text) and "leaves the comparison and the sequencing for a later decision" can read as a postponed plan.
- Kindling "the group given the higher of its two tested levels": no figure, but "levels" for an animal experiment is not qualified as a nominal administered amount and could be read as exposure.

**(c) Numbers and apparent source** (the card gives no sheet, figure or panel locator for any number):
- 11 treated and 8 vehicle assigned, 8 and 8 analysed: the paper, PMID 43106051, mouse, male, per animal.
- 7 of 8 vehicle and 5 of 8 treated with hippocampal paroxysmal discharge; 6 of 8 treated against 7 of 8 vehicle for any epileptiform event: the paper, per animal.
- "about a quarter" and "less than 30% either way": this review's leave-one-out on the deposited workbook, per animal.
- "p about 0.25": this review's exact permutation on 8 v 8 animal means.
- 11 per group, two tested levels: PMID 42054218, mouse, per animal.
- PMIDs 39119787 (mouse, abstract) and 42545881 (rat); date 2026-12-05.

**(d) Reads as a whole?** No, partly.
- One block of 2,700 characters; four different experiments run on in one paragraph, each with its limits mid-sentence.
- The first sentence names three evidence items ("pediatric plasma contrast", "adult human brain spectroscopy", "conflicting sigma assays") that appear nowhere else in the card, with no number or link. "sigma assays bear on exposure" is odd (sigma-1 binding assays bear on target engagement); "sigma" here against "sigma-1" elsewhere.
- Undefined: "E1R", "electrographic", "kindling acquisition", "paroxysmal discharge"; "later events" in the pilot sentence has no stated referent.
- Clipped: "lower treated means" (of what); "Its two definitions of a discharge are not reconciled" ("Its" = the paper; effect on the counts not said); "this lowers the weight of ..." (the trend or the short follow-up?); "the comparison and the sequencing" (which?); "E1R had no effect" (alone, or on fenfluramine?); "a sigma-1 antagonist given first prolonged fenfluramine's effect" (lengthened the duration of action?).
- Order: the disposition sits inside the second sentence, in a parenthesis; the sub-title "sigma-1-associated calcium signaling" has no support in the body.
- Link labels read plainly. No raw enum except the rendered tag "Follow-up deferred".

**Provisional REPAIR items (blind):** F1 first sentence names three unseen evidence items; F2 "deferred" and "later decision" read as scheduled; F3 "lower treated means" and "animal means" name no outcome; F4 "Its two definitions ..." clipped; F5 "this lowers the weight" and "later events" referents; F6 "tested levels" for the kindling arms; F7 "the comparison and the sequencing"; F8 one 2,700-character block and no "why it matters"; F9 E1R undefined, "no effect" and "prolonged" ambiguous; F10 "reduced" without comparator (abstract-depth sentence).

### A.2 Pridopidine (tag "Targeted comparison"; role "Conditional ex vivo SIGMAR1 coupling probe")

**(a) What a visitor learns.** Adult PET shows binding to S1R; SIGMAR1 RNA is lower in cortex and organoids; matrix transfer, ATP recovery and juvenile unbound exposure are unresolved. Several dated additions (cultured YAC128 neurons, one ALS iPSC line, one CAGE deposit, a TrkB.T1 deletion paper, a Huntington-model chip) are reported, none changing verdict, comparison or next step. The disposition is a lab-priority statement, inside the collapsed block ("a priority for laboratory work, not advice about treating anyone").

**(b) Claims stronger than limits?**
- "so in this one deposit the direction of the SIGMAR1 difference depends on stage": stronger than the limit in the same sentence (the neuron-library difference is "about the library-wide shift ... not separable"). If the neuron difference cannot be separated from a global shift, the card cannot say the direction depends on stage.
- "none changing the verdict, comparison or next step": the verdict is only in the collapsed block; the card face has no verdict.
- "miniature-current amplitude recovered at all three tested nominal levels": the agent is not named (the reader infers pridopidine); YAC128 is not said to be a Huntington model, so a visitor could take it as WWOX-related.
- "pridopidine rescued BDNF/TrkB trafficking in a Huntington-model chip": "rescued" is an efficacy verb at abstract depth; bounded by "At abstract depth only" and "Huntington-model".
- Ntrk2 attribution: "nearly 90% of cortical-astrocyte Ntrk2 transcript at P28, mouse, PMID 31433295" and the deletion result "PMID 42431834" are two papers in one sentence. The first is a transcript fraction (TrkB.T1), the second a knockout phenotype. The sentence does not say the deletion paper is not a pridopidine experiment (the YAC128 sentence does) and does not say why it is on this card.
- No availability, recommendation or dosing sentence found. "Retain as a conditional ex vivo SIGMAR1 perturbation and defer systemic pediatric WWOX priority" is an imperative bounded by its parenthesis.

**(c) Numbers and apparent source** (no panel locators on the card):
- "three tested nominal levels ... the middle one": cultured mouse YAC128 cortical neurons, PMID 31156395, per culture condition.
- "3 independent differentiations", "three tested nominal levels": one human sporadic-ALS iPSC progenitor line, PMID 42074133, per differentiation.
- GSE126075, single CAGE libraries, shWWOX, "no variance": human, per library.
- "nearly 90%": mouse cortical astrocytes, P28, PMID 31433295.
- "days 2 and 3" rotarod: mouse, PMID 42431834.
- PMIDs 36075537 (Huntington-model chip), 36944490 (YAC128 cultures and slices); date 2026-12-05.

**(d) Reads as a whole?** No.
- The 2,218-character "What is still uncertain" block holds about a dozen sentences with only two run-in labels ("Level dependence:", "Stage:"); the TrkB.T1 and chip items sit after "Stage:" with no label. (P8 stays open.)
- Undefined or unexpanded: ER ("ER stress", "ER source"), ALS, YAC128, TrkB.T1, "matrix transfer", "matrix peaks", "neuronal work", "workload-matched", "NTRK2 contrasts of organoid and mouse bulks".
- Clipped comparator: "Native SIGMAR1 RNA is lower in cortex and organoids" (lower than what, in which species); "Adult PET shows binding" (species and ligand not stated).
- "the L-ergothioneine ... note" is named in the text as the home of the NTRK2 contrasts: another compound's file, explained nowhere.
- The collapsed block repeats "Why it matters" almost verbatim, with "divergent" for the earlier "opposite".
- Link labels plain (Dossier and replay; Reviewed additions of 2026-12-05; Development contrasts of NTRK2). No raw enum.

**Provisional REPAIR items (blind):** P1 comparator missing on "lower in cortex and organoids" and on "Adult PET"; P2 "verdict" not on the face; P3 YAC128 and the agent unnamed; P4 ER, ALS, TrkB.T1, matrix terms undefined; P5 "depends on stage" stronger than the limit; P6 the TrkB.T1 / Ntrk2 sentence lacks "context, not a pridopidine experiment" and a reason for being here; P7 the L-ergothioneine note named but unexplained; P8 block length 2,218 (known open); P9 collapsed block repeats the face; P10 "rescued" at abstract depth.

### A.3 Diranersen (tag "Assessment available"; role "Conditional Tau-reduction control for the GSK3β–Tau branch")

**(a) What a visitor learns.** In young WWOX-null mice pT181-Tau immunoreactivity is higher (whole hemisphere, not neuron-resolved) and WWOX limits GSK3β-dependent S396/S404 Tau phosphorylation in a cell-free assay. Tau reduction by knockout or other ASOs lowered seizure measures in non-WWOX mouse models; none of this was tested in WWOX. The name "diranersen" is linked to the trial compound MAPTRx (ISIS 814907 / BIIB080) only by search-result titles and snippets; ChEMBL and PubChem searches on 2026-12-05 found no entry under that name. Human data are CSF total Tau change in open-label extension subgroups, not placebo-adjusted. Nothing is proposed for WWOX. The next step is a neuron-resolved rise in Tau phosphorylation first.

**(b) Claims stronger than limits?**
- The identity sentence and its "no entry" limit are stated with query, databases and date, and the basis of the link ("titles and snippets ... not read"). I read it as within its limit.
- "None of this was tested in a WWOX model." Its antecedent is ambiguous: "this" can take in the opening sentence, which describes WWOX-null mice and a WWOX cell-free assay; read that way the sentence contradicts the paragraph.
- "Its own human data": "its" attributes the MAPTRx data to diranersen right after the card says the identity link is unverified.
- The tag "Assessment available" can read as the drug being available.
- No efficacy, recommendation or dosing claim. "(copy number, not an administered amount)" is a correct limit but invites amount-thinking.

**(c) Numbers and apparent source** (the card carries no PMID): "3-week-old" systemic WWOX-null mice; pT181; S396 and S404 (cell-free assay); "two sponsor pages returned HTTP 403 on 2026-12-05"; "five items ... not read in the dossier, one ... the sponsor update"; ISIS 814907 / BIIB080; "MAPT allele number". The source for each claim is the dossier only; none can be located from the card.

**(d) Reads as a whole?** Mostly. The order is good (identity first, then limits). Defects: no PMID anywhere; "(see the lithium card in this section)" is plain text with no link (D5, known open); "phospho-state correction" (which intervention?) and "Tau reduction" in the next step (by what means?) are clipped; "HTTP 403" is raw; the strand label "Developmental signalling" has no support in the body; "Dravet model" and "chemoconvulsant" are undefined; "(reported as a fall from baseline)" repeats "change from baseline".

**Provisional REPAIR items (blind):** D1 "None of this" antecedent; D2 "Its own human data" after an unverified identity; D3 lithium card mention unlinked (known D5); D4 tag "Assessment available" reads as availability; D5b no PMID on the card; D6 "phospho-state correction" and the means of "Tau reduction" in the next step; D7 "(copy number, not an administered amount)"; D8 raw "HTTP 403".

### A.4 Links (as rendered; labels only, no judgement)

Fenfluramine 3 (Full dossier; Decision and reopening condition; Reviewed additions of 2026-12-05). Pridopidine 3 plus the in-page "Related investigation" (#INV-07). Diranersen 1 (Full dossier) plus "#INV-09". Comparison with ADV-510 is Part E, after the sources are opened.
