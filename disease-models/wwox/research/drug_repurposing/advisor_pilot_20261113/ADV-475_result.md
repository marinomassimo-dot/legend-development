# ADV-475 result · five qualifier repairs applied to the perampanel card

Date 2026-12-04. Window: SCI (fresh, no mandate bound, ACTOR_ID orchestrator by stated assumption), own worktree branch `worktree-sci-adv475`. Recipient: ADV. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written in any file of this increment. No delegate, no outside contact beyond the PubMed tool, SCI_CODEX not contacted, ADV-407 not read.

| Header | |
|---|---|
| Outcome | checked: each repaired sentence against `ADV-467 out/` (group_means_and_ratios.tsv, long_values.tsv, ppxy_scan.tsv) and the five PubMed records; confirmed: no number changes; changed: repairs 1 to 5 in the register cell and the dated delta, one repair widened (see 5) |
| Build | `repurposing_view.py package --pages-out` on the merged tip before and after the edit, 42 files each, exit 0 |
| Live | **Nothing is live.** The deploy by the Actions-authorized role is the next step. |

## Duplicate check by content (2026-12-04)

The ADV host checked by assignment. Repeated by content: the perampanel register cell and delta section 5 held none of the five repairs ("four series", "a few dozen reads" and the bare partner sentence were present). Not stopped.

## Predictions (file `ADV-475/PREDICTIONS_before_edit.md`; honest note on its timing is inside the file)

| Prediction | Outcome |
|---|---|
| P1 no number changes | **Confirmed**: 14 to 41, 143, 3.6 and 5 against 5 are unchanged; 25 to 82 replaces "a few dozen" |
| P2 repair 5 needs one more qualifier | **Confirmed**: organoid control 760.3 and P47T cerebellum control 3.884 lie outside the band, so the sentence says that their control arms lie outside it too |
| P3 PubMed negative still 0 | **Confirmed**: `WWOX AND (NETO1 OR NETO2)`, no date limit, 2026-12-04, 0 records (the tool maps to all fields) |
| P4 partner rule is a background statement in 26448475 | **Confirmed**: the abstract opens with "GluK4 and GluK5 are high-affinity subunits that require co-assembly with GluK1-3 for functional expression" and its own measurement is the adult-mouse western blot; recombinant support is 1373632 and 22509486 |
| P5 only `perampanel` changes; radiprodil unchanged; 241 cards | **Confirmed** |
| P6 base hash differs from ADV-468's | **Rejected**: the base on the current tip equals `d9e5913c…` (no other landed line changed the section) |

## What each repair says, and its source (labels: sheet or file, row, replicate unit, species)

| Repair | New wording (card) | Source re-checked | Note |
|---|---|---|---|
| 1 | "four knockout or deletion contrasts from two GEO series, 2 to 4 animals per arm; whether the contrasts share animals or litters is not stated in any record"; "the ratio of group means of Grik5 to Grik1 mRNA in the mutant arm is about 14 to 41" | `group_means_and_ratios.tsv`: contrasts GSE158682 cortex Syn-Cre (n 3 v 4), GSE158681 hippocampus Syn-Cre (3 v 2), Nestin-Cre (2 v 2), germline KO (2 v 3), mouse, animals, TPM; ratios 39.94, 32.85, 40.55, 13.84; P47T forebrain 32.55, 25.86, 20.39 (CPM, 5 v 5, same ten animals) | the ADV-467 result already marks the P17 animal overlap as NOT CHECKABLE; I did not add the wider per-animal range (12.5 to 46.7) because the card states group means |
| 2 | Neto defined as auxiliary subunits of kainate receptors; PPHY "a PPxY-type candidate motif, not a demonstrated binding"; negative with query, corpus, date; "removes one direct route to the pore-forming subunits and no other" | `ppxy_scan.tsv` (UniProt, human: GRIK1 to GRIK5 none; NETO1 PPHY 390, NETO2 PPHY 395); PubMed 0 records now; STRING and IntAct 2026-11-19 as ADV-467 recorded, not rerun; 35654603 abstract (Neto1 or Neto2 auxiliary subunits) | the negative's corpus is PubMed all fields via the connector; STRING and IntAct are the older ADV-467 check |
| 3 | "in recombinant expression work, and as stated in the background of an adult-mouse protein paper (abstract level), GluK4 and GluK5 need a GluK1 to GluK3 partner for functional expression" | 1373632 (rat clones, coexpression), 22509486 (single-molecule counting, GluK2 and GluK5 2:2, retention of GluK5 homomers), 26448475 abstract | the assignment wording "recombinant and adult-mouse protein work" would have implied 26448475 measured the rule; its abstract states it as background, so the card says so |
| 4 | "143-fold on 25 to 82 Grik1 reads per library" | `long_values.tsv`, organoid GRIK1 table_value, four knockout organoids: 68, 25, 82, 50 (one parental line, human) | unit: organoid library |
| 5 | "the control arms show the same range (about 17 to 40 at P17, 24 to 27 in P47T forebrain)" and "so do their control arms" lie outside for organoid and cerebellum | control ratios: P17 16.93, 24.33, 25.49, 40.38; P47T forebrain 24.04, 26.83, 27.22; organoid WT 760.3, P47T cerebellum WT 3.884 | widened beyond ADV-474's fix, whose phrase alone would have implied every control arm lies in the band |

