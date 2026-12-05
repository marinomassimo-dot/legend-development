# ADV-531 result: repair round on the tiagabine, lacosamide and rufinamide cards (RP-046; RP-040)

Window: SCI, one bounded increment, own worktree `worktree-sci-adv531`, no delegate, no mandate bound, SCI_CODEX not contacted.
Written 2026-12-05. Predictions: `ADV-531/PREDICTIONS_before_checks.md` (written before any source was reopened).

## Headline

All 7 **M** items and every S and C item that could be repaired by wording were re-checked in the primary record first and then applied in the three register checkpoint cells (`continuous_compounds/README.md`) plus a dated section 5 appended to each `reviewed_delta_20261205.md` (history above it unchanged). **0 items were found wrong in the reader's reading**; two of its fix texts needed a change after the re-check (L-6 "ROS fell at baseline", the R-1 fix; both below). The cards are **not shorter**: tiagabine 1417 to 1828 characters, lacosamide 1526 to 1731, rufinamide 1458 to 1561, because each fix names a unit, comparator or limit that was missing. They are still 7.0, 6.6 and 5.9 times the median of the cards that carry the paragraph (262.5). New live section hash **`8f7b078861584f8e91b4b095433df024d89e25ae3b8326888a0420088dfb330f`** (473,128 bytes, 242 cards). Nothing is claimed live.

## 1 · Build (local, from the landed main plus these edits)

| Item | Result |
|---|---|
| Base build | landed main `ad642c0c7` (merged `development/main` at session start; contains `fd534ad01`), section sha256 `1ad64ee7360c1c5ab62ebd6e1c7a4d248a6eeab3fdcb4322f55a77b60ceac235`, 472,399 bytes, 242 cards (equals the hash ADV-529 recorded for the landed main) |
| New build | `repurposing_view.py package --pages-out <empty dir>`: 42 files; section sha256 **`8f7b078861584f8e91b4b095433df024d89e25ae3b8326888a0420088dfb330f`**, 473,128 bytes, **242 cards** |
| Cards that differ | **only `lacosamide`, `rufinamide`, `tiagabine`** (ADV-464 `section_check.py`: added [], removed [], changed those three) |
| Where they differ | only inside the "What the analysis found" paragraph; every other part of all 242 cards (heading, strand, role, other fields, link targets) is byte-identical; `index.html` outside the section is identical; only `index.html` and `manifest.json` differ among the 42 files |
| Tag and strand of all 242 cards | identical (`tag identical: True | strand identical: True | role identical: True`; the card carries no separate group field in this build, the tag, strand and role are the group markers it renders) |
| Link targets | identical for all 242 (no link edited) |
| Dosing check (ADV-476 `dose_scan.py --reviewed`) | 42 files, **0 unreviewed dosing hits**, 5 reviewed non-dosing hits (same as the base). Source diff also grepped for amount and unit patterns: only "dose-dependent" (a wording, not a figure) and "per day" (seizure counts) |
| `repurposing_view.py check` | "view is current (full, it)" and "(shareable, en)" |

Logs: `ADV-531/LOG_section_check_base_vs_new.txt`, `LOG_dose_scan_new_build.txt`, `LOG_measure_cards.txt`.

## 2 · Predictions scored

| Prediction | Outcome |
|---|---|
| Every M item confirmed in the primary text; at most one fix text changes | **Confirmed** (7 of 7 confirmed). Two fix texts changed after re-reading (see L-6 and R-1). |
| Each card ends SHORTER than today | **Wrong.** All three grew (+411, +205, +103 characters). I first wrote the full ADV-529 fixes (tiagabine 2206), then cut optional detail (the potassium-challenge result, the "highly effective" list remark, the withdrawn range) to the lengths above. A shorter card needs a content decision (remove a reviewed claim), which this round was told not to take. |
| 242 cards, only three differ, 0 unreviewed dosing hits, group and tag identical | **Confirmed.** |
| Human GAT-1 occupancy sentence stays as a dated negative | **Confirmed**: "No human GAT-1 occupancy by tiagabine was found in PubMed on 2026-12-05 (three abstract-level queries)". |
| Metcalf: tiagabine efficacy dose-dependent; counterexample "only at poorly tolerated levels" | **Confirmed for the sign** (abstract: "GABA-uptake proteins (tiagabine) produced dose-dependent efficacy against convulsive seizures"). The counter-reading is partly present: tiagabine's effective and impairing levels lie close together, and the authors do not list it among the compounds they call highly effective. The card clause is short and carries the model and species difference; the "not highly effective" remark stays in the dated note, not on the card. |

