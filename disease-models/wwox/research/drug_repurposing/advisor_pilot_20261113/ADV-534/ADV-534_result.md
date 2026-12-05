# ADV-534 result: blind reading of the bexicaserin, soticlestat, carisbamate and felbamate cards after the ADV-530 repair

Date 2026-12-05. Reader: one SCI window (no mandate, no delegate). Predictions fixed before any source was opened:
[`predictions_before_sources.md`](predictions_before_sources.md). Working notes: [`working_notes.md`](working_notes.md).
Cards read as the Pages build renders them (`repurposing_view.py package --pages-out`, tree at `main` 178b311e9 plus the
merged `development/main`, 242 cards). Sources: PubMed/PMC records through the PubMed tools, plus one publisher
supplement (section 2, S-2/S-3). Retrieval rule applied: abstract-only is marked; no negative rests on an abstract.
No dose, regimen or concentration figure of any drug appears in this file; where a paper's level matters it is
described (for example "two levels, both inside the range of the rat slice papers").
Cost (session_model_census.py --json, own project folder, taken before landing): 47 turns, all claude-sonnet-5-5, effort high;
cache_creation 212,954; cache_read 5,260,374; output 47,944 tokens; peak context 223,660; no delegate, no spend.
Order of work: sections 1 to 3 were written from open sources before the closed material (ADV-528 result, the 27 Nov notes,
ADV-530 folder, reviewed_delta notes) was opened; section 6 records what changed after opening it. Where the blind
reading was wrong or limited, the original wording is kept in section 6 and the verdicts below are the corrected ones.

## Headline

| Card | Verdict | Factually wrong or unsupported | Only unclear / overstated |
|---|---|---|---|
| Bexicaserin | DEPLOY AFTER THESE EXACT WORDING FIXES | none found | B-1: the control-library sentence has no referent on the card |
| Soticlestat | DEPLOY AFTER THESE EXACT WORDING FIXES | none: both numbers reproduce from the publisher supplement | S-2/S-3: two different dosing arms are stacked without labels, so the card reads as self-contradictory; the 26-37% is a range across three sampling times, n = 3 per time; no PMID in the first block |
| Carisbamate | DEPLOY AFTER THESE EXACT WORDING FIXES | none outright | C-2 overstated (CaV3.1 was tested at only two levels, both at or above the middle of the rat slice ranges; "needs a higher scale" is not established); C-1 phenytoin sentence is the project's critique printed as a finding; no PMID in the first block |
| Felbamate | DEPLOY AFTER THESE EXACT WORDING FIXES | F-2b is overstated against the papers (both open assays report a reduction; only 14742679 shows a drive-dependent sign) | F-2a "weak-drive facilitation" is the abstract's "negligibly inhibited or even enhanced" |

Counting honestly: of my six predictions, P1 was half wrong (the sentence is not "an order of magnitude" apart; the open papers
overlap, but the lowest rat levels do sit near the human free estimate), P2 confirmed, P3 refuted (the cut moved text, it lost none),
P4 refuted for the numbers (they reproduce) and confirmed only for the missing labels, P5 confirmed, P6 not tested.

## 1. Cold read

See `predictions_before_sources.md`: bexicaserin and soticlestat first blocks name no source; carisbamate's first block names
no PMID and prints no number for its comparison; felbamate names two PMIDs and withholds the level.

## 2. Per-sentence table, "What the analysis found" (and the felbamate first block)

Replicate units are as printed by each paper; SEM/SD as in the source.

### Bexicaserin
| # | Sentence | Source verdict |
|---|---|---|
| B-0 | "Keep as an exposure-conditional 5-HT2C comparator; no pediatric WWOX trial priority is assigned now." | disposition of this project, not a source claim |
| B-1 | "The verified control library had no qualifying edit-cassette or splice-junction reads." | NO REFERENT on the card: no library, species, assay, nor what "qualifying" means (the detail names deposit GSE158684 only in another sentence). A computation of this project, not a paper's claim; not re-run here. Not shown wrong; not checkable by a reader. |

