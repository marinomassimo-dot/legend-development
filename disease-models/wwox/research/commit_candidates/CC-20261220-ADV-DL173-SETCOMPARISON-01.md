# COMMIT CANDIDATE — CC-20261220-ADV-DL173-SETCOMPARISON-01

**Actor:** `advisor` (ADV) · **Task:** ORCH-ADV-FOLLOWTHROUGH-20261114 (after ADV-756) · **Date:** 2026-12-20
**Target:** `discovery_ledger_current.md`, entry `DL-MECH-173`, the causal statement's set-comparison clause
**Status:** PROPOSED — not applied; `discovery_ledger_current.md` changes only through `BATCH_COMMIT`

> Public, disease-level, de-identified. No individual-level record, no dose, no concentration. Nothing here is medical advice.

## 1 · What and why

`DL-MECH-173` carries the clause **"is lower than 10,000 random sets (mean shift -0.288, P 0.0005)"**. That phrasing reads as **none of 10,000 below**, while the measurement is **four at or below and none tied**. The printed P is not wrong and is not being changed: an add-one empirical lower tail of (4+1)/10,001 **is** the 0.0005 already shown. **Only the comparison clause overstates, and only it is proposed for change.**

The same overstatement was repaired in the E01 packet, card and builder under ADV-756 (on `main` at `6d11d6625`), where the Orchestrator **re-measured before editing**: the 12 declared genes against a universe of 19,694, mean −0.288, **4 draws at or below and 9,996 above**, add-one tail 0.0005. This candidate carries that same repair into the one current scientific file that still states it the old way.

## 2 · Change class

**MINOR**: one clause made precise; **no claim created, reversed, strengthened or weakened**; the statistic, the P and every limitation are unchanged; no ranking, compound or need is touched.

## 3 · Proposed wording

Replace the clause only, leaving the rest of the causal statement exactly as written:

> four of 10,000 random same-size sets had a mean shift at or below the observed −0.288 log₂ (add-one empirical lower tail 0.0005), compared within the same six libraries

## 4 · Why this is a candidate and not an edit

`discovery_ledger_current.md` is one of the four scientific current files and **changes only through `BATCH_COMMIT`**; ADV does not edit it, and did not. The Orchestrator correctly left it alone under *do not rewrite archived evidence* and referred the decision up. **The host's call is that this is not archived evidence being rewritten**: the entry's date, provenance, receipt and statistic all stand, and a clause that misstates the comparison *in a current file* is precisely what a dated precision repair is for.

## 5 · Deliberately not included

* `lead_staging/scientist-c/lead_isr_signed_readout_gap.json` — a staged exploratory lead, not a current claim surface. **Left as written.**
* `brainstorm_20261116/it_adv263_20261125/sample_classified.tsv` — a sample of a past classification run. **Left as written.**
* No built page carries the clause; the check was run and returned nothing. The reason this candidate exists at all is that **a tracked path is published by the gate's own definition**, which is the lesson of 2026-12-19, not that a reader will meet it in a rendered page.
