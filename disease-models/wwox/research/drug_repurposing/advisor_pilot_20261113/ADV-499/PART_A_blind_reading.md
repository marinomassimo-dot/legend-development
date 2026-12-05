# ADV-499 Part A: blind reading of three cards as a visitor sees them

Written 2026-12-05T01:0xZ, **before** any register row, delta, dossier, earlier ADV result or primary record was opened.
Build: Pages package from landed `main` bbe2d0e47 (contains ADV-495 a00933c87), `repurposing_view.py package --pages-out`
into an empty directory; section `compound-analyses` sha256 `1c9e4299f3b86d0068b1eac4731cebaccf8fcc60c4b71d1f0df10729579a0945`,
464 732 bytes, **242 cards** (expected 242). The three cards are stored verbatim in `cards_as_rendered/` (HTML, as emitted).
Rendering facts that bear on a visitor: no CSS line-clamp on `.ca-facts dd`, so nothing is clipped by the page; the section is
English only (no untranslated passage inside these cards); the evidence list sits in a closed `<details>`.

What I had seen before writing this part: the assignment text; the build log; the three card HTML files; the section CSS rules for
`.ca-*`; the Standing-method bullets of the roadmap. Nothing else. (The cards were read once before the predictions below were
written, so the predictions are informed by the visual read, not made on the unseen build.)

## Predictions (fixed before any source is opened)

- P1. All three cards still carry at least one REPAIR item (3 of 3). Expected kinds: fenfluramine, an unattributed
  "higher of two nominal administered levels" and unnamed papers; diranersen, an undefined ASO identity and a cross-reference without a
  link; pridopidine, a raw slug and no way to reach the dated note.
- P2. At least one number does not match its primary record exactly (about 60 percent): candidates, in order, the fenfluramine
  "8 v 8 analysed of 11 and 8 assigned", the "about a quarter" and "p about 0.25", the pridopidine "about 90 percent at P28".
  Two explanations: (E1) the numbers are faithful and only the wording is ambiguous; (E2) a delta transcription slipped.
  E1 predicts every ratio recomputes from all source rows; E2 predicts one fails. Counterexample to E1: any recomputation
  that falls outside "about" tolerance or any count that differs from the paper.
- P3. No card states a dose, amount or concentration (dose scan 0 unreviewed hits).

## (a) What a visitor learns

**Diranersen** (tag "Assessment available"; strand "Developmental signalling"; role "Conditional Tau-reduction control for the GSK3β–Tau branch").
A visitor learns that reducing Tau lowered seizure measures in mouse models and lowered baseline network activity in human iPSC
neurons; that WWOX-null mice show higher pT181-Tau aggregate immunoreactivity and that WWOX limits GSK3β-dependent Tau
phosphorylation in a cell-free assay; and that none of this is shown in a WWOX model with diranersen, whose own human data are
CSF total-Tau change from baseline in open-label subgroups of adults with mild Alzheimer's disease. The visitor is **not told
what diranersen is** (that it is an antisense drug against Tau/MAPT); the card only says "knockout or *other* antisense
oligonucleotides", so the identity is implied by the word "other".

**Fenfluramine** (tag "Follow-up deferred"; strand lower-case; no role line). Exposure data exist (pediatric plasma, adult brain
spectroscopy, conflicting sigma assays) but the active species and any WWOX-specific response are unresolved. Then a block of
2026-12-05 additions: an early-treatment kainate mouse pilot with a descriptive contrast that loses most of its size when one
control is removed; a kindling experiment with no overall favourable effect; abstract-depth sigma-1 modulator results; a rat
electroshock judgement about the metabolite. The disposition is unchanged. The next question asks for a WWOX-selective response
independent of serotonin release.

**Pridopidine** (tag "Targeted comparison"; role "Conditional ex vivo SIGMAR1 coupling probe"). Adult PET shows S1R binding; SIGMAR1
RNA is lower in cortex and organoids with opposite IP₃-channel and MCU directions; native matrix transfer, ATP recovery and juvenile
exposure are unresolved. The dated additions give a level dependence in two cell systems, a stage dependence in single human CAGE
libraries, an astroglial TrkB.T1 result, two abstract-depth items, and one excluded inference. Next step: match ER source and
neuronal work, compare matrix rise and clearance with ATP recovery.

## (b) Sentences that can be read as efficacy, availability, recommendation, dosing, or stronger than their limit

Diranersen
1. "Tau reduction (knockout or other antisense oligonucleotides) lowered seizure measures in a Dravet mouse model against a
   non-targeting ASO …, and lowered baseline network activity in human iPSC neurons." Efficacy-shaped, in the *Why it matters* block;
   the limit ("not from diranersen") sits in the *next* block. A reader of the first block alone meets an anti-seizure result for a
   drug named in the heading. "Lowered network activity" has no stated direction of value.
2. "Its own human data are change from baseline in CSF total Tau in open-label extension subgroups …" together with "Later-phase
   programme status is unverified at source" implies a clinical programme exists; a visitor can read availability or development
   status into it. It is not stated and not denied.
3. "compare Tau reduction against a non-targeting control, a phospho-state correction and both together" can be read as a
   combination-treatment proposal; "per well" is the only cue that this is a laboratory design.
4. ASO sentence: nowhere does a sentence recommend an oligonucleotide for WWOX disease, but "Conditional Tau-reduction control" plus
   "Assessment available" can read as "a candidate to try".
5. "In WWOX-null mice pT181-Tau aggregate immunoreactivity is higher" followed by "a Tau signal in WWOX-null neurons is not shown"
   looks contradictory to a visitor (hemisphere sections vs neuron-resolved) unless the reader knows the difference.
