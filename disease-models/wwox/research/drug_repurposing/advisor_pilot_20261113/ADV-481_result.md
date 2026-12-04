# ADV-481 result · repairs to the ganaxolone, tideglusib and lithium cards

Date 2026-12-04. Window: SCI (fresh, no mandate bound, ACTOR_ID orchestrator by stated assumption), own worktree branch `worktree-sci-adv481`. Recipient: ADV. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written in any file of this increment (the sources contain some, in Cheng 2020 Methods and legend, Engel 2018 Methods and Zhong 2026 Methods and legends; they are described by kind only). No delegate, no outside contact beyond the PubMed connector, SCI_CODEX not contacted, ADV-407 not read.

| Header | |
|---|---|
| Outcome | checked: every repaired sentence against its primary (Wang 2012 text and Fig. 1, 2, 4 legends; Cheng 2020 Fig. 7 image, legend and Methods; Bretón 2021 Table 1; Engel 2018 Fig. 4 captions; Zhong 2026 full text; Deng 2026 abstract). confirmed: no printed number changed. changed: 15 of the 17 items applied as sourced text, 1 applied with its antecedent unsettled (R-G1), 1 not applied (R-L4); two hard errors fixed; recommendation-reading wording replaced |
| Build | `repurposing_view.py package --pages-out` before (landed main f1f5158f0) and after the edit, 42 files each, exit 0 |
| Live | **Nothing is live.** The deploy by the Actions-authorized role is the next step. |

## Duplicate check by content (2026-12-04)

The ADV host checked by assignment. Repeated by content: the register rows 776, 807, 808 and the two checkpoint entries (lines 450, 452) held the ADV-477 sentences verbatim ("in SH-SY5Y cells only", "the tideglusib entry above", "Retain as ...") and no repair of them; no `ADV-481` or `ADV-477`-repair text existed on main. Not stopped.

## Where the text lives, and one departure from the assignment's wording

The assignment names "the three register comparison rows". The visible fields of a card come from those rows (lines 776, 807, 808 of `continuous_compounds/README.md`), but the card's collapsed "Evidence and scientific detail" text comes from the compound's **checkpoint entry** in the same file (lines 450 tideglusib, 452 ganaxolone; lithium has none). Hard error (a) and four of the recommendation-reading phrases sit there, so I edited those two lines too. Five README lines changed in all, each belonging to one of the three cards; no other row or card was touched (build diff below). The older wording remains in dated history files (`generation_it59_20261119/CHECKPOINT_IT_20261128_21.md`, `research_portfolio.tsv`), which I did not edit.

One build constraint found while editing: the page generator derives a card's group from the checkpoint wording (`RETAINED_COMPARISON` in `framework/scripts/repurposing_compound_analyses.py`: "Retain as a ... probe/comparator/comparison", or "Stays a ... comparator"). Simply deleting "Retain as" would have moved the card to another group. The replacement sentences start "Stays a ... comparator" and "Stays a nonselective GSK3 comparison tool", which is status wording and keeps the group (checked: order and group labels unchanged).

## Predictions (file `ADV-481/PREDICTIONS_before_edit.md`; saved before any source was opened, a first save attempt was refused by the harness and redone with the Write tool, no source opened in between)

