# ADV-499 result: first blind reading of the diranersen, fenfluramine and pridopidine cards

Window: SCI, 2026-12-05, own worktree `worktree-sci-adv499`. Research use only; nothing here is medical advice. No dose,
regimen, concentration or exposure figure is written in this record. No edit was made to any card or file other than this
record and its folder `ADV-499/`. (One throwaway edit of the register inside this worktree was used to test a link repair and
was reverted with `git checkout`; the tree was clean afterwards.)

Cost and model: see the cross-session message to ADV (census run at the end).

## Decision, validation rule

- **Decision changed by this result:** whether the three cards go to the deploy as they are or through a repair round, and the
  expected live section hash.
- **Minimum useful result:** every number on the three cards checked at open depth, every finding with an exact sentence and an
  exact fix. Reached.
- **Recommendation:** a short repair round before deploy. Nothing on the cards is a dosing, availability or treatment claim and no
  card number fails, so deploying as is would not be unsafe, but four findings are accuracy-level (F1 omission of the positive
  established-seizure fenfluramine result, P1 a figure placed under the wrong PMID, P2 a non-pridopidine experiment presented as
  pridopidine evidence, D1 the card never says what diranersen is). All repairs are register text, no generator change.
- **GO action (repair round):** apply the REPAIR items below to `continuous_compounds/README.md` (lines 668, 306, 811 and the
  matching comparison row 804 text), rebuild, run `section_check.py` (expect exactly three changed cards), `dose_scan.py`, then
  `repurposing_view.py check`.
- **NO-GO consequence (deploy as is):** live hash is `1c9e4299f3b86d0068b1eac4731cebaccf8fcc60c4b71d1f0df10729579a0945`
  (464 732 bytes, 242 cards); the findings stay open and the pridopidine card stays without a link to its dated note.
- **Inconclusive use:** not applicable; every number was reproduced or attributed.

## Build (landed main, named commit)

- Built from `main` tip **bbe2d0e47** (contains ADV-495 landing a00933c87; `development/main` fetched, nothing newer):
  `framework/scripts/repurposing_view.py package --pages-out <empty dir>` -> "Audited Pages publication with 42 files".
- Section `compound-analyses` sha256 **`1c9e4299f3b86d0068b1eac4731cebaccf8fcc60c4b71d1f0df10729579a0945`**, 464 732 bytes,
  **242 cards** (expected 242).
- Previous build = main tip before ADV-495 (**289e610f8**, the second parent of merge 3e37e0c3f): sha256
  `463228732e73693b829e09393c82c10ff0e08d47816af257ca476a078cfd251d`, 461 492 bytes, 242 cards.
  `section_check.py base new`: added none, removed none, **changed: fenfluramine, pridopidine** (diranersen unchanged since ADV-490).
- `dose_scan.py <pages-out> --reviewed ADV-476/reviewed_nondosing.txt`: **0 unreviewed dosing hits**, 5 reviewed non-dosing
  (index.html 3, two PDFs 1 each), 42 files.
- Scope note: the dose scan covers the rendered package. Files that the cards link to are outside it: the fenfluramine
  `decision.md` (linked from the card) carries plasma-exposure figures with units in its "Paired pediatric exposure" paragraph.
  Not repeated here; ADV decides whether linked repository notes fall under the no-exposure-figure rule.

## Part A (written first)

`ADV-499/PART_A_blind_reading.md`, committed as 94056a560 before any register row, delta, dossier, earlier ADV result or
primary record was opened. **What I had seen before writing Part A:** the assignment text; the build log; the three card HTML
files as emitted; the section's `.ca-*` CSS; the roadmap Standing-method bullets. The cards were read once before the
predictions were typed, so the predictions are informed by that visual read.

## Predictions versus outcome

