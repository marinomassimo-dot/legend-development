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

The part below is Part B and was written after the sources were opened.