| Prediction | Outcome |
|---|---|
| P1 14 to 15 of the 17 settle from open sources; unsettled: R-T4, R-L3, R-G1 antecedent | **15 settle** (count in the table below). The two I expected to stay open both settled: R-T4 from the held Engel 2018 PDF text (the note had called it "not opened"), R-L3 from the Zhong 2026 PMC full text. The two that did not settle were R-G1's antecedent (private model, as predicted) and R-L4 (not a source question: a build-structure reason). |
| P2 Fig. 4b is cell-free with both sites reduced | **Confirmed (explanation A).** Legend: GST-WWOX pre-incubated with recombinant His-GSK3β, Tau and ATP, western blot of Tau, pTau S396 and S404, dose-dependent. Also found: Fig. 4c (cells, overexpression) lowers S404 and S396, not S422; the paper's "in vivo" means cells. |
| P3 no repair changes a printed number | **Confirmed.** −73.62, −79.25, 0.44, 0.49, 0.54, group sizes unchanged. New numerals are additions: n of cells and mice, the rounding ranges (0.40 to 0.49, 0.45 to 0.53, 0.50 to 0.58), the Zhong ratios. |
| P4 ratios survive only as "lower in all three"; P20 v P14 stays | **Confirmed** (log `LOG_fig7c_ratio_ranges.txt`: 0.399 to 0.488, 0.454 to 0.532, 0.503 to 0.584). The legend says postnatal day 20 and "representative of four independent experiments"; the Methods say day 14. |
| P5 Fig. 7d y axis 0 to 6; age not stated | **Confirmed** (image axes 0 to 6; Methods say stage 6 = dead; no age for the challenge in Methods or legend). |
| P6 241 cards, only three change, radiprodil unchanged | **Confirmed** (below). |
| P7 no dose figure introduced | **Confirmed** (below). |

## The 17 items, one line each

Source column = what the text on the card now rests on. "wording" means no source is needed for the change itself.