| Prediction | Outcome |
|---|---|
| P1 all three cards carry at least one REPAIR item | **Confirmed**, 3 of 3 (fenfluramine F1-F5 plus minor, pridopidine P1-P8, diranersen D1-D7) |
| P2 at least one number does not match its primary record (about 60%) | **Partly.** No printed card number fails against its primary record (E1 holds). One *attribution* fails: the "about 90%" sits under the wrong PMID (P1). One delta figure not on the card differs (shift, below). |
| P3 dose scan 0 unreviewed hits | Confirmed |

## Part B: numbers against primary records

Retrieval rule: efetch PMC XML with a `<body>` element = full text; without = abstract-only. Bodies present for PMC13815928,
PMC13525583, PMC13768944, PMC6532531, PMC13116552, PMC13446085, PMC6726422, PMC4414138, PMC3354054, PMC9102397, PMC12756393,
PMC11408257, PMC10287562; **no body** for PMC10198457 (Mackay 36944490) and PMC3728694 (DeVos 23904623): read at abstract depth.
Identifiers resolved (PMID / PMC): Stocker 43106051 / PMC13815928; von Rüden 42054218 / PMC13525583; Sheeni 42545881 / PMC13768944;
Pérez-Pérez 39119787 / no PMC (abstract); Smith-Dijak 31156395 / PMC6532531; Meltzer 42074133 / PMC13116552; Pinkston 42431834 /
PMC13446085; Holt 31433295 / PMC6726422; Lenoir 36075537 (abstract); Chang 25650666 / PMC4414138; Wang 22193544 / PMC3354054;
Shao 35476595 / PMC9102397; Moseley 41487117 / PMC12756393; Ng 38361127 / PMC11408257.

**Fenfluramine** (Stocker pilot; mice, one animal = unit; kainate, male C57BL/6JRj)