6. "dose-dependent by MAPT allele number": the word "dose" is used for an allele-copy axis, not an administered amount; it can
   mislead and will confuse a dosing scan.

Fenfluramine
1. "worse on single days at the higher of two nominal administered levels": a dose-comparison harm statement with no amount.
   Without an amount it is not a dosing figure, but it reads as "the higher dose was worse", which a visitor may carry to a
   clinical drug that has a known paediatric use. The paper, the species and the unit of "single days" are not named.
2. "establish exposure" (of the pediatric plasma contrast, brain spectroscopy and *conflicting* sigma assays): conflicting assays
   cannot establish exposure; the sentence overstates what the three items jointly show.
3. "lower treated means, and a contrast that shrinks to about a quarter when one control animal is left out": reads as a treatment
   trend; the limit follows but the first clause is efficacy-shaped. "a contrast" does not say of what quantity.
4. "sharpens which species is active in that assay": states that the parent is the active species in one rat assay, a stronger
   claim than the sentence's own "authors judge … unlikely" supports (it is the authors' judgement, one acute assay).
5. "at attainable parent or metabolite exposure" in the next question presupposes attainability; it is a question, so mild.
6. "Claims that need the closed full text of the established-seizure paper stay open": a visitor cannot tell which claims.

Pridopidine
1. "protection under ER stress rose across three tested levels" and "recovered at all three tested levels": concentration–response,
   efficacy-shaped, in cell systems; limits (one ALS line, no antagonist arm viability) follow.
2. "improved rotarod latency" for astroglial TrkB.T1 deletion sits on a pridopidine card; a visitor may attribute the motor
   improvement to the drug. The card does say it is a deletion.
3. Details: "Retain as a conditional ex vivo SIGMAR1 perturbation and defer systemic pediatric WWOX priority": the only
   recommendation-shaped sentence of the three cards. It is an internal prioritisation, but "defer systemic pediatric WWOX
   priority" can be read as advice about treating children.
4. "lower in neurons by about the library-wide shift": the sentence means no stage-specific lowering beyond the global shift, but it
   reads as support for "lower"; the correction is in the following clause only.
5. "juvenile unbound brain exposure": no figure, an exposure concept only.

## (c) Every number and its apparent source

Diranersen: pT181, S396, S404 (Tau residues; source: the WWOX-GSK3β-Tau work and the aggregate-immunoreactivity paper, not named);
"five rows … not read in the dossier" (the dossier, count of rows; no denominator). No other number.

Fenfluramine: "8 v 8 analysed of 11 and 8 assigned" (apparently the early-treatment pilot paper; unclear which group had 11 and which
8 assigned); "7 of 8 vehicle and 5 of 8 treated" (same paper); "about a quarter" (leave-one-out, apparently the review's own
computation); "p about 0.25" (the review's exact permutation on animal means, "run in this review"); "two definitions" (the paper);
"two nominal administered levels" (the kindling paper); date 2026-12-05. No PMID appears anywhere on the card.

Pridopidine: "three tested levels" (twice; the YAC128 paper PMID 31156395 and the ALS iPSC paper PMID 42074133); "3 independent
differentiations" (42074133); "single human CAGE libraries (GSE126075 … no variance)", "about the library-wide shift" (the GEO
series; the review's own reading); "about 90% of cortical-astrocyte Ntrk2 at P28, mouse" (PMID 42431834); PMIDs 36075537 and 36944490
(abstract depth); date. Eight identifiers, three counts, one percentage.

## (d) Does it read as a whole

Diranersen. Three blocks in a sensible order (why, limits, next), but the limits block is one eight-sentence paragraph of about 170
words. Undefined: ASO (used as "non-targeting ASO" after the term was only spelled out once), pT181, S396/S404, GSK3β, MAPT allele
number, CSF, iPSC, Dravet, kainate, chemoconvulsant, "phospho-state correction", "knockdown depth per well". "see the lithium card"
has no link. "the dossier" is reachable only via the closed `<details>`. "five rows" has no denominator. The identity of the compound is
never given. Links: permalink, "Related investigation" (#INV-09; the label does not say which investigation), one dossier link. The
strand "Developmental signalling" is not obvious for a Tau-lowering antisense.

Fenfluramine. Only two blocks; there is **no "What is still uncertain" block**: limits are inside "What the analysis found", a single
paragraph of about 330 words that mixes a headline, five dated additions and the limit sentences. No role line; the strand is lower
case, unlike the others; no PMID, no paper named ("the paper", "the established-seizure paper"); undefined: kainate, kindling,
paroxysmal discharge, washout, E1R, sigma-1, permutation on animal means, "disposition" (= the tag), "this review". No "Related
investigation" link. Three evidence links including the dated note: the only one of the three cards that links its dated note.

Pridopidine. Three blocks, but the limits block is a dense paragraph of about 330 words with six abbreviations per sentence (S1R and
SIGMAR1 both used and not equated, MCU, IP₃, CAGE, shWWOX, NTRK2, TrkB.T1, BDNF, P28, YAC128). A **raw slug** appears: "the
l_ergothioneine note" (underscore file-style name, not a link, not a title). Internal vocabulary leaks: "the reviewed round", "is not
entered", "verdict, comparison or next step", "mature-BDNF receiver control". "(the full table is the dated note beside the dossier)"
names the note without a link or a file name. Clipped nouns: "potential" (which?), "viability panel", "different denominators". The
card is not link-free as the assignment text states: it has a permalink, a "Related investigation" link (#INV-07) and one evidence
link "Dossier and replay" (to the dossier README); what it lacks is a link to the **dated note** and to the l_ergothioneine note.
The `<details>` opens with "Retain … defer …" which repeats the headline with different words ("divergent" vs "opposite").
