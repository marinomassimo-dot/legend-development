# ADV-532 result: second blind reading of the tiagabine, lacosamide and rufinamide cards after the ADV-531 repair (RP-046; RP-040)

Window: SCI, one bounded increment, own worktree `worktree-sci-adv532`, no delegate, no mandate bound, SCI_CODEX not contacted, ADV-407 worktree not read. Written 2026-12-05. Predictions: `ADV-532/PREDICTIONS_before_reading.md` (written before any card text was opened). Reading: `ADV-532/PART_A_blind_reading.md` (written before ADV-531_result.md, any delta, register cell or ADV-529 file was opened). Rendered cards: `ADV-532/rendered_cards/*.txt` (the build's own `render_card`, merged main `b74a60f96`; paragraph lengths 1828, 1731, 1561 equal ADV-531's measure). Public reads only (NCBI E-utilities, PMC, one open journal PDF, PubMed MCP); no e-mail or personal detail sent anywhere; no 403 or challenge met; no refusal.

## Headline

**No number on the three cards fails, and no card goes HOLD. None goes "as is" either: all three are DEPLOY AFTER THESE EXACT WORDING FIXES** (tiagabine 5 fixes, lacosamide 4, rufinamide 2; exact sentences in `PART_A` section 4). Every figure I could reach reproduced from the primary record (about 30 numeric or comparative claims, including the arithmetic of the 91%, 52% and 24% products). What the repair left or introduced is wording, referents and one factual mislabel:

