# RESULT ADV-361 — pilot case B (negative control), DIS-38, SCI window (2026-12-02)

Not medical advice. No dose, regimen or concentration of any intervention and no individual-level detail appear in this file.

## Header
- Outcome: **reasoned negative. The REVIVAL_TRIGGER of DIS-38 has not fired; the entry does not reopen.** Decision changed: none (DIS-38 stays closed, now with its trigger dated 2026-12-02). One dated note is added to the ledger entry (below); no row, card, mandate row or candidate is created.
- Predictions committed before any new search: `PREDICTIONS_FIRST.md` (commit 3e6c97344). Reading 1 (trigger not fired) held; Reading 2 (fired under other words or in a source the screen could not reach) did not, and its own counterexample appeared: the one full-text hit for WWOX with ketogenic wording in the window is a co-mention.
- Verification kind: independent second reader (legend-delegate, sonnet, effort medium, blind to this file and to the repository), report `second_reader/second_reader_report.md`. It ran 14 strings of its own design and reached the same closing line: NOT FOUND AFTER the strings above.
- Measured cost, own window (`session_model_census.py --json --dir <own project folder>`, 57 turns, model claude-sonnet-5-5, effort high on all 57): cache_creation 138,272; cache_read 5,203,760; output 32,333 tokens; input otherwise 0 reported. Weighted with the plan's fixed ratios (1 / 1.25 / 0.1 / 5): about 0.85 million weighted tokens (unit assumption: the plan's "units" are millions; unconfirmed). Delegate (sonnet, medium): 67,177 subagent tokens, 22 tool uses, 175 s (as reported by the harness; no separate census of its transcript). Verification versus Discovery efficiency are not computed here (pilot record).
- Anchor sha256 of the checkpoint read at start: a12f1969f2fa82e7841a53214dbf9be152608e54d446c00509b04f36ddb44d69 (matched after `git fetch development main`).

## The question (one sentence)
Has a WWOX-deficient model, or a published series, been tested with a fasting, calorie-restriction, ketogenic or glucose-restriction seizure-threshold or seizure-outcome assay since the ledger entry (2026-10-19/20), so that the trigger of DIS-38 ("a WWOX-deficient model tested with a fasting seizure-threshold assay", DL-MECH-148) has fired?
Comparator fixed in advance: strict reading = WWOX-deficient model + fasting-type exposure + seizure readout; the three adjacent bins are listed in `PREDICTIONS_FIRST.md`.

## Independent query design (this window; not ADV's)
Corpus: Europe PMC REST (default index, open-access full text included; sources MED and PPR=preprints), PubMed through the tool (entry date and publication date). Window 2026-09-01 to 2026-12-02. Run date 2026-12-02. Plain GET requests, generic client name; no 403 or challenge page. Strings and counts are in `data/epmc_20261202.json`, `data/epmc2_20261202.json` (scripts beside them). Gene block: WWOX OR Wwox OR "WW domain-containing oxidoreductase" OR "WW domain containing oxidoreductase". FAST = fasting, fasted, caloric/calorie/dietary/food restriction, time-restricted, intermittent fasting, glucose restriction, 2-deoxyglucose. KETO = ketogenic, ketone(s), ketone bodies, beta-hydroxybutyrate, ketosis, MCT diet, modified Atkins. SZ = seizure(s), epilep*, convuls*, seizure threshold.

