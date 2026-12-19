# ADV-688 — would the order of the ranking change if distinct-paper depth were an input?

**Window:** IT Orchestrator, 2026-12-19. **A counterfactual, reported; not applied.** Nothing written to `ranking.json`, no status or group changed, no compound proposed or demoted, no BATCH_COMMIT file touched. Not medical advice; no dose, concentration or exposure figure.

## Answer first

**No: the top of the order does not change under any rule I tried.** Position 1 is the same in **24 of 24** combinations (3 views × 2 ways of counting papers × 4 rules). The count cannot move the top because **every unit that leads a view rests on exactly one paper**: the four units in G1 and G2b (AAV9 gene addition, ethosuximide, lithium, d-APV) each have a count of 1, so the axis is constant where the top is decided. It varies only at the bottom of the listed positions (vigabatrin: 2 or 5 papers). The one rule that moves anything meaningful (a tie-break) moves a unit whose group is *defined* by mixed and null results. So I read the axis as **descriptive for the top**, and I would stop treating it as a pending decision for the order; what remains is the display flag ADV-678 already shipped. That reading is mine; the decision is ADV's.

## Step 0 (both perimeters: repository text and `files/` by name)

No earlier work computed an order under a provenance criterion. Nearest, none of the same shape:
* `ranking_it8_p9_20261029/README.md` §2 "Source independence" states that distinct-paper counts "are shown" and "do not establish independence", and records on 2026-11-17 that "ranking.json and positions [are] unchanged" when the first five units were collapsed by origin. That is a report on independence with **no counterfactual order under a rule**.
* `brainstorm_20261116/it_adv025_20261117/` (my own table, 2026-11-17): the first five units rest on four independent origins, positions 2 and 3 on one experiment. It computed origins, not an order.
* `whatif_a51.py` (coverage_it11_p21): a what-if about network connection, unrelated. File names containing "counterfactual / what-if / distinct-paper / provenance-order" under `files/` and `disease-models/` (7) are on other questions (IL-18 burden, perampanel heteromers, nuclei decomposition, A51 network).
I judged the first two not to be "a what-if of this shape" and went on; ADV can overrule that.

## What "the order" is (so the counterfactual is on the right object)

The ranking is **ordinal groups** (G1, G2a, G2b, G3, G4a, G4b, G5, GU); "within a group the order is alphabetical and means nothing: ties" (README §2). The three selection views (general 8 positions, partial 8, broad 1) are exactly that: group, then the label in ASCII order. **I reproduced the stored order from that rule before changing anything (EQUAL in all three views)**; a counterfactual built on a rule that does not reproduce the current order would be unfounded.
The coverage record (`coverage/priorities.json`, 1,065 rows) has **no order by design** ("no score, no ordering by evidence volume; order is need id then row id"), so a counterfactual there would mean inventing an order. I did not.

## Rules (one sentence each) and the orders they give

* **C, caution:** no reordering; units resting on exactly one paper are marked.
* **T, tie-break:** inside a group, more distinct papers first; units with no count after those with one; further ties as before.
* **D, demotion:** a unit resting on exactly one paper drops one group; a unit with no count or no WWOX-system result stays.
* **D2:** as D, and a unit whose count is not computable is treated as resting on one paper.

Paper counts: **unit** = the "replication" text of the unit's WWOX-evidence component (7 units have a result; AAV9, A51, ethosuximide, d-APV, lithium = 1 paper, vigabatrin = 2, ketogenic diet not computable, apinocaltamide no result); **cover** = the union of PMIDs over the unit's coverage rows with pertinent assertions (same except vigabatrin = 5, ketogenic diet = 1 with one assertion naming no paper). The row-to-unit map is manual and in the script.

General view (positions 1–8; `[n]` = paper count by the unit count):