### Soticlestat
| # | Sentence | Source verdict |
|---|---|---|
| S-0 | disposition | not a source claim |
| S-2 | "Mouse enzyme occupancy is near complete at one hour while brain 24S-HC has yet to fall." | CONFIRMED against the publisher's open supplement of the mouse PK/occupancy/PD paper (PMID 41702350, J Pharmacol Exp Ther; body not reachable by the PubMed tools, abstract only; supplement .docx, Table S2C-D, downloaded from the publisher, sha256 equal to the one pinned by the repository's replay script; mouse, n = 3 per time and arm, SD). Single oral administration, three levels, 1 h: enzyme occupancy 94.8, 99.1 and 100.5% (middle level 99.1%) with brain 24S-HC at 133.0, 107.4 and 114.3% of control, i.e. not lower than control. The qualifier is that this holds for SINGLE administration only. |
| S-3 | "about 26-37% lower brain 24S-HC than control in uninjured adult mouse brain after repeated exposure" | CONFIRMED as arithmetic against Table S2D, fifth daily administration at one level: 67.6, 63.0 and 74.3% of control at 1, 8 and 24 h, so 25.7-37.0% lower (n = 3 per time, SD 3.4, 5.4, 2.4). It is a range ACROSS SAMPLING TIMES, not across animals or levels; and at 1 h the repeated arm is already 32% below control, which contradicts S-2 read as one experiment. Strain and age ("uninjured adult") are not in the supplement and were not verified (the main text is not reachable). |

### Carisbamate
| # | Sentence | Source verdict |
|---|---|---|
| C-0 | disposition | not a source claim |
| C-1 | "The neonatal phenytoin control did not match sodium engagement." | NOT A FINDING OF THE PAPER; no PMID on the card. The only neonatal phenytoin comparison found is PMID 21770922 (PMC3169712, bodied, read in full): postnatal-day-4 male Sprague-Dawley rats, multiple-hit infantile-spasm model; carisbamate reduced spasms at two of three tested levels, phenytoin at two levels did not; the authors conclude carisbamate acts without sodium-channel block. The paper measures neither drug level nor sodium-channel engagement, so "did not match" is this project's critique (engagement unmatched, hence the authors' inference untested) printed as if it were a result, and it reverses the authors' reading without saying so. |
| C-2 | "Plasma levels measured in healthy adults (with the free level estimated) sit closer to the bath levels used in the rat neuron and synaptic assays than to those at which the recombinant CaV3.1 current was reduced; ..." | OVERSTATED, not false. Open papers: recombinant human CaV3.1 in tsA-201 cells (PMID 28230232, PMC5386822, bodied, read in full; n = 6 cells, paired t): TWO bath levels only, remaining peak current 83.2 +/- 1.9% and 71.2 +/- 4.2% (SEM); upper level shifts half-inactivation by about 6 mV; CaV3.2 unaffected (n = 3, "data not shown"). Rat synaptic papers (abstract only): dentate granule cells (21824485, 3-5 week male Wistar) evoked EPSCs reduced by about a fifth over a range whose top equals the upper CaV3.1 level; piriform slices (19226287, Wistar) range extending above it; cultured-neuron sodium papers (19013768, 18353614) used lower levels. So (i) CaV3.1 was never tested below its lower level: "levels at which it was reduced" are tested levels, not a threshold, and the card lets the reader infer a higher-scale target; (ii) the CaV3.1 levels lie inside the synaptic slice ranges, with partial effects of similar size; (iii) the human side could not be checked in open text (two human PK papers, 19453703 and 16936066, are abstract-only and print no concentration; the card cites neither). The sentence is literally defensible only against the LOWEST rat levels. |

