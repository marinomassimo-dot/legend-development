# ADV-528 result: first blind reading of the bexicaserin, soticlestat, carisbamate and felbamate cards (campaign advisor_pilot_20261113)

Recipient: ADV. Author: SCI window (own worktree `sci-adv528`, no mandate bound, no delegate used, SCI_CODEX not contacted).
Build under reading: landed `main` at commit `3232a91b3` (ADV-526 landed at `40740afd5`), built with
`repurposing_view.py package --pages-out`. Previous build for the diff: commit `3b51e11a4` (the parent of the ADV-526 work on `main`).

This file is written in two parts on purpose. **Part A was written and committed before any delta, register row, primary record,
ADV-505_result.md, ADV-509_result.md or ADV-526_result.md was opened.** Part B was written afterwards.

## What I had seen before writing Part A (exact)

- The assignment text ADV-528 (it names five watch items: bexicaserin restored-receptor mortality, dated sponsor release and poster date,
  Cck-positive direction, soticlestat second depletion magnitude, abstract-depth marks on carisbamate and felbamate). So the watch items were known;
  what each card says about them was not.
- The whole text of each of the four cards as a visitor sees it in the built `index.html` (title, the two summary blocks, the expanded
  "Evidence and scientific detail", the research question, the link labels and the link targets as file names).
- Mechanical outputs only: `section_check.py` (counts, hash, which card ids differ) and `dose_scan.py` (0 unreviewed dosing hits).
- Nothing else. Not opened: ADV-526_result.md, ADV-505, ADV-509, any `reviewed_delta_20261205.md`, any register row, any primary paper,
  any linked file. The only arithmetic I did before this section used numbers printed on the cards (exact tests, percentages, the implied slope).

Part A (a)-(d) below is the visitor's view; (e) is observed: no figure was taken from any linked file; the links are named by file and counted.

## Predictions (fixed after reading the rendered cards, before opening any source; not blind to the card text)

1. REPAIR items: at least 3 of the 4 cards carry one. Felbamate certainly (its blocks are filled in the wrong places, see (d)); bexicaserin
   (poster/release sentences, undefined comparator in the single-nucleus sentence); soticlestat (the seizure-free sentence is an efficacy-like
   claim in the Dravet model with no limit about what it can be used for). Carisbamate is the card I expect to be nearest to clean, with two
   wording items ("opposite", the broken "no antiepileptogenic and an equivocal ...").
2. Numbers: I expect 0 to 2 to fail against the primary record. The ones I would bet on: the soticlestat "33% printed" versus counts (card
   already says it disagrees, so it should reproduce); bexicaserin 9/12 and 20/27 (unit unstated, proportion of mice or something else);
   felbamate 40 and 13 cells (which group is which). I expect the card's own derived numbers (P = 0.027, 93% and 97%) to reproduce from the
   card's inputs but not necessarily from the paper.

## Part A, per card

### A1. Bexicaserin

**(a) What a visitor learns.** It is a 5-HT2C comparator kept for a conditional reading and no pediatric WWOX trial priority is assigned. The
control library had no qualifying reads. A sponsor release of 1 December 2026 reports that the broad-DEE phase 3 trial met its primary
seizure-count endpoint (not the Dravet trial), with no genotype or WOREE result, full analysis in 2027, and the registry lists no results
on 5 December. A baseline poster dated 7 December was announced on 24 November, before "the 27 November card". In mice, restoring the receptor
only in GAD2-positive cells did not restore the spike-wave phenotype and mortality was higher than in the global null (non-concurrent
cohorts), so restoration there "was not sufficient". In healthy adults a prolactin rise was not sustained to day 14. Thalamic effects "depend
on circuit" (antisense in GAERS rats reduced seizures; a sponsor abstract reports lower tonic current in rat slices). In one-pool P17
nuclei the transcript is lower in excitatory-assigned nuclei, and the inhibitory and Cck-positive directions depend on the classifier. Open:
figure counts, abstract bodies, the 4 December baseline release.

**(b) Sentences readable as claims, or stronger than their limit.**

- B1. "A sponsor release ... reports that the broad-DEE phase 3 trial ... met its primary seizure-count endpoint". A visitor reads a positive
  phase 3 of the drug. It is attributed ("sponsor release") and limited (no genotype result, full analysis 2027), which is good, but it stays
  an efficacy statement about the compound in a card about a comparator, with no word that a press release is not a peer-reviewed result and
  no statement that this does not bear on WWOX. "Broad-DEE" and "WOREE" are not defined.
- B2. "A baseline poster dated 7 December was announced on 24 November, before the 27 November card." Two readings: a typo (7 December has not
  happened on a 5 December page) or an internal priority statement. "The 27 November card" is a card date that appears nowhere else on the
  page; the sentence only makes sense to someone who knows why the order matters. Candidate for removal or rewording.
- B3. Two baseline events: "release of 1 December" in the body and "4 December baseline release" in "Open". A visitor cannot tell whether
  these are one release or two, or why one was read and the other is open.
- B4. "the registry still lists no results for either trial": which registry is not named.
- B5. "restoring the receptor only in GAD2-positive cells ... left spike-wave discharges as frequent as in the global null (9 of 12 against 20
  of 27) and mortality higher (43 of 77 against 36 of 95; cohorts not concurrent), so it was not sufficient." The unit of 9 of 12 is not
  stated (animals with discharges, or frequency?); "as frequent as" invites the second reading. "Higher" is a direction taken against a
  non-concurrent comparator and then folded into "so it was not sufficient" (sufficient for what?). The limit is present but sits inside a
  parenthesis. Species is "mice"; age, sex, strain absent. "About a third of wild-type mRNA" is the only visible reason that partial
  restoration may explain the result, and it is not tied to the conclusion.