| Card number | Primary record | Result |
|---|---|---|
| 8 v 8 analysed of 11 and 8 assigned | paper Methods: fenfluramine n = 11, vehicle n = 8 assigned; Fig. 3 caption n = 8 and 8; figshare workbook `Individual_animal_metadata`: 11 and 8 assigned, 8 and 8 included (3 treated excluded: technical issue, death, no status epilepticus; 1 vehicle animal included with death after day 6) | REPRODUCED |
| paroxysmal discharge in 7 of 8 vehicle, 5 of 8 treated | paper text: one vehicle and three treated animals did not develop discharges; workbook per-animal mean frequency above zero in 7 and 5 | REPRODUCED. Note the paper's text also gives *any epileptiform event* as 7 of 8 vehicle and **6** of 8 treated (discharge or sharp wave); the card's figure is the discharge-only count, which is not said on the card |
| "lower treated means" | per-animal mean discharge frequency, vehicle 0.958 and treated 0.312 events/h (8 and 8) | REPRODUCED |
| contrast shrinks to about a quarter when one control animal is left out | recomputed from all 16 animal means: leaving out vehicle animal ID-41 gives 0.264 of the full difference; leaving out each other vehicle animal gives 0.95 to 1.21, each treated animal 0.93 to 1.26 | REPRODUCED, but only for the single control animal with the highest frequency; the card says "one control animal" |
| exact permutation p about 0.25 | all C(16,8) = 12 870 labellings on animal means: 3 240 at least as extreme, p = 0.2517 (sharp-wave frequency 0.5142) | REPRODUCED. The card prints "about a quarter" and "p about 0.25" in one sentence: two different quantities with the same value |
| two definitions of a discharge not reconciled | Methods: frequency above 5 Hz and at least 5 s; Table 1 current-study row: "HPDs (>20s evolution)" | REPRODUCED |
| authors call the trend descriptive and the follow-up too short | Discussion: "descriptively lower in all treatment groups"; "relatively short follow-up period does not allow us to determine whether the observed effects persist"; conclusion "did not result in a convincing preventive signal ... do not exclude" | REPRODUCED ("too short" is the card's compression) |
| kindling: no overall favourable effect, worse on single days at the higher of two nominal administered levels, post-kindling thresholds unchanged | von Rüden (NMRI mice, n = 11 per group, Fig. 5): "no overall treatment effect", time x treatment interaction, higher seizure severity and longer seizure durations on single stimulation days in the higher-level group, "Postkindling ADTs remained unaffected following drug discontinuation" | REPRODUCED ("favourable" is added to the source's "treatment effect") |
| abstract depth: E1R no effect; antagonist given first prolonged fenfluramine's effect | Pérez-Pérez abstract: E1R "failed to influence electrographic seizure activity"; **"fenfluramine significantly reduced the frequency of electrographic seizure events and their cumulative duration"**; antagonist "rather enhanced and prolonged fenfluramine's antiseizure effects" | REPRODUCED but the card omits the first fenfluramine clause (F1) |
| rat electroshock: metabolite's contribution unlikely important because levels at peak effect were low | Sheeni Discussion: "unlikely to have been important, because the plasma concentrations of the metabolites at time of peak effect were very low (typically 5%-10% ... of the parent)"; "pharmacodynamic effects were primarily mediated by the parent compound" | REPRODUCED. The card's "sharpens which species is active" is weaker than the authors' own sentence. "low" is relative to the parent in the source |

**Pridopidine**

| Card number | Primary record | Result |
|---|---|---|
| amplitude recovered at all three tested levels, frequency only at the middle (PMID 31156395; mouse YAC128 cortical neurons, cells within culture batches) | Smith-Dijak Results: amplitude rise at the lower and higher levels with frequency unchanged; both rise at the middle level; "maximal effect at ... decreasing efficacy at higher and lower" (inverted U) | REPRODUCED. The card groups this under "Level dependence" with a monotonic result (next row) without saying one is bell-shaped |
| ALS iPSC progenitor line, 3 independent differentiations, protection rose across three tested levels (PMID 42074133; human, replicate = differentiation) | Meltzer Methods 4.8: biological replicate = independent differentiation, at least three; Fig. 4 and Fig. 5 captions n = 3; text gives viability increases of 19, 37 and 58 at the three levels | REPRODUCED |
| S1R antagonist weakened potential and caspase readouts | text: mitochondrial-potential gain 47 against 16 with antagonist (p < 0.05); caspase: antagonist "significantly reversed the anti-apoptotic effect" | REPRODUCED |
| viability panel has no antagonist arm; text and figure use different denominators | Fig. 5 caption: pridopidine levels only, "normalized to untreated controls (set to 100%)"; text: "58% relative to tunicamycin-treated cells" | REPRODUCED |
| GSE126075: SIGMAR1 higher in progenitor library, WWOX not lower there, SIGMAR1 lower in neurons by about the library-wide shift; single libraries, no variance | merged TPM table (4 columns, one library per stage and condition, 9 427 genes). SIGMAR1 progenitor 55.62 to 122.17 (log2 +1.135), neuron 42.04 to 18.24 (log2 -1.204); WWOX progenitor 2.90 to 3.35 (log2 +0.207), neuron 2.54 to 0.52 (log2 -2.30); library-wide neuron shift, median log2 of knockdown over control = -1.43 (genes with TPM >= 1 in both, 6 859 genes), -1.49 (all 9 026); progenitor shift +0.19 | REPRODUCED. **DIFFERENT NUMBER on the delta side only**: the delta (B9) gives the shift as about -1.3 and SIGMAR1 as -1.18; my recompute gives -1.43 and -1.20. SIGMAR1 is about 0.2 log2 less reduced than the shift, so "about the library-wide shift" holds; the card prints no shift figure |
| about 90% of cortical-astrocyte Ntrk2 at P28, mouse | **Holt 2019 (PMID 31433295)**: "nearly 90% of all Ntrk2 expression in cortical astrocytes attributed to TrkB.T1" (151.91 and 19.30 FPKM, 151.91/(151.91+19.30) = 88.7%, PND 28, n = 5 replicates). Not in Pinkston (the only PMID the card cites for this clause; no "90" text in PMC13446085) | NUMBER REPRODUCED, **ATTRIBUTION FAILS** (P1) |
| TrkB.T1 deletion lowered glutamatergic contacts yet improved rotarod latency (PMID 42431834) | Pinkston: "reduced glutamatergic synapse formation and astrocyte-synapse interactions in the motor and barrel cortex"; rotarod "significantly better ... on Days 2 and 3" (day 3 interval printed -66.81 to -21.98; day 1 includes zero); latency-to-fall averaged over 4 trials per animal | REPRODUCED; "contacts" merges two measures (P1) |
| PMID 36075537, 36944490 at abstract depth | 36075537: pridopidine rescued BDNF/TrkB trafficking in a Huntington-model chip; **36944490: no pridopidine in the abstract**, a YAC128 mEPSC and glutamate-release study | REPRODUCED; second is context, not a pridopidine experiment (P2) |
| NTRK2 contrasts held on the l_ergothioneine note | `continuous_compounds/l_ergothioneine/plasma_and_development_20261126.md` exists | REPRODUCED (slug is raw, P3) |

**Diranersen** (card numbers: pT181, S396, S404, "five rows")

| Card claim | Primary record | Result |
|---|---|---|
| WWOX-null mice pT181-Tau aggregate immunoreactivity higher (hemisphere sections) | Chang 2015: "pT181-Tau aggregates were significantly increased in the brain hemisphere sections of the 3-week-old Wwox knockout mice"; Fig. 5D caption n = 5, unit not stated; systemic knockout surviving about a month; the paper's subject is TPC6A aggregation | REPRODUCED. Age and "systemic knockout" are not on the card |
| WWOX limits GSK3beta-dependent Tau phosphorylation at S396 and S404, cell-free | Wang 2012: in vitro kinase assay, S396 and S404 "reduced in a dose-dependent manner by GST-WWOX" (Fig. 4b) | REPRODUCED |
| Tau reduction lowered seizure measures: Dravet model vs non-targeting ASO; chemoconvulsant; kainate | Shao: Tau-ASO vs NT-ASO reduced sudden death and epileptiform activity in Dravet mice (P = 0.0277 on survival); DeVos abstract: Tau-lowering ASO, two chemically induced seizure models; Moseley: Tau knockout, status epilepticus 17/44 against 42/49 | REPRODUCED. In Moseley, Tau-knockout mice that had status epilepticus still developed spontaneous seizures (10/17), and without it 8/29 against 2/7; the paper concludes knockout mice "develop acquired TLE" |
| lowered baseline network activity in human iPSC neurons | Ng: MAPT-/- neurons "exhibited marked impairments in neuronal activity across all parameters quantified"; Fig. 3 title "reductions in neuronal activity and protection from Abeta-driven hyperactivity" | REPRODUCED; the authors' word is "impairments", the card's is neutral (D3) |
| depletion marked, dose-dependent by MAPT allele number, not complete | Ng: "MAPT dose-dependent expression pattern ... marked reductions ... but not a complete elimination" | REPRODUCED (the source's own wording; "dose" here means allele copy number) |
| kainate counts descriptive, group-size mismatch inside the source | Moseley: Tau-knockout 17 + 29 = 46 against the 44 in Fig. 1A; wild type 42 + 7 = 49 | REPRODUCED |
| Dravet denominators in a supplement not read; five rows not read | README "Open rows": exactly five rows (one is the sponsor update) | REPRODUCED |
| its own human data are CSF total-Tau change from baseline, open-label extension subgroups, adults with mild Alzheimer's disease, not placebo-adjusted | README row Mummery 2023 (PMC10287562, body present) | REPRODUCED. Compound identity: the trial paper names it MAPTRx (ISIS 814907 / BIIB080); the README states the pairing with the name diranersen is taken from the register. Check made here, 2026-12-05: ChEMBL molecule search for "diranersen" 0 hits, PubChem name lookup not found, ChEMBL record for BIIB080 lists only "Biib-080/Biib080" synonyms; one web search (query "diranersen BIIB080 MAPTRx international nonproprietary name", standard mode) returned sponsor and secondary pages whose titles and snippets call diranersen the current name of BIIB080 and MAPTRx and describe it as an antisense oligonucleotide targeting MAPT. Snippet depth only, pages not opened; whether diranersen is an INN not confirmed |

Label summary over the 26 rows above: 24 REPRODUCED (several with a wording note), 1 ATTRIBUTION FAILS (the 90% figure, P1), 1 DIFFERENT NUMBER outside the card (the library-wide shift in the delta), 0 NOT REPRODUCED.

## Part B: whole-card comparison and REPAIR items

Findings are ordered by how much a visitor could be misled. "Fix" is exact text for ADV to apply to the register
(`continuous_compounds/README.md`); none needs a generator change. Line numbers are main bbe2d0e47.

### Fenfluramine (register line 668)

- **F1 (selective omission).** Sentence: "At abstract depth only, the sigma-1 positive modulator E1R had no effect in established-seizure kainate mice and a sigma-1 antagonist given first prolonged fenfluramine's effect there." Fix: "At abstract depth only, in established-seizure kainate mice fenfluramine reduced the frequency and cumulative duration of electrographic seizure events, the sigma-1 positive modulator E1R had no effect, and a sigma-1 antagonist given first prolonged fenfluramine's effect." Reason: the card quotes the weaker or negative contrasts (early treatment, kindling) but leaves out the one favourable result of the same group, which the delta (A1) enters.
- **F2 (dose-comparison wording).** Sentence: "In a separate kindling-acquisition experiment fenfluramine showed no overall favourable effect, was worse on single days at the higher of two nominal administered levels, and left post-kindling thresholds unchanged." Fix: "In a separate kindling-acquisition experiment in mice (11 per group) fenfluramine showed no overall treatment effect; seizure severity and seizure durations were higher on some single stimulation days in the group given the higher of its two tested levels, and post-kindling thresholds were unchanged after the drug was stopped." No amount is added; "levels" is by order only.
- **F3 (leave-one-out).** Sentence: "...and a contrast that shrinks to about a quarter when one control animal is left out (an exact permutation on animal means, run in this review, gives p about 0.25)." Fix: "...and the difference in mean discharge frequency falls to about a quarter of its size when the control animal with the highest frequency is left out (leaving out any other single animal changes it by no more than about a quarter either way); an exact permutation on the 8 v 8 animal means, run in this review from the deposited workbook, gives p about 0.25."
- **F4 (the disposition is not on the card).** Sentence: "Source-reviewed additions of 2026-12-05, each at its stated depth and none changing this disposition." The generator removes the bold lead sentence ("Fenfluramine parked for WWOX disease-modification trial priority"), so "this disposition" has no antecedent on the card (the tag says "Follow-up deferred"). Fix: "...none changing the disposition (parked for a WWOX disease-modification pediatric trial; follow-up deferred)." The rest of the register line is unchanged.
- **F5 (no paper is named).** The card has no PMID. Fix, inline: "early-treatment mouse pilot (PMID 43106051 ...)", "kindling-acquisition experiment (PMID 42054218)", "At abstract depth only (PMID 39119787) ...", "acute rat electroshock study (PMID 42545881)"; replace "the closed full text of the established-seizure paper" by "the closed full text of PMID 39119787".
- Minor: "because its levels at peak effect were low" -> "because its levels at peak effect were low relative to the parent"; "(male kainate mice, ... 8 v 8 analysed of 11 and 8 assigned)" -> "(male kainate mice; 11 treated and 8 vehicle animals assigned, 8 and 8 analysed)"; "any paroxysmal discharge" -> "any hippocampal paroxysmal discharge (6 of 8 treated animals had any epileptiform event, discharge or sharp wave)"; the opening "establish exposure" (three items including conflicting assays) -> "bear on exposure and on the active species but leave ... unresolved"; the card has no "What is still uncertain" block and no role line (generator behaviour for a paragraph-sourced card; not repaired by text).

### Pridopidine (register line 306 feeds the evidence links; the card text is in the comparison row 804)

- **P1 (figure under the wrong PMID).** Sentence: "Astroglial TrkB.T1 (about 90% of cortical-astrocyte Ntrk2 at P28, mouse) deletion lowered glutamatergic contacts yet improved rotarod latency (PMID 42431834), so structure and performance can dissociate." Fix: "Astroglial TrkB.T1 (nearly 90% of cortical-astrocyte Ntrk2 transcript at P28, mouse, PMID 31433295) deletion lowered glutamatergic synapse numbers and astrocyte-synapse contacts yet improved rotarod latency on days 2 and 3 (PMID 42431834), so structure and performance can dissociate."
- **P2 (context presented as pridopidine evidence).** Sentence: "At abstract depth only: chip BDNF/TrkB trafficking (PMID 36075537) and YAC128 miniature versus evoked release (PMID 36944490)." Fix: "At abstract depth only: pridopidine rescued BDNF/TrkB trafficking in a Huntington-model chip (PMID 36075537); and, as context that is not a pridopidine experiment, YAC128 miniature versus evoked glutamate release (PMID 36944490)."
- **P3 (raw slug).** Sentence: "NTRK2 contrasts of organoid and mouse bulks are held on the l_ergothioneine note." Fix: "NTRK2 contrasts of organoid and mouse bulks are held on the L-ergothioneine card's development note (linked below)", with the link of P4.
- **P4 (link to the dated note, no generator change).** The card is not link-free as the assignment states: it carries the permalink, "Related investigation" (#INV-07, resolves) and one evidence link "Dossier and replay". What it lacks is a link to the dated note it names. The evidence links of this card come from the checkpoint paragraph at register line 306 (`programme_cards`, `dossier_links`; the first link fixes the slug, keep it first). Fix: append to the end of line 306
  two markdown links in the register's own form, separated by ` · ` as on the fenfluramine line: label `Reviewed additions of 2026-12-05` pointing at `pridopidine/reviewed_delta_20261205.md`, and label `Development contrasts of NTRK2` pointing at `l_ergothioneine/plasma_and_development_20261126.md` (paths relative to `continuous_compounds/`, written `[label](path)`).
  **Tested** on a throwaway edit in this worktree (reverted): rebuild gives 242 cards, exactly one changed card (pridopidine), three evidence links, section sha256 `f9634b34f870869546505ed19a3814b650a39a1f1da9f44bc89e414732f43090` (465 196 bytes). Nothing is removed, so the card is not deleted. (The fenfluramine card has its dated note linked the same way, from line 668.)
- **P5 (comparator).** Sentence: "SIGMAR1 reads are higher in the progenitor library, where WWOX is not lower, and lower in neurons by about the library-wide shift". Fix: "SIGMAR1 reads are higher in the knockdown progenitor library than in its control, where WWOX is not lower, and lower in the knockdown neuron library than in its control by about the library-wide shift (the shift is a general reduction of reads in that library, so the SIGMAR1 change is not specific)".
- **P6 (internal vocabulary, clipped nouns).** "A mature-BDNF receiver control is an inference of the reviewed round, not a source fact, and is not entered." -> "A mature-BDNF receiver control is a design idea from the review, not a finding of any source, and is left out of this card." "weakened potential and caspase readouts" -> "weakened the mitochondrial-membrane-potential and caspase readouts"; "S1R" and "SIGMAR1" equated once ("sigma-1 receptor (S1R, gene SIGMAR1)"); "IP₃ channel", "MCU", "CAGE" spelled out once each.
- **P7 (recommendation-shaped sentence, residual from the earlier text).** In the details: "Retain as a conditional ex vivo SIGMAR1 perturbation and defer systemic pediatric WWOX priority." Fix: add "(a priority for laboratory work, not advice about treating anyone)". The text is older than ADV-495; flagged because it is the only sentence of the three cards that reads as a recommendation.
- **P8 (whole-card length).** The "What is still uncertain" block is about 330 words and mixes the original limits with the dated additions; a visitor meets the limit that "juvenile unbound brain exposure remains unresolved" before six paragraphs of additions. Optional: put "Source-reviewed additions of 2026-12-05" in the details and keep the three original limits in the block (text move, no generator change).

### Diranersen (register line 811)

- **D1 (identity never stated).** The card says "other antisense oligonucleotides" and "not from diranersen" but never says what diranersen is. Fix: start the "What is still uncertain" block with "Diranersen is an antisense oligonucleotide that lowers Tau (MAPT) production; its trial paper calls it MAPTRx (BIIB080)." (the dossier states the Tau-lowering antisense identity; the pairing of the register name with MAPTRx/BIIB080 is the dossier's register-based pairing, corroborated at snippet depth above).
- **D2 (efficacy-shaped sentence away from its limit).** Sentence: "Tau reduction (knockout or other antisense oligonucleotides) lowered seizure measures in a Dravet mouse model against a non-targeting ASO and in chemoconvulsant and kainate models, and lowered baseline network activity in human iPSC neurons." Fix: "In mice, Tau reduction by knockout or by other antisense oligonucleotides (not diranersen) lowered seizure measures in a Dravet model against a non-targeting antisense oligonucleotide and in chemoconvulsant and kainate models; none of this was tested in a WWOX model."
- **D3 (valence of the network result).** "...and lowered baseline network activity in human iPSC neurons" -> "...and Tau-knockout human iPSC neurons showed lower baseline network activity, which the authors call an impairment". And "dose-dependent by MAPT allele number" -> "graded by MAPT allele number (copy number, not an administered amount)".
- **D4 (availability and programme).** "Its own human data are ... Later-phase programme status is unverified at source" -> "Its own human data are ... in adults with mild Alzheimer's disease; no source read here states the status of any later-phase programme." Reason: the current sentence implies a programme exists without saying so.
- **D5 (undefined terms).** Spell "non-targeting ASO" at first use (D2 does), "CSF" -> "cerebrospinal fluid (CSF)", add "3-week-old systemic knockout mice" to the Chang clause (the knockout survives about a month), and make "(see the lithium card)" read "(see the lithium card in this section)"; the generator cannot link inside text.
- **D6 (the apparent contradiction).** "pT181-Tau aggregate immunoreactivity is higher (hemisphere sections)" followed by "a Tau signal in WWOX-null neurons is not shown": add "(whole-hemisphere sections, not neuron-resolved)" to the first clause.
- **D7 ("five rows").** -> "five items are listed as not read in the dossier (one is the sponsor update)".
- No change needed: the ASO sentences contain no recommendation of an oligonucleotide for WWOX disease; "What would move it forward" is a laboratory design (per-well knockdown depth) and the dossier states "no dose is proposed".

### Checks that found nothing

- No card prints a dose, regimen, mg/kg, concentration or exposure figure; the dose scan has 0 unreviewed hits.
- "higher of two nominal administered levels" names levels by order only; the source's amounts are not carried (F2 keeps that).
- No raw enum on the three cards other than the slug of P3; tags read "Assessment available", "Follow-up deferred", "Targeted comparison". No untranslated passage (section is English). The `#INV-07` and `#INV-09` anchors resolve.
- No clipping: `.ca-facts dd` has no line-clamp in the shipped CSS.

## Method notes

Recomputed from source rows, not summaries: the figshare workbook of Stocker (doi 10.6084/m9.figshare.35002810, md5 38efc9e1957b49ced055b8d0d84dcce2, sheets `Individual_animal_metadata`, `Seizure_parameter`) and the GEO merged TPM table GSE126075. Scripts in `ADV-499/scripts/` (paths point to a temporary directory; the inputs are the two public files). A 403 or challenge page was not met in this window. The source PMC XML files contain dose and concentration figures that were read for verification only and are not copied anywhere in this folder.

## Classifier and safeguard events

None. No Write was refused.