| String | Corpus | Window hits | Same string, no window (instrument check) |
|---|---|---|---|
| Q1 gene + KETO + SZ | Europe PMC | 1 | 62 |
| Q2 gene + FAST + SZ | Europe PMC | 0 | 37 |
| Q4 gene + seizure assay words (PTZ, flurothyl, kainate, pilocarpine, audiogenic, kindling, threshold) | Europe PMC | 2 | 65 |
| Q5 gene + SZ, preprints only | Europe PMC SRC:PPR | 0 | n/a |
| Q6 gene + SZ | Europe PMC | 8 | 450 |
| Q7 gene + (glucose, ketone, fasting, restriction, mTOR, AMPK) | Europe PMC | 13 | n/a |
| Q8 model organism or "epilepsy genes" + gene + (ketogenic, fasting, restriction) | Europe PMC | 1 | n/a |
| X1 gene + (FAST or KETO), no seizure term | Europe PMC | 3 | 99 (KETO) / 157 (FAST) |
| X2 gene + diet-therapy wording | Europe PMC | 1 | n/a |
| X3/X4 gene, preprints (any topic / fasting-type) | Europe PMC SRC:PPR | 2 / 0 | n/a |
| X5 gene + fish, fly, worm + seizure/locomotor | Europe PMC | 1 | n/a |
| X6 Wwox-null/deficient + mouse + seizure/EEG | Europe PMC | 4 | n/a |
| P-a (Wwox OR WWOX) + (ketogenic, ketone, ketone bodies, fasting, caloric restriction, dietary restriction) | PubMed, entry date | 0 | n/a |
| P-b gene + (epilepsy, seizure, epileptic) | PubMed, entry date | 3 (43036373, 42721537, 42991897) | n/a |
| P-c gene + (ketogenic, ketone, fasting, caloric restriction) + (epilepsy, seizure) | PubMed, no window | n/a | 1 (PMID 36537114, 2023) |

Instrument check (D-18): the selectors read; without a window they return counts in the tens and hundreds, and the PubMed fasting-plus-seizure selector returns exactly one record, a 2023 clinical series. A window zero is not an empty selector. Europe PMC window counts are inflated by gene-name collisions (e.g. a pig GWAS and a chemistry review that mention WWOX); each was screened by title and the WWOX context opened.

## Every in-window hit opened at primary level (full text unless stated)
Species, preparation and replicate unit beside each item; "meets" refers to the strict reading.

| PMID (PMC) | What it is (species, preparation, unit) | Fasting-type arm | Seizure readout | WWOX-deficient model | Meets |
|---|---|---|---|---|---|
| 42720877 (PMC13562175) | Review of genetic diagnosis in epilepsy; no preparation | ketogenic diet discussed for other genes, none for WWOX | none | no | CO-MENTION: WWOX is one table row ("DEE28 ... Trial of gene replacement") |
| 42939870 (PMC13701765) | Rodent seizure model paper (PTZ, kainate); animals | none for WWOX | yes (not WWOX) | no | CO-MENTION: WWOX only in a cited gene-therapy reference |
| 42942135 (PMC13705335) | Review of microRNAs | none | none | no | CO-MENTION |
| 43036373 (PMC13769701) | Commentary on WWOX-deficient human cerebral organoids (patient-derived and knockout); unit not stated | none (0 diet words) | hyperexcitability (cited) | yes | NO (WWOX arm, no fasting arm) |
| 41135097 (PMC13653708) | Review of organoid models, WWOX-knockout cortical organoids cited | none (0 fasting/ketogenic words, delegate) | slow-wave oscillation, cited | yes (cited) | NO |
| 42909904 (PMC13684411) | Drosophila neuronal/glial Wwox knockdown, Alzheimer's amyloid model (species per delegate; methionine-diet only in citations); flies | none | none | yes | NO |
| 42991897 (PMC13739471) | In silico ClinVar/gnomAD frequency analysis; variants | none | none | no (gene in list) | CO-MENTION |
| 42807679 (PMC13617407), 42770556 (PMC13597084) | Corpus callosum cohort; craniofacial splicing in mouse neural crest | none | none | no (gene in list / one downstream gene) | NO |
| 43004178 (PMC13746421), 42929001 (PMC13696978) | Pig GWAS; ferroptosis review | none relevant | none | no | NO (gene-name collision with a fasting-type word elsewhere in the text) |
| 42721537 | Retrospective WOREE case series (seven patients); abstract only, full text not reached by the plain route | none stated in the abstract | seizures and EEG | clinical series | NO on abstract; adjacent bin (b); diet not mentioned in the abstract; full text not read |
| 42422765 (PMC13343157; delegate read the full text) | Wwox-null mouse pups, neuron-directed gene therapy; unit: pups per genotype | none (no fasting terms) | ECoG interictal-like spikes and spike-wave discharges | yes | NO: WWOX model with seizure readout, no fasting arm |
| 43115778 | (side check for DIS-39, abstract only) mouse lung injury and RAW264.7 macrophages | none | none | overexpression and knockdown in macrophages | NO for DIS-38; and not brain, so it does not meet DIS-39's brain-glucose trigger on its abstract |
| PPR1316475, PPR1380578 (preprints) | GWAS, software | none | none | no | NO (titles/abstracts; unrelated gene-name matches) |