- B6. "In healthy adults the prolactin rise was not sustained to day 14": the drug is not named in the sentence, the cause of the rise is not
  named, and an absence ("not sustained") is stated without a depth mark.
- B7. "Thalamic effects depend on circuit": a general conclusion from two items at different depth, one of them an antisense effect and one
  an abstract (marked "abstract depth"). "Antisense lowering of the tonic current reduced seizures" is an efficacy statement for a
  non-drug intervention; the target of the antisense is not named.
- B8. "the transcript is lower in excitatory-assigned nuclei": lower than what, which transcript, which species, which genotype. "(leads)" is
  a raw label and its scope is unclear (the last clause only, or the whole sentence). No source or dataset is named at all for this sentence.
  The Cck-positive direction is carried as classifier-dependent, which is right; the sentence before it is not labelled as a lead.
- B9. No dosing, availability or recommendation claim. "Keep as ... comparator" and "Reopen for ..." are project verbs, not clinical ones.

**(c) Numbers and apparent source.** 1 December 2026 (sponsor release, no identifier or link), 2027 (same), 5 December (registry, unnamed), 7
December and 24 November (poster, no source), 27 November (card date, no source), "about a third" (PMID 34396109), 9 of 12 and 20 of 27 and 43
of 77 and 36 of 95 (no PMID attached; the only PMID in the sentence is the one after "about a third"), "day 14" (PMID 40884302), PMID
19966779 (GAERS), "P17" (no source), 4 December (no source). From the card's own counts: 43/77 is 55.8% and 36/95 is 37.9%; an exact test
on them gives P of about 0.02 and on 9/12 against 20/27 gives P = 1.0. The card prints neither; the visitor sees "higher" and "as frequent"
without a test.

**(d) Reads as a whole?** No. One unbroken evidence paragraph of about 1,300 characters; the three-sentence summary is repeated at its
start; limits are scattered (abstract depth, "leads", "cohorts not concurrent"); about ten undefined terms (exposure-conditional, DEE, WOREE,
GAD2, GAERS, tonic current, one-pool, P17, excitatory-assigned, classifier). The "What would move it forward" block does not reflect any of
the dated additions, which is consistent with "none changing the next step" but is not said in a visitor's terms.

### A2. Soticlestat

**(a) What a visitor learns.** A CYP46A1 comparator; no pediatric WWOX trial priority. In mice, enzyme occupancy is near complete at one
hour while brain 24S-HC has not yet fallen; a source figure and its supplement give about 26-37% depletion after repeated exposure. A
second magnitude, about half of vehicle in juvenile Scn1a+/- mice, is carried separately and not pooled. In that Dravet-model paper the
printed 33% seizure-free figure disagrees with its counts (12 of 20 treated, 5 of 22 vehicle, exact P = 0.027). Adding the sterol to adult
mouse slices raised the tonic NMDA-receptor current of granule cells, GluN2B-blocker sensitive, with no tonic change in parvalbumin
interneurons. A post-status-epilepticus mouse study is abstract-only and its numbers are not entered.

**(b) Sentences readable as claims, or stronger than their limit.**

- S1. "12 of 20 treated and 5 of 22 vehicle seizure-free; exact P = 0.027" reads as an efficacy result of the drug in a Dravet mouse model
  with a significance level. The card's own purpose is to say the printed 33% is wrong, but the sentence gives the corrected counts and a P
  value and does not say that this is a mouse model result not carried to WWOX, nor who computed the exact P (the paper or LEGEND). Candidate
  for one limit clause.
- S2. "about half of vehicle (49.6 +- 7.8% of vehicle, 48 treated mice)": +- is not defined (SD or SEM), 48 is the number of treated mice for
  this measurement only, and the seizure-free counts concern 20 and 22 mice, so the paper has at least two different n. The card does not say
  which.