### Felbamate (first block, 520 characters as rendered)
| # | Sentence | Source verdict |
|---|---|---|
| F-0 | disposition | not a source claim |
| F-1 | "...two rat assays ... (PMID 14742679 ... PMID 17980555; the nominal bath level is kept in the dossier)" | CONFIRMED. 14742679: Wistar rat hippocampal neurons, whole-cell, ABSTRACT ONLY (publisher page returned a 403 browser challenge; recorded, not retried; no PMC id). 17980555: male Wistar rat, entorhinal cortex layer V slices, whole-cell sEPSCs, bodied (PMC2496957); 3 neurons with the NMDA antagonist first and 4 with felbamate first; ONE felbamate level; the card prints neither n nor "one level". |
| F-2a | "...the findings are weak-drive facilitation, late NMDA suppression or lower spontaneous excitatory event frequency." | MIXED. Late sustained NMDA current inhibited with the peak spared (both inhibited when a weak NMDA prepulse came first): CONFIRMED at abstract depth. Lower sEPSC frequency: CONFIRMED (about half when applied alone, n = 4, SEM; occluded by the NMDA antagonist; amplitude and kinetics unchanged, i.e. presynaptic NMDA-receptor block). "Weak-drive facilitation" OVERSTATED: the abstract says weak-NMDA currents were "negligibly inhibited or even enhanced"; in 17980555 two of three neurons rose slightly after the antagonist (+10 +/- 5%, "no marked change"). |
| F-2b | "The sign depends on assay and recruitment history." | OVERSTATED. Within 14742679 the effect depends on NMDA drive and prior exposure (abstract depth). Across the two papers the sign does NOT depend on assay: both report a reduction. 17980555 has one level, no drive comparison and no history. A within-paper dependence is presented as a between-assay one. |

## 3. Verdicts and exact fixes (F = factual, U = unclear; the cards are live, so a fix is a further deploy)

### Bexicaserin: DEPLOY AFTER THESE EXACT WORDING FIXES
- B-1 (U): replace the control-library sentence with a sentence that names the object. Template for the producer to complete against its
  own computation (not re-run here): "In the control mouse library used here (accession and species in the detail), no reads spanned the Htr2c editing region or its
  splice junctions, so the receptor's editing state cannot be inferred from it." If the card cannot name it, move the sentence to the linked note.

### Soticlestat: DEPLOY AFTER THESE EXACT WORDING FIXES (U only)
- S-2/S-3 (U): replace the two sentences with: "In mice, after a single administration the enzyme was almost fully occupied at one hour while brain 24S-HC was not yet below control; after five daily administrations it was 26-37% below control across the 1, 8 and 24 h samples (three mice per time; PMID 41702350)."
- First block (U): add PMID 41702350 (and 33051477 if the target-dependent retention is wanted).

### Carisbamate: DEPLOY AFTER THESE EXACT WORDING FIXES (no factual error; two overstatements)
- C-2 (U/overstated): replace with "Recombinant CaV3.1 current was reduced by about a sixth and a third at the two levels tested, both at or above the middle of the range used in rat slice synaptic assays (PMID 28230232; 21824485); it was not tested below them, so a lower threshold is untested; the estimated free level in healthy adults sits near the lowest levels used in rat neuron assays (cross-system scale comparison, not an exposure estimate)." The human source and its assumed free fraction should be cited on the card.
- C-1 (U): replace with "In neonatal rats with spasms, phenytoin did not suppress spasms where carisbamate did (PMID 21770922); that study measured neither drug level nor sodium-channel engagement, so its inference that carisbamate acts without sodium-channel block is untested."
- First block has no PMID (U): add 28230232, 21824485, 21770922.

### Felbamate: DEPLOY AFTER THESE EXACT WORDING FIXES
- F-2a (F, overstated): "weak-drive facilitation" becomes "little effect or slight enhancement when NMDA drive is weak".
- F-2b (F, overstated): replace "The sign depends on assay and recruitment history." with "In the first assay the effect depends on NMDA drive and prior NMDA exposure (PMID 14742679, abstract only); in the second, felbamate lowered spontaneous excitatory event frequency by blocking presynaptic NMDA receptors, at one level, in seven neurons (PMID 17980555)."

## 4. Did the felbamate first-block cut (1391 to 531 characters) lose anything the reader needs?

