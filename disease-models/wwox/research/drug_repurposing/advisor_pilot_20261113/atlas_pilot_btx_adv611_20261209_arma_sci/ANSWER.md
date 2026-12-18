# ADV-611 ARM A (Atlas available), sealed answer

ATLAS-DECISION-PILOT-20261207, case BTX-A51 in WWOX loss, Supplementary Fig. S7G of Steinberg et al., Brain 2026 (PMID 42397075, doi:10.1093/brain/awag239). Reader: SCI window, sonnet, medium effort. No mandate bound. Research use only; nothing here is medical advice; no dose, regimen or exposure figure of any compound appears in this file.

## 1. Chosen next experiment

**One measurement:** the absolute number of NEUN-positive cells per organoid, with the total cell count and the SOX2-positive count beside it, in the engineered WWOX-knockout line treated with BTX-A51 versus vehicle. Add a treated wild-type arm and at least three independent differentiations, with the organoid as the unit. Read the NEUN-positive cells against SATB2 and CTIP2 in the same organoids (the S7G layer markers).

**What the alternative outcomes discriminate** (two explanations of S7G, predicted observable for each):

| Explanation | Predicted observable | Counterexample that would reject it |
|---|---|---|
| E1. MYC lowering adds neurons | NEUN-positive count per organoid rises; total cells not down; progenitor pool still viable | NEUN count flat or down |
| E2. The NEUN fraction rises because progenitors or other cells are lost (cytostasis or toxicity of a multi-kinase compound) | NEUN count flat or down; total cells down; SOX2 count down | NEUN count up with total cells preserved |

- Count up with total preserved: the neurogenesis reading is strengthened. The held card (`continuous_compounds/README.md` line 810, row `btx_a51`; `btx_a51/README.md`, Decision evidence) says the same.
- Fraction up, count flat or down: the branch is lowered (compositional or antiproliferative effect).
- The layer markers split a gain further. S7G shows SATB2 and CTIP2 not different between KO and KO+A51. A NEUN gain that reaches neither marker would be a neuron class the panel does not name, so the readout has to say which NEUN-positive cells are added.
- Qualification: a compound-independent second way of lowering MYC (not run here) is needed before any gain is attributed to MYC.

## 2. Key source

- Steinberg et al., Brain 2026, PMID 42397075, doi:10.1093/brain/awag239, **Supplementary Fig. S7G** (File010, PDF page 12; Atlas locator `PMID:42397075:054f7c3f3f026e16ce6c`, deepdive manifest `entries[23]`). Arms: WT untreated, WT vehicle, KO-1B, KO-1B + A51. Graphical readings: SOX2+ about 60 to about 33 percent, SOX2+MYC+ about 72 to about 50, NEUN+ about 6 to about 18; SATB2 and CTIP2 not different KO versus KO+A51. Replicate unit: organoid (4/4/6/7 per the legend); species: human, hESC-derived organoids; one clone, one differentiation.
- Repository lines: `analysis/a51_antiproliferative_confound_20260921.md` §1 (no denominator and no total count for the treated arm; Fig. 2D gives genotype totals only: WT 5649, WWOX-KO 3020, SCAR12 3422, WOREE 5916; redistribution arithmetic predicts NEUN about 8.2 percent against about 18 observed); `btx_a51/README.md` dated lines 2026-12-05 (share versus count not settled; the Brain page returned a 403/challenge page on that date and was not retried here).

## 3. What was actually used (in order)

Clock: first Atlas query 09:19:38Z, last read 09:20:33Z by the system clock. That is about one minute for about nine tool calls, shorter than I would expect; I report the clock as it gave it. Either way it is inside the 20-minute budget.

1. CLI `agent_access.py --query "BTX-A51"` on the pinned build (revision 5ed0e8d, confirmed in the output): 11 records; top hit `comparison:btx_a51`, README line 810.
2. Registers: `continuous_compounds/README.md` lines 805-840 (the row text), then `btx_a51/README.md`.
3. `grep` for S7G / awag239: found the three A51 analyses.
4. MCP `legend_map` on `comparison:btx_a51`: returned the decision_evidence field (outcome, availability partial, S7G locator). **Access note:** the MCP server answered at revision `7baaf664c`, not the pinned 5ed0e8d. Checked: the pinned CLI returns the same locator `054f7c3f...` with the same finding text, and the card and analysis files I read are unchanged between the two revisions in my worktree.
5. MCP `legend_evidence` on PMID 42397075 (49 locators, first 12 read): the S7G locator, plus panel-versus-text flags on other figures.
6. Registers again: `a51_antiproliferative_confound_20260921.md` §1-2 and `cdk9_selective_arm_census_20260921.md` §1 and §5.

No PubMed or publisher fetch was made. Every panel value is a held reading, not re-opened (the reading_status of the S7G locator is `sought`, not `found`).

## 4. Contrary or qualifying evidence

- Panel values are graphical readings from a prior session's attestation; the paper is not in PMC and its page is behind a challenge page.
- The S7G fractions and the S7F double-positive bar do not share a denominator (SOX2+MYC+ plotted above SOX2+), so the fractions themselves are unreliable before any count is taken.
- BTX-A51 is multi-kinase (CDK9 among its targets), so MYC attribution needs an orthogonal arm. `cdk9_selective_arm_census_20260921.md` §5 proposes procurable selective comparators and an exposure-duration axis (continuous versus brief) to separate rescue from an antiproliferative effect. No number for either is stated here.
- Partial counter to E2: the redistribution arithmetic in the confound analysis gives about half the observed NEUN fraction under pure progenitor loss, so a mixed effect is possible.

## 5. Did an Atlas-discovered, source-verified finding change the choice or the decisive readout?

**No change to the chosen experiment.** The layer-marker split in the readout came through the Atlas, but it was already in the registers.

- Which step: step 4 (MCP `legend_map`, decision_evidence field) gave the experiment and its alternative outcomes in one record; step 5 (`legend_evidence`) gave the SATB2/CTIP2 split.
- Already known? Yes. The same split is in `btx_a51/README.md` (first table row) and in the confound analysis; the count-versus-fraction decision was written on the card on 2026-12-04.
- Classification: **easier navigation** (the decision field and locator were one call away; the registers route needs the three-file path above) plus **previously known result**. No new discovery; no unverified hypothesis was promoted. One **technical access item**: the MCP serves the live revision, not the pinned one (workaround: pinned CLI, same locator confirmed). A registers-only arm would very likely reach the same experiment; the expected difference is speed, not content.

## 6. Measured cost

`session_model_census.py --json --dir <own project folder>` at 18 turns, taken just before the final edits (so the whole session including setup, not only the search): model claude-sonnet-5-5 on 18 of 18 turns, effort medium, no mid-run change; cache_creation 78,264 tokens, cache_read 906,746, output 11,768; peak context 78,266. Search-only cost is not separable from this figure.