| rule | order |
|---|---|
| current | AAV9 > Ethosuximide > Lithium > d-APV > A51 > Ketogenic diet > Vigabatrin > Apinocaltamide |
| C | unchanged (five of the eight positions carry the "one paper" mark: AAV9, ethosuximide, lithium, d-APV, A51) |
| T (either count) | AAV9 > Ethosuximide > Lithium > d-APV > **Vigabatrin** > A51 > Ketogenic diet > Apinocaltamide (vigabatrin 7→5; A51 and ketogenic diet down one) |
| D (unit) | AAV9 > Ethosuximide > **Ketogenic diet** > Lithium > Vigabatrin > d-APV > A51 > Apinocaltamide |
| D2 (unit) | AAV9 > Ethosuximide > Lithium > Vigabatrin > d-APV > A51 > Apinocaltamide > Ketogenic diet |

Partial view: top (ethosuximide) unchanged under all rules; T moves vigabatrin 7→4; D moves the ketogenic diet 6→2 (unit count) and D2 vigabatrin 7→3. Broad view (AAV9 alone): unchanged. Full table with both counts: `ADV-688_counterfactual_output.txt`.

## What the rules show

1. **The top is insensitive** (24/24). The reason is structural, not a coincidence of ties: all four units above G3 with a result have count 1, and the only G1 has no sibling in G2a to be passed.
2. **T moves one unit, vigabatrin, in G3.** G3 is defined as "tried in a WWOX system with mixed, null or case-level results: the study is to learn which holds"; vigabatrin's own assertions are 2 benefit, 3 null, 1 partial, 1 unresolved of 7. A paper count is not sign-aware: here more papers means more mixed results, so a rise on that count is not a rise in promise. And the count itself is unstable: 2 papers (unit) against 5 (coverage; I did not read what kind of papers the five are: they are identifiers, README §2 "counts of PMIDs and receipts are counts of identifiers, not independence").
3. **D and D2 distort.** D rewards the units that have no countable paper: the ketogenic diet (count not computable) jumps from 6 to 3, above lithium, only because it is immune to the demotion. D2 repairs that by treating "not computable" as one paper, and then it just pushes vigabatrin up and A51 down. Also G1 and G2b are already defined by the one-paper limit ("one paper, one laboratory" in the G2b text; "may be a single row" in G1), so a demotion would count the same limit twice.
4. **What the count does not see** (my 2026-11-17 table): ethosuximide and lithium are two positions on **one** paper and one experiment; across the seven units with a result, the coverage count finds **9 distinct papers**, 32000863 behind two units (U17, U24) and 35573960 behind two (U15, U20). A per-unit count therefore overstates independence between positions.

## Could not be scored (printed, as asked)

* Units: 69 rows; 37 carry a group; of these **30 have no result in a WWOX system, so a paper count does not apply**; 7 have a result; **6 have a computable count, 1 (ketogenic diet) is not computable** (no source PMID in its assertions).
* Selection views: 17 listed positions over 8 units; 13 positions have a computable count, 2 have no result (apinocaltamide, ×2), 2 not computable (ketogenic diet, ×2).
* Coverage record: **1,055 of 1,065 rows cannot be scored** (10 carry a pertinent assertion).
This is the objection ADV pre-accepted, and it applies: for the 1,065 rows **no defensible order rule exists**, because there is no order and 99% of rows have no pertinent assertion. For the 8 units in the views a rule exists and was run; its result is above.

## Limits

* A count of PMIDs is a count of identifiers, not of independent groups; I did not read the five coverage papers of vigabatrin, nor author lists (the repository holds none).
* Two counts disagree on one unit (vigabatrin); all rules give the same order for both, but the number quoted depends on the count.
* The row-to-unit map for the coverage count is manual (8 coverage ids onto 7 units); an error there would move the cover column only.
* Order inside a group is the ASCII order of the label; that reproduced the stored order, but it is a stated tie rule, not a ranking by merit.
* I tried four rules; others (a graded penalty, a count that excludes null results, a count of independent origins) were not run. An origin-based count would make positions 2 and 3 one origin, which does not change the top either (position 1 rests on one paper and one laboratory by the same table).

## Files

`ADV-688_counterfactual.py` (reads the three files, reproduces the current order or stops, prints every order), `ADV-688_counterfactual_output.txt`. No RP-062 line: no outward sentence changes.