## 3 · Per-item state (source re-opened first; replicate unit and species beside each number)

Sources opened 2026-12-05 from NCBI PMC XML (PMC7383749, PMC6215509, PMC6698678, PMC12487869, PMC12871680, PMC10592270, PMC12367984), PubMed records (33745195, 40959935, 33316769) and the open journal PDF of 33316769. Drug-level figures were visible in several of these papers and are not copied anywhere.

| Item | Re-check against the primary record | State on the cards |
|---|---|---|
| **T-1** (all three) | Opened: the builder drops the bold heading, so "that disposition" and "each at its stated depth" have no referent. | **Applied.** Each card now says "do not change this card's deferred status" (the tag on the card is "Follow-up deferred") with the depth in brackets: tiagabine "open full text; one is a preprint"; lacosamide "open full text"; rufinamide "one paper in open full text, two at abstract depth". "Verdict, comparison or next step" replaced by "that status". Generator not edited. |
| **T-2** | Gravel PMC12487869: the flumazenil sentence belongs to a human PET study not in the card; the primate study is the GAT-1 one. | **Applied** in one sentence with its antecedent in the same sentence. |
| **T-3** | Gravel Results: with one tracer occupancy consistent across animals; with the other one animal inconsistent with a negative (unrealistic) reference volume, and a second animal's reference volume has a 53% relative standard error. PubMed negative as dated in ADV-529 (three queries, abstract level, one database; a second reader is still needed if a decision rests on it). | **Applied.** "one implausible estimate and one large standard error"; the negative carries date, query type and depth. Not repeated as new search by this window. |
| **T-4** | Zavalin PMC12871680 (mouse, 2 to 4 months for uptake; microdialysis in prefrontal cortex; cell level for currents): total synaptosomal uptake 3641 v 7255 CPM (about half; counts per minute, not a drug figure), normalized when GAT-1 is blocked; microdialysate GABA at baseline comparable at one month, higher at seven, and comparable again during a high-potassium spike; currents decay more slowly (median 57.5 v 34.3 ms), drug effect smaller than in wild type. | **Applied** (wild-type comparator at first use; "preprint, not peer reviewed"). The paper's own statement that the deficit is normalized by a GAT-1 blocker replaces the note's own subtraction. The potassium-challenge detail was **left out of the card for length** and is in the dated note. |
| **T-5** | Lindquist PMC10592270 (mouse ECoG, animals as units): NO-711 "acutely provoked SWDs in wild-type GAT-1+/+ mice and dramatically increased" them in S295L/+ mice; provoked continuous SWDs in GAT-1+/- and +/+; no effect in -/-. Omnibus statistic: homozygous knockout, 7 pm, p = 0.026 (quoted from the legend). Counterexample (wild-type effect confined to one time of day) **not found**: effects "robust in both light and dark periods". | **Applied.** Wild-type arm named, "partial-loss" defined in brackets, "the knockout" replaced by "homozygous knockouts", the unreconciled statistic kept in one clause. |
| **Side note (Metcalf)** | PMC6698678 abstract and Table 1: tiagabine dose-dependent efficacy against convulsive seizures in lamotrigine-resistant fully kindled **rats** (a different species, model and compound from the NO-711 mouse result). | **Applied**: one clause, no dose, no figure, "opposite in sign to NO-711 but in another model and species". |
| **L-1** | Thomson PMC7383749: the paper lists a half-life in its Table 1 and says only that its criteria "do not take pharmacokinetics into account"; the relation on the card was the note's own arithmetic and inverted. | **Applied per ADV DECISION: clause deleted; no schedule or regimen statement stays on the card.** The retained limit "its criteria ignore pharmacokinetics" is the paper's own sentence, not a schedule. The frozen row L2 of the delta is left as history and marked withdrawn from the card in the new section 5. |
| **L-2** | Shakeel (journal PDF, rat, group mean per day; groups of 8 to 13): "in L group many animals exhibited stage 4 or stage 5 seizures (2.14 +/- 0.26 seizures/day)"; seizures of stage 3 or higher counted for 8 hours a day, days 23 to 29; other arms 1.14, 1.85, 2.57; the abstract says "low incidences of seizures in L, L/P and L/Pi groups". | **Applied**: "many animals reaching stage 4 or 5", unit, window and comparators in the same sentence, abstract's reading added, "figure only" kept. |
| **L-3** | Thomson Discussion: "powered to detect differences of at least 80% between drug and vehicle" and "differences in seizure burden of <80% should be interpreted carefully". | **Applied**: "could detect only a difference in seizure burden of 80% or more". |
| **L-4** | Thomson Table 2 (rat; 9 to 10 per arm): seizure freedom 3/10 baseline, 1/10 drug, 3/9 vehicle; rate per day 0.4, 0.4, 0.4; text: lacosamide had "no effect on either seizure burden or seizure freedom". | **Applied** with the baseline count added. The burden figures (drug numerically lowest) were not added. |
| **L-5** | West PMC6215509 Table 1 (rat entorhinal slices, N = 7 at the lowest of four levels): frequency 74.0 +/- 6.5 (significant), duration 122.6 +/- 14.8 (not significant); products 0.907, 0.789, 0.521, 0.244 at the four levels. The range 0.84 to 0.97 (N = 7) is a covariance bound, not an interval. | **Applied**: significance attached to each, "lowest of four levels", "about 52% and 24% at the two highest levels"; "only" and the range removed. |
| **L-6** | Wang PMC12367984 (human neuroblastoma line, cells as units, three experiments): glutamate: LCM did not improve survival in the knockout and did in wild type (Fig. 4B legend); at baseline it improved survival in the knockout. **Correction to the reader's fix text:** ROS was reduced in the knockout *under glutamate* (Fig. 4C), not at baseline. Wild-type neurite effect ambiguous in the Discussion (dropped "not"). | **Applied** (survival both ways; "None of this is a WWOX experiment"). The ROS point was not added; the wild-type neurite ambiguity is in the dated note, not on the card (length). |
| **R-1** | Lin PubMed record 33745195: abstract text says "native neurons and mammalian models" (no species); the **record's MeSH indexing carries "Mice" and "Mice, Inbred C57BL"**, an indexer's assignment. | **Applied by removing the species** ("neurons and two spike-wave models"); the MeSH point is in the dated note. |
| **R-2** | Lin abstract: "For the epileptiform discharges where the interburst intervals are not so hyperpolarized, phenytoin could be better because of the higher affinity". | **Applied** in brackets; "none of this is a WWOX experiment" added. The "nothing here is a statement about humans" wording was left out. |
| **R-3** | Metcalf Table 1 (rat, groups of 6 to 8): rufinamide at one level, protected 0/8, impaired 8/8; valproate protected 8/8 at one of several levels; "protected" = Racine score 0 to 2; abstract: the five sodium-channel blockers were "either not efficacious or effective only at doses that were not well-tolerated". | **Applied**: protected defined; valproate "at one of its levels"; "bounds the sodium-channel hypothesis" replaced by "a negative in one rat model at one level, not a test of Lennox-Gastaut-type seizures". |
| **R-4** | Own access log (ADV-529): HTTP 403 challenge page on the publisher route. | **Applied**: "not read (closed access, no full text available)"; the 403 detail stays in the dated note. |
| **R-5** | Abbas PubMed record 40959935: male BALB/c mice, "RUF suppressed the PTZ-induced upregulation of BDNF/TrkB signalling"; real-time mRNA. | **Applied**: "also abstract only" placed so both papers carry the depth; "suppressed the rise of BDNF and TrkB mRNA" with male mice. "(mRNA only)" dropped for length. |
| **X-1** (length, order, glosses) | n/a | **Partly.** One gloss added (GAT-1), "partial-loss" defined; most other glosses (kindled, CRMP2, S295L, AGTPBP1, Dup15q, inherited first sentences) **not added**: they would add length and the first sentences are inherited text outside this round. Not repaired: the cards remain 5.9 to 7.0 times the median. |
| **T-1 inherited note** (first sentence of the tiagabine cell has no subject drug or species) | not in scope | Not touched. |