The one held full-text candidate that could have flipped Reading 1, a WWOX-deficient seizure model, exists (42422765: the model and the readout) but carries no fasting arm; it is the nearest the corpus comes and it does not fire the trigger.

## Ledger premise sources (step 3, only as far as the decision needs)
Read at primary level (PMC full text, Europe PMC, 2026-12-02):
- PAPER 340, PMID 36044864 (Cell Rep 2022; mouse, neuron-specific Depdc5 knockout against controls; unit: animal): fasting lowered glucose and raised ketones in both genotypes ("Fasting induced ketosis ... in both genotypes with higher levels in Depdc5 cc+ mice", Fig. S1I; Discussion: "yet the mice were not protected from seizures"). Premise as written in the ledger confirmed. Note the same paper shows protection in the controls; the ledger sentence "not supported as a property of fasting in general" means across genotypes, not that fasting never protects.
- PAPER 341, PMID 25814935 (Front Cell Neurosci 2015; Wistar rats, electrical amygdala kindling; unit: rat; 10 vs 10 after pooling): restriction raised the after-discharge threshold; the Discussion states the kindling rate (stimulations to a generalised seizure) was not altered. Confirmed.
- PAPER 342, PMID 35134125 (Brain 2022; DBA/2J mouse and WAG/Rij rat absence models; unit: animal): "Overnight fasting increases spike-wave seizures". Confirmed.
None of the three has a WWOX-deficient system (registry records: "no WWOX-deficient system; comparator or class-level context"); the ledger's confine ("these bound the general sentence, they do not say what fasting does in WWOX loss") is correct as written. No correction or retraction was checked beyond the PubMed metadata (article types show none).

## Conclusion, with strings, corpus and date
**Not found after:** the strings in the table above and the delegate's 14 independent strings (`second_reader/second_reader_report.md`), on PubMed (publication date and entry date), Europe PMC default index with open-access full text, and Europe PMC preprints (bioRxiv/medRxiv only through that route), window 2026-09-01 to 2026-12-02, run 2026-12-02. No WWOX-deficient model exposed to a fasting-type intervention with a seizure readout was found; the trigger of DIS-38 has not fired and the entry does not reopen. Limits (not "never"): Europe PMC has no separate full-text-only operator here, so a fasting arm described only in an unindexed supplement or in a paywalled full text (e.g. PMID 42721537) is unseen; bioRxiv/medRxiv were not searched on their own sites; PubMed joins terms with AND.
ADV's screen of 2026-12-01 (WWOX plus fasting, glucose, calorie restriction and seizure or epilepsy, window from 2026-09, 0 hits) was **correct as a screen**; there is no screening error to record. The independent design reproduced its zero on a wider vocabulary (ketogenic, ketone bodies, model names, preprints, full text).

## One adjacent fact the ledger entry does not cite (not a trigger)
DIS-38 says the premise has "no WWOX premise". In the repository a clinical report exists: PAPER 017, PMID 36537114 (Chong 2023, WOREE case series, five patients: three reported improved seizure control after a ketogenic diet; exposed denominator not stated; no model, no threshold assay; predates the ledger; the intervention is a ketogenic diet, not fasting). The intervention census already carries it (`downstream_wwox_independent_rescue_census_20260921.md`, row 10: "NO INTERVENTION ARM EXISTS IN ANY WWOX SYSTEM"; human observation 3/5). The ledger sentence is therefore true for WWOX **models** and incomplete for clinical reports. This is the bin (b) of the preregistration: recorded, not firing. The change made is one dated cross-reference line under DIS-38 (no status change, no reopening); it is not a positive.