1. **Introduced by the repair (text present only in the ADV-531 added lines, checked by diff of `078764d64`):** lacosamide "arms with a second drug" (the 2.57 arm has **two** added drugs and is **worse than lacosamide alone**; ADV-531 L-2 listed the three arm values but the card sentence mislabels them); tiagabine "most in S295L/+" (a cross-colony ranking that the text does not state and I could verify only from figure panels I did not read); tiagabine "normalized when GAT-1 is blocked" (the authors' word, but it is the **genotype difference** that disappears because both fall to the same low value; a cold reader hears "restored"); tiagabine "one figure-legend statistic is not reconciled" (true, but unnamed: it is the evening omnibus test in the homozygous knockouts, p = 0.026, Fig. 2H legend).
2. **Left standing from before the repair:** tiagabine "four rhesus macaques" (the occupancy comparison is in three animals, Table 2 M1 to M3; the "large standard error" is of the non-displaceable volume); lacosamide "the authors call the CRMP2 effect inconclusive" (the sentence in the paper is about earlier literature; the paper's own title and abstract say lacosamide improves the knockout phenotype and call CRMP2 targeting promising: **overstated doubt**); the first one or two sentences of every card have **no citation and undefined terms** (Dup15q, "post-train suppression", "persistent spikes under drug"); they come from the linked notes (Elamin, Breton, Holtkamp as named there) and cannot be re-opened from the card.
3. **Tiagabine's rat sentence is true but one-sided:** the same paper says the highest level tested impaired every animal, so "dose-dependent efficacy" reads clinically without that clause.

Prediction scoring (PREDICTIONS file): items still wrong on every card, at least one E1-type item introduced by the added words: **confirmed** (four). One "not in source/no referent" per card: **confirmed** (the unreferenced openings). Abstract-depth ceiling: **confirmed** (Lin, Abbas only abstracts; 33316769 text found via the open journal PDF). Verdicts tiagabine and lacosamide after fixes: **confirmed**; rufinamide "as is or after fixes": the added text is as-is-clean; the two unreferenced openings and "mRNA" tip it to after fixes.

## 1 · Verdict per card (full table `PART_A` section 5)

| Card | Verdict | Exact fixes |
|---|---|---|
| tiagabine | **DEPLOY AFTER THESE EXACT WORDING FIXES** | F-T1 (opening sentence: name study and PMIDs or delete), F-T2 (three animals; SE is of the reference volume), F-T3 ("difference from wild type disappeared when GAT-1 was blocked"; "extracellular GABA, microdialysis"), F-T4 (drop "most in S295L/+" or qualify; name the evening knockout test), F-T5 (add that the highest level impaired every animal) |
| lacosamide | **DEPLOY AFTER THESE EXACT WORDING FIXES** | F-L1 (arm list: 1.14 and 1.85 with pregabalin or piracetam added, 2.57 with pregabalin plus scopolamine), F-L2 ("earlier evidence … inconclusive", their own CRMP2 results named), F-L3 (order "baseline, drug, vehicle"), F-L4 (opening sentences: cite or delete) |
| rufinamide | **DEPLOY AFTER THESE EXACT WORDING FIXES** (**DEPLOY AS IS** for the added text if ADV treats the two opening sentences as inherited and out of scope) | F-R1 (opening sentences: cite and gloss, or delete), F-R2 ("BDNF/TrkB signalling (mRNA)", add the abstract's own seizure result) |

## 2 · Per-source verdicts, one line each (labels, replicate unit, species)

Opened in primary text unless "abstract": 31440726 rat, animals as units, N = 8 per level (**C**, used on tiagabine and rufinamide cards: rufinamide 0/8 protected, 8/8 impaired, valproate 8/8 protected at its highest level, randomisation not used, rats reused: all confirmed; tiagabine: sign confirmed, **P** for the missing impairment clause); 32420627 rat, animals as units, 9 to 10 per arm (**C**); 30328622 rat entorhinal slices, slices as units, N = 7, 6, 8, 8 over four levels (**C**); 33316769 rat, group means, 8 to 13 per group (**C** for 2.14 per day and "many animals stage 4 or 5"; **O/P** for "a second drug"); 40347376 human neuroblastoma line IMR-32, cells and experiments as units (**C** for neurite, CRMP2 and glutamate survival; **O** for "inconclusive"); 40908122 rhesus, 4 animals, 3 in the compared occupancy table (**C+/P**); 41648160 mouse preprint, no n printed anywhere (**C**, "not printed" true; "normalized" **C+**); 37501613 mouse ECoG, animals as units (**C**; "most in" **U/O**; unnamed statistic **C+**); 33745195 abstract (**C**); 40959935 abstract, male BALB/c mice (**C/P**). **Retrieval negative reproduced:** "No human GAT-1 occupancy by tiagabine … PubMed … 2026-12-05": I ran three queries again (tiagabine with PET or occupancy in humans, 9 hits; GAT-1 occupancy tiagabine human PET, 0; GAT-1 or GAT1 radioligand or occupancy with PET or SPECT in humans, 4 hits); every human hit measures GABA-A (flumazenil, Ro15-4513), glucose or MEG, the only GAT-1 tracer report is non-human primate. Same depth as the card (abstract-level, one database): **C**, still not a bodied-text negative. The card's "A human PET study used flumazenil" has no PMID and there are at least four such human studies.

## 3 · What the ADV-531 repair did (scored after my table existed)

| Item | Repair outcome (my reading) |
|---|---|
| T-1 (three cards) | **Fixed.** "this card's deferred status" and the depth in brackets read cleanly; each depth statement checked true |
| T-2 | **Partly fixed.** The antecedent is in one sentence now; the human study still has no PMID and is one of at least four |
| T-3 | **Partly fixed.** "implausible estimate / large standard error" is true; "four macaques" and "standard error of what" remain |
| T-4 | **Numbers fixed; wording made worse for a cold reader** ("normalized" now reads as uptake restored); "extracellular", "microdialysis" and the potassium finding not on the card (the last left out for length, acceptable) |
| T-5 | **Partly fixed, one item made worse.** Wild-type arm and "partial-loss" defined; "homozygous" fixed; **"most in S295L/+" added and unsupported in the text; "figure-legend statistic" added but unnamed** |
| Side note (tiagabine rat) | **Fixed for sign and species; incomplete** (impairment at the top level) |
| L-1 (schedule clause deleted) | **Fixed**; the retained "criteria ignore pharmacokinetics" is the paper's own sentence |
| L-2 | **Numbers fixed, one factual mislabel introduced** ("a second drug"); window, unit and the abstract's reading are right |
| L-3, L-4, L-5 | **Fixed** (80% statement, 3/10 · 1/10 · 3/9 with baseline, significance and the four-level products all reproduced); the order of the three seizure-free counts is implicit |
| L-6 | **Survival both ways fixed; "inconclusive" left standing and overstated** (ADV-531 recorded the wild-type neurite ambiguity and left it in the note; the "inconclusive" attribution is a separate problem it did not name) |
| R-1, R-2, R-3, R-4 | **Fixed** (species removed; phenytoin caveat; "protected" defined; closed-access statement) |
| R-5 | **Mostly fixed**; "mRNA" is the assay, the abstract says "signalling"; the sentence is the least informative half (ADV-531 open item 2: agreed) |
| X-1 (length, glosses, opening sentences) | **Not repaired, as ADV-531 said.** I measured the same fact from the reader's side: the single least readable thing on each card is its unreferenced opening, not the added text |

**Counts (of the 18 rows above):** fixed cleanly 9 (T-1 three cards counted once, L-1, L-3, L-4, L-5, R-1, R-2, R-3, R-4); fixed in substance but incomplete or reader-misleading 7 (T-2, T-3, T-4, side note, L-2, L-6, R-5); mixed (fixed and introduced a fault) 1 (T-5); not repaired by design 1 (X-1). The repair **introduced 4 new wording or fact problems** (list under Headline 1) and **left 3 pre-existing problems it did not name** ("four macaques", "inconclusive" as an authors' stance, unreferenced openings). ADV-531's "0 reader items wrong" is consistent with what I found: none of its applied fixes contradicts a source, with the one exception of "a second drug".

## 4 · Length (proposal only; nothing edited)

The three paragraphs grew by 719 characters in ADV-531 and are still 5.9 to 7.0 times the median card. The least-loss claim to move to the linked note, one per card: **tiagabine** the macaque tracer comparison (about 190 characters, keep the dated human negative); **lacosamide** the neuroblastoma-line sentence (290; also removes the "inconclusive" fault); **rufinamide** the PTZ-mouse BDNF clause (about 190; abstract only, selective). Together about 670 characters, 6 to 7 percent of the three paragraphs, with no number that another sentence depends on. Moving the three unreferenced opening sentences would save another 500 or so characters but needs a source decision, not a wording one.

## Cost

`session_model_census.py --json --dir <own project folder>`, taken before this section was finished: 67 turns, one model (claude-sonnet-5-5), effort high, no change mid-run, birth context 32,442, peak context 190,238, cache creation 179,532, cache read 6,025,246, output 47,780. No delegate. About two thirds of the context went into reading primary text (PMC XML converted to text outside the repository; the two PubMed metadata calls for the human-PET negative were the largest single outputs).

## Validation rule (research decision)

- **Decision named:** which of the three cards go to the deploy as is, after named fixes, or are held; whether the length proposal is taken.
- **Minimum useful result:** every sentence of the three paragraphs re-opened against the primary record, one verdict per card with exact fixes, a scored repair table, one claim per card for the length proposal (met; unreferenced opening sentences are flagged "cannot be re-opened", not verified).
- **GO action:** apply the 11 wording fixes (5, 4, 2) in the checkpoint cells (one more repair round, wording only, no new source), rebuild, confirm 242 cards, three differ, 0 unreviewed dosing hits, then deploy; or take the shorter route and deploy after F-L1, F-L2 and F-T4 only (the three items that are factually wrong or unsupported rather than unclear) with the rest queued.
- **NO-GO consequence:** if ADV prefers to deploy the three cards now as built, the live text carries one mislabelled arm list ("a second drug"), one misattributed doubt ("inconclusive"), one unsupported ranking ("most in S295L/+") and unreferenced openings; none reverses a source and no number is wrong.
- **Inconclusive use:** Lin and Abbas stay at abstract depth; the 33316769 and 41648160 counts and figure panels were not opened (figures and supplements were out of reach), so "most in S295L/+" is U, not N; the three openings could not be checked from the card (their sources are in the linked notes and were not re-read here).

## Files

`advisor_pilot_20261113/ADV-532_result.md` (this file); `ADV-532/PREDICTIONS_before_reading.md`; `ADV-532/PART_A_blind_reading.md`; `ADV-532/render_cards.py`; `ADV-532/rendered_cards/{tiagabine,lacosamide,rufinamide}.txt`. No card, register, generator or link edited.