| Item | Applied | Source and result |
|---|---|---|
| R-T2 hard error | yes | Wang 2012 Fig. 4b legend and Results (above): the Tau change is also cell-free. Card names Fig. 2 (binding in cells and mouse brain extract), Fig. 4b, Fig. 4c, Fig. 1d, and states no animal Tau-phosphorylation measurement was found in the text (search for mouse, mice, brain in the held PMC XML, 2026-12-04). Dated correction line added next to the 2026-11-28 one. |
| R-L2 hard error | yes | "the tideglusib entry above" replaced by "on the tideglusib card"; holds in any order. |
| R-G1 | yes, antecedent unsettled | Value kept, with antecedent: "an external exploratory simulation, not published here and not a measurement, chose a leak reversal of −60 mV". Bretón 2021 Table 1 row "Resting membrane potential": PY S-KO −73.62 (40 cells/15 animals), PY S-WT −79.25 (13/5); S = Synapsin-Cre neuron-specific knockout; layer II/III pyramidal; mouse slices, P13 to P17. The model itself is private and cannot be settled here: **NOT SETTLED** (the card says so by saying the simulation has not been shown to reproduce the measured value, which is the ADV-466 note's own condition). |
| R-T1 | yes | Rounding, region order, legend P20 v Methods P14, "representative of four experiments", only this blot quantified. Fig. 7c values re-read on the held PNG. |
| R-L1 | yes | Fig. 7d: mouse, chemical challenge, age not stated, modified Racine 0 to 6, 6 to 12 mice per arm. Added from the printed curves: untreated +/+ and +/- scores are mostly at or below about stage 1. |
| R-G2 | yes | wording; no source: "no seizure effect of ganaxolone is shown in the WWOX evidence held here" is scoped to the repository on purpose (ADV-477 had "any WWOX system"). Check, 2026-12-04: lines containing both ganaxolone and WWOX with a rescue or seizure-effect word, over the 245 ganaxolone files under `disease-models/wwox` (md, tsv): 18 lines, none reports a ganaxolone seizure effect in a WWOX system (the hits are a CDKL5 trial marked NOT WWOX EVIDENCE, lever tables and portfolio rows); portfolio row RP-026 itself names lithium and ethosuximide as the only agents with in vivo data in a Wwox-null mouse. A heuristic grep, not a literature search. |
| R-T3 | yes | wording; see the replaced phrases below. |
| R-L3 | yes | Zhong 2026 full text: P301S Tau mice about 4 months, prefrontal-to-mediodorsal-thalamus, 10 Hz optogenetic train; 30th/1st ratio 0.43 to 0.55 with lithium (Fig. 7), first response not significantly changed (Fig. 7C); 5xFAD 0.44 to 0.47, no effect (Fig. 8). "Late response" there = 30th relative to 1st within a train, now defined on the card. |
| R-T4 | yes | Engel 2018 (PMID 30237424), held PDF text: adult male C57Bl/6 mice, intra-amygdala kainic acid, intracerebroventricular tideglusib (NP12) or NP103 before the challenge, n = 10 per group; Fig. 4a caption "similar seizure total power"; Fig. 4b caption "increased neurodegeneration in the ipsilateral hippocampus" at 24 h. Counts read from a graph, no free-exposure measurement (as in the 2026-11-27 note). |
| R-T5 | yes | Deng et al. 2026 (PMID 42717869, DOI 10.1021/acschembio.6c00582), abstract: allosteric, CoA-dependent inhibition; IC50 profiling against yeast and human NatA; cellular validation in yeast. Abstract level only. |
| R-G3 | yes | wording ("ranking" removed). |
| R-G4 | yes | glosses for tonic current, Kv3, shunt control, C19. |
| R-G5 | yes | the recordings are named as Bretón 2021, mouse neocortical slices. |
| R-T6 | yes | legend: "representative results of four independent experiments"; only this blot has numbers. |
| R-L5 | yes | PMIDs 32000863 and 22193544 on the card. |
| R-L6 | yes | "ethosuximide" lower case. |
| R-L4 | **no** | The collapsed panel exists only if a checkpoint entry exists; lithium has none, and creating one would change the card's derivation (and could change its group). Its evidence sentences are in the visible text instead (R-L1, the Tau sentence). Say it plainly: the panel still holds links only. |

Settled from sources: 15 (R-T2, R-L2, R-T1, R-L1, R-L3, R-T4, R-T5, R-T6, R-L5, R-L6, R-G5, plus the wording-only R-G2, R-G3, R-G4, R-T3). Applied with an unsettled antecedent: 1 (R-G1). Not applied: 1 (R-L4).

## Recommendation-reading phrases replaced (public cards), and why

| Was | Now | Why |
|---|---|---|
| "Retain as a symptomatic antiseizure research comparator." (ganaxolone, collapsed) | "Stays a research comparator; the term "antiseizure" names its drug class, and no seizure effect of ganaxolone is shown in the WWOX evidence held here." | "Retain" read as an instruction and "antiseizure" as a result. |
| "before ranking ganaxolone against a Kv3 probe" (ganaxolone, visible) | "Which of ganaxolone and a Kv3 probe ... changes the simulated outcome more under each pattern is the open comparison." | "ranking" read as a preference list. |
| "Retain as an exposure-conditional, nonselective GSK3 research tool and defer pediatric WWOX trial priority." (tideglusib, collapsed) | "Stays a nonselective GSK3 comparison tool whose use is conditional on exposure. No clinical use or trial is proposed here." | an instruction and a position on a pediatric trial. |
| "Research slot above the GABA, energy and lipid follow-ups and below the two leaders ... the slot passes to the ganaxolone native-GABA measurement. Clinical position unchanged." (tideglusib, collapsed) | "Where this comparison sits in the internal research order is recorded in the linked decision note, not here; it depends on Wwox-null tissue at P14 and P20 with a same-animal challenge protocol, and the note records which measurement moves ahead if that dependency is not met. This is a statement about research order, not about use." | a ranking and a clinical-position sentence. The dependency, which is the evidence content, is kept. |
| "Keep lithium a postmitotic probe: test whether ..." (lithium, visible) | "The proposed role is a postmitotic probe ... The open prediction is ... That prediction comes from tauopathy-model mice (Zhong 2026) ... To test it, separate recovery, persistence after a verified washout and new connections." | imperative and an unlabelled transfer. |
| Codes "ADV-322", "IT44", "DisMech audit" | each carries a gloss ("internal decision note", "an internal LEGEND document") | unexplained internal codes. |

Not moved: every limit sentence, the dependency on P14/P20 tissue, the NatA caveat, "not shown to be WWOX-specific", "no decision change". "Reopen for ..." triggers were left as written; they are conditions, not instructions.

## Measured

Script `ADV-464/section_check.py` plus `ADV-481/` check (logs `ADV-481/LOG_section_check_base_vs_new.txt`, rendered text of the three new cards in `ADV-481/rendered_after/`).

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`) | Bytes |
|---|---:|---|---:|
| Base: landed main f1f5158f0, before the edit | 241 | `01f0013282e181ce33204bfe62c38e92f7d3c53c9eae3c445f2a8853c1f8999a` (= ADV-475's reported hash) | 444,613 |
| New: after the five README lines | 241 | `1e372c434b9bcf18f94fd5368d4d0963176f55d2a41965881cef8f4813a519fa` | 447,819 |

Added: none. Removed: none. **Changed: `ganaxolone`, `lithium`, `tideglusib`, only.** `radiprodil` and `perampanel` byte-identical to the base (radiprodil does not change via its link). Card order identical, group label of every card identical, the section skeleton outside the cards identical. Text per card: ganaxolone 1,598 to 2,507 characters, tideglusib 3,671 to 5,075, lithium 1,424 to 2,299; each ends with its own last words followed by the link list (no clip).

**Dose check (automated):** a regex for a number followed by any mass, volume, molar or per-body-weight unit, and for the bare unit tokens over the plain text of the three cards before and after: **no hit, before or after**. Same regex over the files I authored: see the next line.

Local checks: `repurposing_view.py check` exit 0 (full/it and shareable/en current), `test_repurposing_compound_analyses.py` OK, `scripts/public_release_gate.py` exit 0 (existing REVIEW notices in other files only).

**Expected live section hash after the deploy: `1e372c43…19fa`**, only if `main` carries nothing else that changes the section by then (ADV-476 edits dosing statements of other cards in parallel and ADV-478 and ADV-480 edit nothing: if ADV-476 lands first the hash will differ; compare card by card with `section_check.py` and check that these three articles are unchanged).

## Limits

- Deng 2026 at abstract level. Zhong 2026 and Engel 2018 read for the cited figures only; no complete-read receipt issued for any paper; Wang 2012, Cheng 2020 and Bretón 2021 re-read for the cited panels and rows only.
- The −60 mV simulation is private; the card says only what the repository's own note says (a chosen leak reversal, not shown to reproduce the measured resting potential).
- Cheng 2020: the held PMC XML legend prints "***P < 0.001" for Fig. 7, while the Fig. 7d panels in the held PNG carry four asterisks; no card prints either, not reconciled.
- The age conflict (P20 legend, P14 Methods) and the age at the PTZ challenge (not stated) are left open on the card, by design.
- The collapsed lithium panel (R-L4) was not rebuilt.
- Fig. 7d group sizes, the "mostly at or below about stage 1" observation and the Fig. 7c values come from my reading of the held publisher PNG, not from a data file.

## Cost

`session_model_census.py --json --dir /home/desktop/.claude/projects/-home-desktop-legend-development--claude-worktrees-sci-adv481` just before commit: 60 turns, model claude-sonnet-5-5 only, effort high, birth context 32,415, peak context 183,988, cache creation 173,282, cache read 6,806,594, output 57,179. No delegate.

## Validation rule (research decision)

- **Decision named:** whether the three cards ship with the two hard errors repaired and the qualifier and recommendation-reading gaps closed; which section hash to expect after the deploy.
- **Minimum useful result:** the two hard errors fixed on the cards with their sources, only the three cards changed, 241 cards, no dosing or concentration figure. Met locally.
- **GO action:** land, then deploy `main`; compare the live section hash with `1e372c43…19fa` (or with a fresh `package --pages-out` build of the landed main) and open `#analysis-tideglusib`, `#analysis-lithium`, `#analysis-ganaxolone`.
- **NO-GO consequence:** a live hash equal to `01f00132…` after a deploy of the landed main is a publishing failure; the hard errors would still be public.
- **Inconclusive use:** a different hash caused by another landed line does not invalidate the repairs; compare these three articles only. R-G1's antecedent and R-L4 stay open and are the only unsettled items; neither blocks a deploy, since the card states the first plainly and the second leaves the panel as it was.