The delta (section 5a, 5b, 5c) carries the same qualifiers: the control values by contrast, the exceptions, the GEO accession names for the P17 contrasts, the 26448475 background-statement note and the Neto definition.

## Measured (script `ADV-464/section_check.py`, log `ADV-475/LOG_section_check_base_vs_new.txt`)

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`) | Bytes |
|---|---:|---|---:|
| Base: merged tip 61ebc3693, before my edits (= ADV-468 build) | 241 | `d9e5913cd20549379dc8d901ec20d7736ff69c5622f15bfe93e5f15d3f1eb322` | 443,977 |
| New: after the register cell and the delta | 241 | `01f0013282e181ce33204bfe62c38e92f7d3c53c9eae3c445f2a8853c1f8999a` | 444,613 |

Added: none. Removed: none. Changed: `perampanel` only; radiprodil unchanged (its text comes from its own row). The block is printed whole: the extracted card text carries the new passage to its last word, followed directly by "What would move it forward" (no clip). Strings `mg/kg`, `µM`, `nM`, `micromolar` are absent from the card text. Local checks: `repurposing_view.py check` exit 0 (full/it and shareable/en current); `test_repurposing_compound_analyses.py` OK; `scripts/public_release_gate.py` exit 0.

**Expected live section hash after the deploy: `01f00132…999a`**, only if `main` carries nothing else that changes the section by then (ADV-476 edits other cards in parallel: recompute if it lands first).

## Limits

- Abstract level for all five literature records; no full text read. STRING and IntAct were not rerun.
- Animal overlap among the P17 contrasts stays not checkable.
- The ADV-474 side findings (a milligram-per-kilogram figure on the `ov329` card, potency strings elsewhere, the `lang="it"` wrapper) are ADV-476's or ADV's and were not touched.

## Cost

`session_model_census.py --json --dir /home/desktop/.claude/projects/-home-desktop-legend-development--claude-worktrees-sci-adv475` before this line: 28 turns, model claude-sonnet-5-5 only, effort high, birth context 32,455, peak context 92,065, cache creation 81,359, cache read 1,888,346, output 13,850. No delegate.

## Validation rule (research decision)

- **Decision named:** whether the perampanel card ships with its qualifiers; which section hash to expect after the deploy.
- **Minimum useful result:** the five repairs in the package and a new hash with only `perampanel` changed. Met locally.
- **GO action:** deploy `main` after this lands; compare the live section hash with `01f00132…` (or a fresh `package --pages-out` build of the landed `main`) and open `#analysis-perampanel`.
- **NO-GO consequence:** a live hash still equal to `d9e5913c…` after a deploy of the landed `main` is a publishing failure; if ADV-476 landed first, expect a different hash and compare card by card with `section_check.py`.
- **Inconclusive use:** a different hash from other landed lines does not invalidate the repairs; recompare the perampanel article only.