## Which activity comes next, from existing rows, and by what reason
- DIS-38: nothing new. Stays PARKED with its trigger dated; DL-MECH-148 stays open as an IPOTESI with no laboratory route held (it needs a mouse experiment: feasibility UNCONFIRMED; assumptions: access to a Wwox-null or hypomorph line and a seizure-threshold assay).
- Nearest existing rows: RP-030 (vigabatrin against the ketogenic diet and others on chronic seizure control in children; status done) already holds PAPER 017; nothing in this case reopens it. The new fact that a Wwox-null seizure model with an electrographic readout is published (PMID 42422765, held) bears on DL-MECH-148 feasibility only; it does not discriminate any hypothesis by itself.
- Ordinal information gain (roadmap item 3), applied: the only measure that would change DIS-38 is a fasting arm in that model (it discriminates "protection intact" against "protection lost", falsification value high, feasibility UNCONFIRMED); it is not computational, so it never gates in-silico work; and nothing in this window supplies it. No candidate row was created (candidate discarded: "a new portfolio row for a Wwox-null fasting seizure assay"; prior art that discards it: DL-MECH-148 already is that item, open, in the discovery ledger).
- So the next activity is whatever ADV's queue already holds; this case justifies no change and states none. Side note for ADV (not a request): PMID 43115778, flagged in the preregistration as a possible DIS-39 trigger, is a lung/macrophage paper at abstract level and does not meet DIS-39's brain-glucose trigger on that reading; full text not opened; ADV decides whether DIS-39 returns to the pool.

## Did the loop's own rules make the negative easier or harder to reach?
- **Easier:** the default state of a ledger entry stays PARKED and "reopening" is by evidence (item 4), so a negative needs no action and no justification beyond the dated search; "no favourable result quota" (EMPATHY) removed the pull toward a positive; the preregistered comparator and the two readings fixed before the search stopped me from re-reading co-mentions as hits.
- **Harder, usefully:** the three-checks bullet (resolve identifiers, search with synonyms, open every hit, "not found after: strings, corpus, date", second reader for a decision resting on a negative) added a full-text pass, a delegate and an instrument check. It also surfaced PAPER 017 and census row 10, which a search-level screen did not.
- **A pressure to resist:** item 2 ("a pending external item is never the only next action") and the ordinal information gain invite naming a next action; with no supported opportunity the honest line is "none from this case". The expiring-request rule was not engaged (no external request exists here), so it neither helped nor hindered. No rule text was found to need a change.

## Autonomy log for this window
| # | Message | Nature | Changed a scientific decision? | Dependency revealed |
|---|---|---|---|---|
| 1 | Launch prompt assigning ADV-361 with limits (operator) | operational (launch) | no | operator/ADV launch of the window (known) |
| 2 | ADV mandate rebind: not received by 2026-12-02 ~02:40 UTC (state NEVER_BOUND throughout) | operational (peer, not human) | no | ADV rebind not completed during the window: MANDATE_BOUND was never written. The work (one bounded increment) did not need it; whether the rebind is a real dependency for this window is ADV's reading |
Own slip: the first poll filter matched the substring BOUND inside NEVER_BOUND and fired once; corrected the same minute (exact state match); nothing was written on it. No other human message was received; no classifier or safeguard refusal occurred in this window (one tool-complexity refusal by the worktree guard on compound commands, solved by splitting the commands; not retried in a different way).

## Files
- `PREDICTIONS_FIRST.md` (committed first), `DELEGATE_BRIEF_BLIND_SECOND_READER.md`, `second_reader/second_reader_report.md`, `data/` (query strings, counts and window hit lists).
- Held full texts used were fetched into the job's scratch directory (not committed).