## 4 · Length against the median

Measured on the new build, paragraph text of "What the analysis found" (whitespace normalised; this window's count differs by a few characters from ADV-529's count of the same paragraphs):

| Card | Before | After | Change | Rank (of 166 cards with the paragraph) | After / median 262.5 |
|---|---|---|---|---|---|
| tiagabine | 1417 | 1828 | +411 | 2 | 7.0 |
| lacosamide | 1526 | 1731 | +205 | 3 | 6.6 |
| rufinamide | 1458 | 1561 | +103 | 4 | 5.9 |

Median 262.5, p90 461, max 3291 (fenfluramine) over the 166 cards that have this paragraph (76 cards carry a different field set). ADV-529's median of 203 uses a different denominator; the ranking is the same.

## 5 · Open items (not repaired, for ADV)

1. **Length (X-1)** is worse, not better. A shorter card means removing a reviewed claim (for example the lamotrigine-resistant rat sentence on rufinamide, or the preprint sentence on tiagabine) or splitting a card paragraph into the linked notes; that is a content decision, not a wording one.
2. **Abbas (PMID 40959935)**: the abstract also reports reduced seizure progression and anxiolytic action; the card carries only the BDNF and TrkB sentence, next to a negative rat result. Selective at abstract depth; adding the other half would add length.
3. **L-6 residue**: the wild-type neurite effect is ambiguous in the paper and is only in the dated note.
4. **T-3 negative**: three abstract-level PubMed queries, one database; a second reader is needed before a decision rests on it.
5. The reader's other sentence-level items that this window did not apply: ROS under glutamate (L-6), "mRNA only" (R-5), burden figures (L-4), the potassium result (T-4).