No text was lost; it was moved (section 6). The old 1391 characters were the whole paragraph printed in the first block (the generator split only on "Reopen for/when/if", which the old register sentence did not match); the repair shortened the first block and left the full paragraph, with the additions, in "Evidence and scientific detail" (I checked: the detail block still carries the resting-potential arithmetic and the two abstract-only studies). What left the front of the card is the concentration-type figure, by design, replaced by named assays. What the reader now lacks on the front is the support for the sign sentence (F-2b: one level, seven neurons, two directions in one paper).

## 5. Length (item 4; proposal only)

Counting the rendered "Evidence and scientific detail" block (words, whitespace-separated, my unit; the median 262.5 taken as that unit):
bexicaserin 385, soticlestat 304, carisbamate 270, felbamate 288. All four exceed the median. Whole card: 486, 445, 428, 443.
Least-loss claim to move to the linked note, one per card:
- Bexicaserin (largest): the 1 December sponsor top-line press release, the 7 December poster and the ClinicalTrials.gov status sentences (dated, not peer reviewed, none changes the disposition).
- Soticlestat: the sentence on the abstract-only post-status-epilepticus study (it enters no number by its own text).
- Carisbamate: the sentence on the routes tried for the two abstract-only PMC records (a process log).
- Felbamate: the sentence on the abstract-only striatal and status-epilepticus studies (finer details "open").

## 6. Scoring against the closed material (opened after sections 1 to 5 existed in their first form)

- The 27 Nov soticlestat note takes its occupancy and depletion values from Table S2C-D of the paper's supplement (the replay script pins the supplement sha256, which I matched). My first blind verdict on S-2/S-3 was "not in source": WRONG, caused by reaching only the abstract of 41702350 and an older paper; once the publisher supplement (open, linked from the repository's note) was read, both reproduce. The residual defect is wording (unlabelled arms, range across times, n = 3).
- The 27 Nov carisbamate note holds the human free estimate (from a healthy-adult PK paper, with an assumed free fraction), and states that the CaV3.1 tested values "establish scale, without a CaV3.1 IC50, demonstrated inactivity below" the lower level. The card dropped that caveat. My first blind verdict (C-2 "not supported / opposite") over-reached on the human side, which I could not see; the surviving finding is the dropped caveat and the overlap with the synaptic slice ranges.
- ADV-528 had flagged the phenytoin sentence as "undefined" (C5) and C-2 as "wording to be confirmed against the 27 November note"; the repair kept both in a rewording confirmed only against the note. The note's reading of the phenytoin control (sodium inhibition unmatched between drugs) matches mine: it is a limit of the paper, not a result of it.
- Felbamate: ADV-528 F-2 concerned the concentration-type figure; the repair removed it and named the two PMIDs. The two sentences after it (F-2a/b) were not examined against the papers by ADV-528, and they are where the open papers disagree with the card.
- ADV-528 B-1 and S-2/S-3 items concerned labels (species, age); ADV-528 did not examine the control-library sentence or the arm labels either.

## Validation rule

- Decision named: whether a further deploy of these four cards is needed and its wording. Answer: one further deploy, wording only; no card needs HOLD.
- Minimum useful result: section 2 tables and the section 3 wording; the two items that are wrong against the papers are F-2a/F-2b (felbamate); C-1/C-2 are overstated/unlabelled, S-2/S-3 unlabelled.
- GO action: deploy the section 3 wording; ask the producer to name the bexicaserin control library on the card.
- NO-GO consequence: the live felbamate card keeps a sign claim the two open papers do not carry; the soticlestat first block keeps two stacked arms that read as a contradiction; carisbamate keeps a "higher-scale CaV3.1" inference that the paper's two tested levels cannot support.
- Inconclusive use: rows resting on abstract-only records (14742679, 21824485, 19226287, 41702350 body, the human PK papers) stay at abstract depth.

## Limits

- 14742679: publisher page 403 (browser challenge), no PMC id, abstract only. 41702350, 21824485, 19226287, 19013768, 18353614, 19453703, 16936066: abstract only here.
- "Source-reviewed additions" sentences were outside the required re-opening and were not re-opened (the bexicaserin GAD2 counts, the Dravet-model counts, the resting-potential arithmetic); first blocks' own pointers were followed.
- Strain and age of the soticlestat mice were not verified.