- S3. The two depletion magnitudes: handled as the watch item asks. The second is labelled by model (juvenile Scn1a+/-, Dravet model) and
  compared with "26-37% lower in uninjured adult brain homogenate", and "nothing is pooled". The front block ("about 26-37% depletion after
  repeated exposure") carries the first range without model or age; a visitor who reads only the front block never learns that a second,
  larger magnitude exists. The unit also changes (a percentage lower than vehicle versus percent of vehicle; 49.6% of vehicle is a 50.4%
  depletion), which a lay reader will not convert.
- S4. "Mouse enzyme occupancy is near complete at one hour": a pharmacodynamic statement with no exposure number (good) and no source on
  the front block.
- S5. "sterol addition in mature tissue, not endogenous depletion in juvenile WWOX": the limit is explicit and stronger than the finding. Good.
- S6. "so its seizure counts and its own depletion value are not entered": this announces the existence of a third number that is withheld.
  Acceptable but "here" is ambiguous (not read in full here).
- S7. No dosing or availability claim; no recommendation.

**(c) Numbers and apparent source.** 26-37% (named source: "the source figure and supplement", no PMID on the front block), "one hour" (same),
49.6, 7.8, 48 (PMID 34510432), 33% printed, 12 of 20, 5 of 22, P = 0.027 (same paper; P not said to be computed by whom), PMID 30594698,
PMID 35932989. From the card's own counts: 12/20 = 60% and 5/22 = 22.7%; exact P (two-sided) = 0.027, so the card's P reproduces from the card's
counts; the printed 33% does not equal 5/22.

**(d) Reads as a whole?** Mostly. Order is good (summary, limits, additions, question). Weak points: one dense paragraph of about 1,400
characters, the summary repeated, "Scn1a+/-", "24S-HC", "GluN2B", "tonic NMDA-receptor current" undefined, the front block holds the
first magnitude without model, the seizure-free sentence is the longest in the card and mixes a correction of a paper with a result.

### A3. Carisbamate

**(a) What a visitor learns.** An exposure-conditional comparator for late recruitment; the neonatal phenytoin control did not match sodium
engagement; adult measured plasma puts the recombinant CaV3.1 effect at a higher nominal scale than neuronal firing or synaptic effects.
Adult Wwox P47T/P47T mice have chronic spontaneous generalized seizures with a symmetrical EEG correlate (3 mutant and 3 wild type; mutants 11 to
22 seizures over 43 to 53 hours), so an in vivo readout exists at n = 3 per genotype. Two adult rat studies (at abstract depth) report
"opposite outcomes" of the compound (fewer motor seizures in chronic kainate epilepsy; no antiepileptogenic effect and an equivocal
transient antiepileptic effect after head injury); no matched-plasma contrast is claimed. Both PMC records are abstract-only.

**(b) Sentences readable as claims, or stronger than their limit.**

- C1. "report opposite outcomes: fewer motor seizures ... and no antiepileptogenic and an equivocal transient antiepileptic effect": (i)
  the sentence is grammatically broken ("no antiepileptogenic and an equivocal ..." lacks "effect"); (ii) "opposite" is stronger than the
  second half, which itself reports a transient antiepileptic effect that is called equivocal, so the pair are different rather than
  opposite; (iii) "fewer motor seizures" is an efficacy statement for the compound in a rat model, carried at abstract depth (the depth mark
  and the "no matched-plasma contrast" limit are present and clear).
- C2. "Adult measured plasma puts the recombinant CaV3.1 effect at a higher nominal scale than neuronal firing or synaptic effects": it is
  a concentration comparison with no number. Which adult (human, rodent), which direction ("higher nominal scale" than what exactly) and
  "nominal" are unclear. A visitor could take it as saying that the plasma reaches enough for the channel effect.
- C3. "so an in vivo event-structure readout exists beside the slice comparison": "the slice comparison" is not described anywhere on the
  card; "event-structure readout" is jargon. The sentence states the limit (n = 3 per genotype) in the right place.
- C4. "mutants 11 to 22 seizures over 43 to 53 hours": per mouse? the wild-type count is not said (presumably none). The abstract-depth mark
  is not attached to this paper, so a visitor cannot tell the depth at which PMID 36828035 was read.
- C5. "The neonatal phenytoin control did not match sodium engagement": undefined; a control that did not match is a limit, but its object
  (which assay, which age, which species) is absent.
- C6. No dosing or availability claim; no recommendation.

**(c) Numbers and apparent source.** 3 and 3 mice, 11 to 22 seizures, 43 to 53 hours (PMID 36828035), n = 3 per genotype (same),
PMID 18494790, PMID 21123672. No other numbers; "higher nominal scale" carries none.

**(d) Reads as a whole?** Closest of the four. About 1,300 characters, the order is limits, then additions with their limits. Weak
points: summary repeated, the broken sentence, "the slice comparison" undefined, "nominal scale" vague, "PMC records ... by every open
route" and "masking, EEG and event-type details are open" are internal phrases.

### A4. Felbamate

**(a) What a visitor learns.** The card has a structural problem that changes what a visitor learns. The "What the analysis found" block
holds the whole text: a summary, the mechanism line, then the additions of 2026-12-05; the block "What would move it forward" holds
what is a research question ("At measured free parent, does activation history predict ..."), and "Evidence and scientific detail" holds
only two links. From the text itself: a conditional circuit comparator, no pediatric WWOX trial priority; selected rat assays at a stated
concentration (figure not copied here) show weak-drive facilitation, late NMDA suppression or lower spontaneous excitatory event frequency
and the sign depends on assay and recruitment history; resting potential is a named confound for any sodium-active comparator (knockout
pyramidal cells -73.62 mV against -79.25 mV in wild type, 40 and 13 cells, with about 93% and about 97% of sodium channels available on an
assumed curve; sensitivity arithmetic, not a measurement; interneuron contrast opposite and not significant); two rat studies are at
abstract depth (striatal slices: synaptic potentials unchanged in physiological magnesium and reduced without it; status epilepticus:
shorter seizure time when the compound is given early).

**(b) Sentences readable as claims, or stronger than their limit.**

- F1. Structure: the front blocks do not match their headings (see (d)); there is no "Research question" row and no "Evidence" label on
  the text; the link label differs from the other three cards ("Dossier and replay").
- F2. "At [a concentration figure], selected rat assays show ...": a bare concentration with no source and no assay named is read as an
  effective concentration of the drug; it is a concentration-type figure on the public page (the scan counts these but does not remove
  them). The project rule keeps such figures out of my writing; the repair is for ADV to decide (name the assay and source, or remove the
  figure from the visitor text).
- F3. "about 93% against about 97% of sodium channels are available ...": the curve is "assumed" but not stated, so a visitor cannot
  replay it; which percentage belongs to which genotype is implied by order only. The sentence correctly says it is not a measurement.
  From the card's two potentials, a logistic availability curve with slope near 6.3 mV reproduces 93% and 97%; the card gives no slope.
- F4. "40 and 13 cells": cells, not animals; the group order is implied (knockout first); species is not said ("the Wwox knockout" is
  presumably mouse); the significance of the pyramidal contrast is not stated while the interneuron one is ("not significant").
- F5. "synaptic potentials unchanged in physiological magnesium and reduced when it is removed": "it" is magnesium, the referent is
  ambiguous; "shorter seizure time when the compound is given early" is an efficacy-like statement with a timing; abstract depth is marked.
  "The round's finer details" is internal wording.
- F6. No dose, availability or recommendation claim other than F2.

**(c) Numbers and apparent source.** The concentration (no source on the card), -73.62 and -79.25 mV, 40 and 13 cells (PMID 34634460),
93% and 97% (derived on an assumed curve; no source), PMID 8640345, PMID 10691107. From the card's potentials the difference is 5.63 mV.

**(d) Reads as a whole?** No, because of F1: summary, additions and question are in the wrong blocks, and a visitor opening
"Evidence and scientific detail" finds only two links. The body is one paragraph of about 1,600 characters; the limits (sensitivity
arithmetic, abstract depth) are present and adjacent to their claims.

## Cross-card (d) and links (e)

- All four: the expanded body begins by repeating the three sentences of the front blocks (duplicate text, 500 to 600 characters each).
- "exposure-conditional", "pediatric WWOX trial priority", "abstract depth" and "late recruitment" are never defined on the page.
- Link labels for the same function differ: "Disposition and replay" (bexicaserin, soticlestat), "Evidence, replay and disposition"
  (carisbamate), "Dossier and replay" (felbamate); "replay" is not defined. Each card carries 2 links to files (8 in all), plus the
  in-page anchor, and all 8 point to files on GitHub `main`. Per ADV-510 they are not re-judged here, and no figure was copied from them.
- No raw enum other than "(leads)" in bexicaserin was seen in the four texts (the front blocks in the HTML were not inspected for raw
  field names beyond the extracted text).

---

# Part B: written after the sources were opened

Opened after Part A was committed (`c6b5daa68`): ADV-526_result.md; the four `reviewed_delta_20261205.md`; the register paragraphs
(`continuous_compounds/README.md`, lines 444, 480, 530 and the bexicaserin paragraph); the soticlestat and felbamate disposition notes (the
rows behind the front-block numbers); ADV-522_result.md (headline only: the private table was not read); ADV-505_result.md and
ADV-509_result.md (format and precedent only). Primary records read at open depth on 2026-12-05 from NCBI PMC efetch XML (saved outside git,
in the job temp folder): Massey (PMC8361391), Williams (PMC12814314), Cope (PMC2824149), Hawkins (PMC9291096), Wei (PMC6424632), Hussain
(PMC10835625), Breton (PMC8609180); PubMed records for 18494790, 21123672, 8640345, 10691107; the registry API for both trials; the public AES
2025 abstract page. Not read: the sponsor release pages themselves and the poster (see the sponsor section), the Miyamoto paper behind the
soticlestat front-block numbers, the private ADV-522 rows. Replicate unit and species are stated beside each number below.

## Headline

- **Build.** Landed `main` `3232a91b3`; `repurposing_view.py package --pages-out`: 42 files, exit 0. Section `<section id="compound-analyses">` SHA-256
  `613b355ae0bed5d47aed10ddeadaa409cc77c3750e2599ff7b114f0bef084ecd` (467,918 bytes), **242 cards**. This is exactly the value ADV-526 expects. Against
  the build of `3b51e11a4` (the tree before ADV-526; section `033bcb86751753b8e96a4d003cbf001cf9c1a6960386c32e3bb14cfa2fc73f94`, 461,479 bytes, 242 cards) `section_check.py` reports added none,
  removed none, **changed only `bexicaserin`, `carisbamate`, `felbamate`, `soticlestat`**. `dose_scan.py` with `reviewed_nondosing.txt`: 0 unreviewed
  dosing hits (5 reviewed non-dosing hits, the same five as in ADV-526), 42 files.
- **Numbers: 0 fail against the primary record.** Every count, percentage and potential printed on the four cards reproduces at open depth (table
  below). What fails is not a number but the **words around the numbers**: a unit, a species or cohort, an age, a hedge or a verb that the source does not have.
- **REPAIR items: 14, in all four cards** (bexicaserin 5, soticlestat 3, carisbamate 3, felbamate 3). Three are source mismatches that a visitor
  would take as fact: the carisbamate head-injury study is in *adolescent* rats, not "adult" (and the two rat studies "contrast", they are not
  "opposite"); the bexicaserin "spike-wave discharges as frequent as" compares the *proportion of males with discharges*, not their frequency; the
  felbamate card's front block holds the entire text and the next-step block holds a question (one-word fix, verified by a build below).
- **Deploy.** The four cards can go as they are only if ADV accepts the wording debt below: nothing in them is a dosing, availability or
  recommendation claim, no number is wrong, and the dated limits are present. I would repair three items first (B-1, C-1, F-1). This is ADV's
  decision; I changed nothing.

## Predictions against outcome

| Prediction (fixed in Part A, after the card text, before any source) | Outcome |
|---|---|
| At least 3 of 4 cards carry a REPAIR item | **All 4 do** |
| Carisbamate nearest to clean (two wording items) | **Refuted**: it carries the clearest source mismatch ("adult", "opposite") |
| 0 to 2 numbers fail | **0 fail.** Three number-adjacent defects instead: "+-" is an SD (Hawkins Table 2), 40 and 13 are cells from 15 and 5 animals (Breton Table 1), the 48 and the 20/22 are different cohorts of one paper (Hawkins Figs. 2 and 4) |
| The card's own P = 0.027, 93% and 97% reproduce from the card's inputs | **Confirmed**, and the inputs reproduce from the papers; the 93% and 97% rest on the round's assumed curve (midpoint about -55 mV, slope about 7 mV, from the delta; I recomputed 93.5% and 97.0%) |
| 9 of 12 has an unstated unit | **Confirmed**: it is males with discharges on video-EEG, not discharge frequency |
| Felbamate is wrongly structured | **Confirmed** and explained: the generator splits a register paragraph only at a sentence beginning "Reopen for/when/if"; felbamate's reads "Reopen the mechanism for", so the whole paragraph lands in the first block and the question in the next-step block. This predates ADV-526 (the base build already showed the question in the next-step block); ADV-526 made it visible by adding 1,052 characters. ADV-509 found the same class on stiripentol (S-7) and fixed it with one word |
| (Part A, d) the three-sentence summary repeated at the start of the detail is a defect | **Partly refuted**: it is the generator's rule (ADV-515: the register paragraph is repeated in the detail block when it holds sentences the boxes do not show). A design choice, not a REPAIR of these cards |

## Every number against its primary record (open depth, 2026-12-05)

| Card number (card wording) | Source, locator | Replicate unit, species | Result |
|---|---|---|---|
| "about a third of wild-type mRNA" | Massey 2021, Results and Fig. 5 legend: 35.25 +- 7.71% of wild-type littermate, n = 12 against 14 | males, mouse, forebrain qPCR | REPRODUCED |
| 9 of 12 against 20 of 27 | Massey, Results: SWDs in 75% (9/12) of restored males; 74.07% (20/27) of global-null males; 3/17 wild type | males with SWDs on video-EEG, mouse | REPRODUCED; the card's "as frequent as" reads as a rate, the source is a proportion |
| 43 of 77 against 36 of 95 | Massey, Results: 55.84% (43/77) restored; 37.89% (36/95) global null (Fig. 1C); 0/64 wild type; the paper states the restored line is significantly higher than global null, P < 0.0001 | males, mouse | REPRODUCED; the card's "cohorts not concurrent" is not a statement of the paper (B-1) |
| prolactin "not sustained to day 14" | Williams 2025, Results and Discussion: day-14 change from baseline no different from placebo, "suggesting ... not sustained"; day-1 weak positive relation; the paper also reports a numerical day-14 increase in its largest group | healthy adults, human | REPRODUCED with the authors' hedge dropped |
| antisense lowering of tonic current and seizures in GAERS | Cope 2009, Results, Fig. 5: delta-subunit antisense lowered seizures at two levels and tonic current at the higher; missense had no effect | GAERS rat, thalamus | REPRODUCED; the antisense acts on a receptor subunit, not on "the tonic current" |
| sponsor abstract, lower tonic current in rat slices | AES 2025 abstract 2.44, public page: compound reduced sIPSC frequency and amplitude and the extrasynaptic tonic current amplitude; ventrobasal slices of 3-week-old Wistar rats; results text cut | rat slices, abstract depth | REPRODUCED at abstract depth |
| 26-37% depletion; one hour | Soticlestat disposition note 2026-11-27, data table (repeated-administration row: 63.0% to 74.3% of control; single-arm row at 1 h: occupancy 99.1%, 24S-HC 107.4% of vehicle) | mouse, 8-week ICR, 3 animals per time and arm | REPRODUCED against the note; the Miyamoto paper itself was not opened (unchanged by ADV-526) |
| 49.6 +- 7.8% of vehicle, 48 treated mice | Hawkins 2022, Table 2 (columns "Mean", "SD"; n = 48) | juvenile Scn1a+/- mice, the larger cohort of Fig. 2 (n matches) | REPRODUCED; +- is SD |
| 12 of 20 and 5 of 22 seizure-free; printed 33% | Hawkins, Fig. 4C legend (60% against 33%; n = 20 and 22), Fig. 4E legend (mice with at least one GTCS: 8 and 17), text "p < 0.03" | juvenile Scn1a+/- mice, video-EEG cohort | REPRODUCED: 20-8 = 12, 22-17 = 5, 22.7%; my exact test gives 0.027 (the card does not say the P is LEGEND's) |
| sterol addition, GluN2B blocker, parvalbumin | Wei 2019, Abstract and Results: enhanced tonic NMDA current of granule cells; GluN2B antagonist blocked it, GluN2A antagonist did not; no effect in parvalbumin interneurons | adult male mice, 10 to 16 weeks, slices | REPRODUCED; "male" absent from the card |
| P47T: 3 and 3, 11 to 22 seizures, 43 to 53 hours | Hussain 2023, Results 2.3: n = 3 and 3, 21 to 53 h, 11 to 22 convulsive seizures in 43 to 53 h monitoring periods, bilaterally symmetrical discharges, wild type no seizures | mice of both sexes | REPRODUCED |
| fewer motor seizures in kainate epilepsy; no antiepileptogenic and equivocal transient effect after head injury | PubMed abstracts 18494790 and 21123672 | rat; the second abstract says "adolescent rat" | REPRODUCED in content; "adult" and "opposite" not supported (C-1) |
| -73.62 against -79.25 mV; 40 and 13 cells | Breton 2021, Table 1 (cells/animals: 40/15 knockout, 13/5 wild type; knockout and heterozygote marked P < 0.05) | neuron-specific conditional knockout, mouse neocortical slices | REPRODUCED; "Wwox knockout" is the neuron-specific conditional line |
| 93% and 97% | derived from the round's assumed curve | arithmetic | REPRODUCED from the assumed curve (93.5% and 97.0%); not a measurement, as the card says |
| synaptic potentials unchanged in physiological magnesium and reduced without it | Pisani 1995 abstract points 3 and 4 | rat striatal slices, abstract depth | REPRODUCED |
| shorter seizure time when given early | Mazarati 2000 abstract | adult male Wistar rats, abstract depth | REPRODUCED |
| registry lists no results for either trial on 5 December | registry API, read 2026-12-05: `hasResults` false for both; last updates 2026-09-15 and 2026-10-27 | trials | REPRODUCED |
| trial, release and poster dates, "full analysis in 2027" | press coverage of the 1 December release by search; the poster date and the 24 November release not found by my route | n/a | see the sponsor section |

## The watch items the assignment names

- **Restored-receptor mortality "higher" than the global null:** supported (43/77 against 36/95; the paper itself says significantly higher). The limit
  "cohorts not concurrent" is LEGEND's inference: the paper compares two lines and does not report timing (no occurrence of "concurrent" in the full
  text). The delta's limit "a difference between them is not a treatment harm" (partial restoration) is stronger than the card's: the card has
  only "about a third of wild-type mRNA" and "cohorts not concurrent", so a visitor can still read restoration as raising mortality (B-1).
- **Dated sponsor release as an addition, and the poster date:** carried as an addition with its limit (no genotype or WOREE result); the poster
  sentence is the weak one (B-2).
- **Cck-positive direction as a classifier-dependent lead:** carried as such; the card does not say which genotype is lower than which, which
  transcript, or that the nuclei are not replicates (B-4). The delta quotes its figures with the control figure first and does not say so.
- **Soticlestat second magnitude labelled by model and not pooled:** carried correctly ("juvenile Scn1a+/- (Dravet-model) ... against 26-37% lower
  in uninjured adult brain homogenate ... nothing is pooled"). The front block still shows only the first range (S-2).
- **Abstract-depth marks:** present and adjacent to every abstract-only claim on carisbamate and felbamate. One universal ("by every open route")
  is stronger than the routes tried (C-3).

## Sponsor release of 4 December and the ILAE IEC 2025 abstract (read only; nothing entered)

- **4 December baseline release: not located by my route, so "does it change a sentence the card carries" is NOT TESTABLE here.** Searches
  (standard mode, 2026-12-05): "bexicaserin DEEp OCEAN baseline characteristics press release December 4 2026"; "Lundbeck bexicaserin baseline data
  DEEp OCEAN poster American Epilepsy Society 2026 press release"; "Lundbeck November 24 2026 bexicaserin DEEp OCEAN baseline late-breaking poster AES December 7". Corpus: the search index and the
  sponsor newsroom landing page (`lundbeck.com/us/newsroom`, HTTP 200, a script-rendered page that lists no items in its HTML). Found: press
  coverage of the 1 December release (primary endpoint met, 367 participants, more than 80 genetic DEEs, full analysis in 2027, the Dravet trial
  expected in the first quarter of 2027), which matches the delta's B1. Not found: the 24 November release, the 7 December poster, the 4
  December release. I do not copy the headline percentages (rule 7). Which sentences it could change: only the poster sentence and the
  "no genotype or WOREE result" sentence, and the second only if the release reports the genotype composition of the population; the others
  (mortality, thalamus, prolactin, nuclei) are independent of it.
- **ILAE IEC 2025 abstract: not reachable by my route.** The search "bexicaserin GAERS spike-wave ILAE International Epilepsy Congress 2025 abstract"
  returned the AES 2025 abstract 2.44 (read, above), the PACIFIC phase 1b/2a paper (PMC12927688, a different paper) and no ILAE record. The card does
  not carry the ILAE abstract, so no card sentence depends on it.

## REPAIR items (exact sentence, exact fix; ADV decides; I changed nothing)

Ordering within each card: the first item is the one to repair even if nothing else is done. Fixes avoid any dose, concentration or exposure figure.

### Bexicaserin

- **B-1 (lead).** Sentence: "In mice, restoring the receptor only in GAD2-positive cells (about a third of wild-type mRNA; PMID 34396109) left spike-wave
  discharges as frequent as in the global null (9 of 12 against 20 of 27) and mortality higher (43 of 77 against 36 of 95; cohorts not concurrent), so it was not sufficient."
  Problem: the source counts males that had discharges on video-EEG (a proportion), not how frequent the discharges were; sex and the unit are
  absent; "cohorts not concurrent" is not a statement of the paper; "mortality higher" can be read as harm of restoration.
  Fix: "In male mice, restoring the receptor only in GAD2-positive cells (partial: about a third of wild-type forebrain mRNA; PMID 34396109) did not prevent
  spike-wave discharges (seen in 9 of 12 restored males against 20 of 27 global-null males) and premature death was higher (43 of 77 against 36 of 95
  males; two separate lines, timing not reported, partial restoration, so not read as harm), so restoration in that cell class was not sufficient."
- **B-2.** Sentences: "A baseline poster dated 7 December was announced on 24 November, before the 27 November card." and, in the last sentence, "the 4 December
  baseline release". Problem: a future date on a 5 December page; "the 27 November card" is an internal date; the 1 December and 4 December releases are
  not distinguished. Fix: "A baseline poster is scheduled for 7 December 2026 (sponsor release of 24 November); a sponsor baseline release of 4 December is not yet read."
  Delete "before the 27 November card".
- **B-3.** Sentence: "A sponsor release of 1 December 2026 reports that the broad-DEE phase 3 trial (not the Dravet trial) met its primary seizure-count endpoint, with no genotype or WOREE result; ... the registry still lists no results ...".
  Problem: reads as a positive phase 3 of the compound; "DEE", "WOREE" and "the registry" are undefined. Fix: insert "a top-line press release, not peer reviewed, for a mixed group of
  developmental and epileptic encephalopathies (DEE)" and "no result for WWOX-related epileptic encephalopathy (WOREE)"; write "ClinicalTrials.gov" for "the registry".
- **B-4.** Sentence: "In one-pool P17 nuclei the transcript is lower in excitatory-assigned nuclei, while the inhibitory and Cck-positive directions depend on the classifier (leads)."
  Problem: no comparator, transcript, species, deposit or genotype; "(leads)" scope unclear. Fix: "A lead from one pool per genotype of mouse P17 hippocampal nuclei (public deposit
  GSE158684; nuclei are not replicates): Htr2c reads are lower in knockout than control nuclei assigned to the excitatory class; for inhibitory and Cck-positive nuclei the direction depends on the rule used to assign classes."
- **B-5.** Sentences: "Thalamic effects depend on circuit: antisense lowering of the tonic current reduced seizures in GAERS rats (PMID 19966779) and a sponsor abstract reports lower tonic current in rat slices (abstract depth)."
  and "In healthy adults the prolactin rise was not sustained to day 14 (PMID 40884302)."
  Problem: the antisense acts on a receptor subunit (a genetic manipulation, not the compound); the general conclusion "depend on circuit" is stronger than two items; the prolactin sentence names no compound
  and drops the authors' hedge. Fix: "In GAERS rats, antisense knock-down of the extrasynaptic GABA-A receptor delta subunit (not the compound) lowered the tonic current and spontaneous seizures
  (PMID 19966779); a sponsor abstract reports that the compound lowers spontaneous synaptic and tonic currents in rat thalamic slices (abstract depth), so its effect on inhibition may differ by circuit.
  No source tests WWOX." and "In healthy adults given the compound repeatedly, the authors suggest that the prolactin rise, an engagement marker, was not sustained to day 14 (PMID 40884302)."

### Soticlestat

- **S-1 (lead).** Sentence: "In that Dravet-model paper the printed 33% seizure-free vehicle figure disagrees with its own per-mouse counts (12 of 20 treated and 5 of 22 vehicle seizure-free; exact P = 0.027)."
  Problem: the paper has two cohorts (the 48 treated mice of Table 2 belong to the larger video cohort; the 20 and 22 are the video-EEG cohort, primed by one hyperthermia seizure, compound in the diet); the sentence reads as an efficacy result in a mouse model and does not say the P is LEGEND's.
  Fix: "In the video-EEG cohort of that Dravet-model paper (juvenile Scn1a+/- mice primed by one hyperthermia seizure, compound in the diet) the printed 33% seizure-free vehicle figure disagrees with its own per-mouse counts
  (8 of 20 treated and 17 of 22 vehicle mice had at least one seizure, so 12 of 20 and 5 of 22 were seizure-free; exact P = 0.027, computed here; the paper's text gives p < 0.03). A mouse-model result, not a WWOX one."
- **S-2.** Sentence (front block): "The source figure and supplement give about 26-37% depletion after repeated exposure."
  Problem: no model or age, and the larger second magnitude exists only in the detail. Fix: "... give about 26-37% lower brain 24S-HC than control in uninjured adult mouse brain after repeated exposure (a second magnitude in juvenile Dravet-model mice is given below and is not pooled)."
- **S-3.** Sentence: "(49.6 +- 7.8% of vehicle, 48 treated mice; PMID 34510432)". Fix: "(49.6 +- 7.8 SD, percent of vehicle, 48 treated juvenile mice of the paper's larger cohort; PMID 34510432)"; and "adult mouse hippocampal slices" to "adult male mouse hippocampal slices".

### Carisbamate

- **C-1 (lead).** Sentence: "At abstract depth only, two adult rat studies of carisbamate in spontaneous-seizure models report opposite outcomes: fewer motor seizures in chronic kainate epilepsy (PMID 18494790) and no antiepileptogenic and an equivocal transient antiepileptic effect after head injury (PMID 21123672)."
  Problem: the head-injury abstract states "adolescent rat" and says its findings "contrast with previous preclinical data"; the kainate abstract gives no age; the second half reports an equivocal antiepileptic effect, so "opposite" overstates; "no antiepileptogenic" lacks its noun (the delta itself says "different outcomes").
  Fix: "At abstract depth only, two rat studies of carisbamate in spontaneous-seizure models report different outcomes: fewer motor seizures in chronic kainate epilepsy in male rats (PMID 18494790) and, after fluid-percussion head injury in adolescent rats, no antiepileptogenic effect and an equivocal, transient antiepileptic effect (PMID 21123672)."
- **C-2.** Sentence: "Adult measured plasma puts the recombinant CaV3.1 effect at a higher nominal scale than neuronal firing or synaptic effects."
  Problem: the species of "adult" (healthy humans, in the 27 November note), what is higher than what, and "nominal" are not visible; no number is needed. Fix: "Plasma levels measured in healthy adults place the bath levels at which an effect on recombinant CaV3.1 was seen well above the levels that affected rat neuronal firing or synaptic currents." (wording to be confirmed against the 27 November note).
- **C-3.** Sentences: "so an in vivo event-structure readout exists beside the slice comparison, at n = 3 per genotype" and "Both PMC records are abstract-only by every open route; the masking, EEG and event-type details are open."
  Problem: "the slice comparison" is not described on the card; the absence is stronger than what was tried. Fix: "... beside the slice comparison of the disposition note, at n = 3 per genotype" (or drop the clause) and "Both PMC records were abstract-only by the routes tried on 5 December 2026 (NCBI efetch without a body, PMC page behind a browser check, Europe PMC full-text error); I re-ran efetch and Europe PMC with the same result and the open-access service returned 404."

### Felbamate

- **F-1 (lead, structure).** Register paragraph `continuous_compounds/README.md` line 530, sentence "Reopen the mechanism for an exposure-matched WWOX effect with direct release measurements and preserved physiological recruitment."
  Problem: the generator splits only at "Reopen for/when/if"; so the whole paragraph (summary, additions) prints in "What the analysis found", the next-step block shows the research question, and "Evidence and scientific detail" holds two links.
  Fix: one word, "Reopen the mechanism for" to "Reopen for" (the precedent is ADV-509 S-7). **Verified on a scratch copy** (landed tree 3232a91b3 with only that one word changed, built with `--pages-out`): the felbamate card shows the two-sentence summary in "What the analysis found", "Reopen for an exposure-matched WWOX effect ..." in "What would move it forward", the whole paragraph and the research question in the detail block; section hash
  `1f6ea6c760a1d5c79d6d10b7e2704d8da230d911f360ab72a54297db7985fc95` (468,346 bytes), 242 cards, only `felbamate` differs from the landed build, 0 unreviewed dosing hits. That hash is valid only if landed main is exactly 3232a91b3 plus that one word.
- **F-2.** Sentence: "At [the concentration figure], selected rat assays show weak-drive facilitation, late NMDA suppression or lower spontaneous excitatory event frequency."
  Problem: the figure is an estimate of free parent drug at a pediatric plasma peak (the 27 November note's "exposure anchor"), but the card gives no assay, source or meaning, and a visitor reads it as an effective concentration; it is a concentration-type figure on a public page (pre-existing, not from ADV-526). Fix: ADV decides: name the assays and sources on the card, or remove the figure from the visitor text and keep it in the note.
- **F-3.** Sentence: "cortical pyramidal cells of the Wwox knockout sit at -73.62 mV against -79.25 mV in wild type (40 and 13 cells; PMID 34634460) ... the interneuron contrast is opposite and not significant."
  Problem: the knockout is a neuron-specific conditional line in mouse neocortical slices (layers II/III); the cells come from 15 and 5 animals; the pyramidal contrast is marked P < 0.05 in the source but the card says only "named confound"; the interneuron comparator is wild type plus heterozygote pooled (5 cells, 4 animals) against knockout (6, 5);
  the curve is not stated. Fix: "In mouse neocortical slices of a neuron-specific Wwox knockout (layers II/III), pyramidal cells sit at -73.62 mV against -79.25 mV in wild type (40 cells from 15 animals against 13 from 5; marked P < 0.05 in the source, per-cell test; PMID 34634460), so on an availability curve assumed by the round (midpoint about -55 mV, slope about 7 mV)
  about 93% against about 97% of sodium channels are available ...; interneurons (6 cells, 5 animals, against pooled wild type and heterozygote 5 cells, 4 animals) go the other way and are not significant." In the same block: "when it is removed" to "when magnesium is removed"; "the round's finer details" to "finer details".

## What the cards do not do (checked)

No sentence on the four cards is a dosing, regimen, availability or recommendation claim. The efficacy-like sentences (seizure counts in rats and mice, the Dravet-model counts, the sponsor top line) are each attributed to a species, a model and a depth, and none is carried to WWOX; B-3, S-1 and C-1 are the places where the limit is weakest. Links: 2 file links per card, 8 in all, to GitHub `main`; the notes behind them print drug-level figures (as in ADV-505's observation); they were classified in ADV-510 and are not re-judged. I checked only the four cards' own sentences; whether a visitor should be told anything about the safety record of these compounds is not assessed here (no repository search for it was made).

## Safeguards and challenges

No Write was refused by the auto-mode classifier. The Europe PMC full-text route returned HTTP 500 for all three PMC ids tried (a result; route stopped), the NCBI open-access service returned 404, and the sponsor newsroom page is script-rendered with no list in its HTML. No 403 or challenge page occurred on any route I opened; the routes ADV-526 recorded as refused or captcha-gated (the figure image, the publisher page of the acquired-epilepsy paper) were not tried again. SCI_CODEX not contacted; the held ADV-407 worktree not read; no outside contact; no individual-level detail.

## Cost

`session_model_census.py --json --dir` on this window's project folder, taken before this section was written: 72 turns, model claude-sonnet-5-5 throughout, effort high, birth context 32,487, peak context 175,146, cache read 7,594,246, output 56,358. No delegate.

## Validation rule

- **Decision named:** whether the four cards deploy as they are (expected live section hash `613b355ae0bed5d47aed10ddeadaa409cc77c3750e2599ff7b114f0bef084ecd`) or after a repair round.
- **Minimum useful result:** a blind reading before sources, every printed number against its primary record, the hash and the card diff, exact REPAIR sentences. **Met.**
- **GO action:** deploy as landed if ADV accepts the wording debt (no number fails, no dosing hit); or apply B-1, C-1 and F-1 first (F-1 is one word; the hash after it is given above); S-1 is next in usefulness.
- **NO-GO consequence:** a repair round on the register paragraphs (the cards are generated from them), then a rebuild and `section_check.py`; no source needs re-reading.
- **Inconclusive use:** the 4 December release, the poster and the ILAE abstract are NOT TESTABLE from my route; sentences that rest on abstract depth stay at that depth; the soticlestat front-block numbers were checked against the 27 November note only.