## 6 · Safeguards and challenges

No classifier refusal and no write refusal. Two Bash calls were refused by the worktree guard because they combined a git command with other commands; each was re-issued as separate commands. No 403 or challenge page met in this window (the Lin full text was not sought). Public reads only (NCBI E-utilities, PMC, one journal PDF) with a generic client string; no e-mail address sent; SCI_CODEX not contacted; ADV-407 worktree not read; no spend; downloaded papers stayed in the job's temporary folder outside the repository.

## Cost

`session_model_census.py --json --dir <own project folder>`, taken before this section was finished: 62 turns, one model (claude-sonnet-5-5), effort high, no change mid-run, birth context 32,475, peak context 174,546, cache creation 163,840, cache read 7,140,557, output 48,152. No delegate.

## Validation rule (research decision)

- **Decision named:** whether the three cards go to the deploy after a short check of the changed sentences; the expected live section hash.
- **Minimum useful result:** 242 cards, only the three differ, new section hash, 0 unreviewed dosing hits, every M item re-checked and applied (met).
- **GO action:** read the three paragraphs once (they are the only change), then deploy `main` at the commit that lands this folder and compare the live section hash with `8f7b078861584f8e91b4b095433df024d89e25ae3b8326888a0420088dfb330f`.
- **NO-GO consequence:** if ADV judges the length unacceptable, hold the three cards back and decide which reviewed claims move to the linked notes (open item 1); the wording errors of the first reading are already fixed in this branch.
- **Inconclusive use:** abstract-depth items (Lin, Abbas) and the preprint counts are unchanged in depth; "0 numbers fail" in ADV-529 and "7 of 7 M items confirmed" here mean at the depth read.

## Files

`advisor_pilot_20261113/ADV-531_result.md` (this file); `ADV-531/PREDICTIONS_before_checks.md`; `ADV-531/LOG_section_check_base_vs_new.txt`; `ADV-531/LOG_dose_scan_new_build.txt`; `ADV-531/LOG_measure_cards.txt`; edits in `continuous_compounds/README.md` (three checkpoint cells) and section 5 appended to the three `reviewed_delta_20261205.md`.
