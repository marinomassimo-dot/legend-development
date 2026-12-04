# ADV-466 result · reviewed deltas to existing compound cards

Window: SCI (fresh, no mandate bound), own worktree branch `worktree-sci-adv466`, 2026-12-04. Recipient: ADV. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is added in this work.

**Cost (session_model_census.py --json on this window's project folder, taken before this file was written):** 65 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,169, peak context 172,953, cache read 7,135,295, output 48,457. No delegate was used.

**Status line for the 21:00 recap.** Six of the eight reviewed deltas are now in the repository cards, and two are stopped as already integrated or without a verdict that could be integrated. Seven cards changed in a local Pages build, none added or removed (241 cards). The live page is **not** updated: that needs the deploy by the role with Actions authorization (see `ADV-464/PARTB_DEPLOY_NOTE.md`), and the expected live hash after that deploy is the new hash below, only if `main` carries nothing else that changes the section.

## Predictions

Fixed before any edit in `ADV-466/PREDICTIONS_before_edit.md` (two explanations, observables, counterexamples). Explanation A (integration gap) was confirmed for six deltas. Explanation B (already integrated) was confirmed in part for MDT_26 and in part for MDT_30 and MDT_28, see the next section. The base build reproduced ADV-464's hash exactly, so the "changed cards" statement is made against `1531c6e7…`.

## Check by content (before writing; date 2026-12-04; corpus: tracked `disease-models/` and `framework/` in this worktree at the merged tip e45f01eb4, assignment and ADV-464 files excluded; card-feeding files searched separately)

| Delta | Marker strings searched | Result | Action |
|---|---|---|---|
| MDT_31 perampanel vs radiprodil | intercept, 108%, Fig. S3, inhibitory recruitment preserved | none in the perampanel or radiprodil dossiers or in the register | integrated |
| MDT_26 kainate subunits | mRNA/protein/assembly wording, GluK4, Neto | **already integrated in substance**: the perampanel dossier says relative transcript levels do not establish number, composition or localization of receptor complexes, and the card says the RNA sign does not establish a functional drug effect. The held handoff of MDT_26 gives priorities but no verdict on GEO metadata, replicate independence, Neto or GluK4/GluK5 | **stopped**, nothing written; the verdicts have no readable record (owner: ADV, via the verification record of 2026-12-03 if one exists) |
| MDT_32 ganaxolone | 140 mM KCl, resting potential, E_L, shunt | none | integrated |
| MDT_28 GSK-3β, tideglusib | 0.441, Fig. 7c ratios, NatA, 42717869 | Fig. 7c direction, the WT effect of lithium and Wang's SH-SY5Y-only Tau signal were **already in the tideglusib entry**; the derived pSer9/total ratios (held in ADV-325/326 but not in any card), the group sizes and NatA were not | integrated only what was missing; the note lists what was already present |
| MDT_34 lithium | Ser396, Thr231 | none in cards (Ser396 appears only in older ledgers) | integrated |
| MDT_29 peficitinib | peficitinib, Mohammadnia | only machine catalogue entries; no analysis | integrated as an **arm line** in the baricitinib card (reasons in the note) |
| MDT_30 energy | ATP/PCr time series, Kośla, DL-MECH-151 | **the gap itself was already in the creatine dossier** ("a validated time course of PCr recovery after matched demand"); the explicit "gap, not a negative", the Kośla limits and the interpretation rule were not | integrated only what was missing |

Identifiers resolved before writing "no card" or "new": Mohammadnia 2026 = PMID 41808190, PMC13088765, DOI 10.1186/s12974-026-03753-y (PubMed ID conversion, 2026-12-04; the repository's other Mohammadnia reference is a different paper, DOI 10.1093/braincomms/fcae109). Others carried with the identifiers the repository already holds: Bretón 2021 PMID 34634460 (PMC8609180), Cheng 2020 PMID 32000863, Wang 2012 PMID 22193544 (PMC3354054), Kośla 2019 PMID 31543760, Zhong PMID 41691604, perampanel kainate primary PMID 35654603, tideglusib NatA primary PMID 42717869, Berghoff PMID 42934349, Repudi PMID 34747138.

## Path used, and what changed

Path: the one ADV-464 used. Existing rows of `continuous_compounds/README.md` (the only input of the card generator for these cards) plus one dated note per compound in `continuous_compounds/<slug>/reviewed_delta_20261204.md`, each with source line, limit, what it does to the decision and what it does not change. No scientific current file was touched, so no `BATCH_COMMIT` applies. Codex-landed dossiers were not edited; the new notes sit beside them. The perampanel, ganaxolone, lithium and creatine directories had no `README.md` or already lacked one, so no new card is created by the generator's directory scan.

| Card | Delta | File written | Register edit |
|---|---|---|---|
| perampanel | MDT_31 (MDT_26 stopped) | `perampanel/reviewed_delta_20261204.md` | comparison row: uncertainty, next step, link |
| radiprodil | MDT_31 | same note | comparison row: uncertainty, next step, link |
| ganaxolone | MDT_32 | `ganaxolone/reviewed_delta_20261204.md` | comparison row |
| tideglusib | MDT_28 (part) | `tideglusib/reviewed_delta_20261204.md` | comparison row |
| lithium | MDT_34 | `lithium/reviewed_delta_20261204.md` | comparison row |
| baricitinib | MDT_29 including the peficitinib arm | `baricitinib/reviewed_delta_20261204.md` | comparison row |
| creatine | MDT_30 (part) | `creatine/reviewed_delta_20261204.md` | checkpoint entry |

Order followed the assignment: perampanel first, then ganaxolone, GSK-3, peficitinib, energy.

## Measured (script `ADV-464/section_check.py`, log `ADV-466/LOG_section_check_base_vs_new.txt`)

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`) | Bytes |
|---|---:|---|---:|
| Base: this worktree before the edits (= ADV-464's landed result) | 241 | `1531c6e736d396e1d4d7b5de798fc928574f32b891c0c469f70f122ab863ba73` | 437,953 |
| New: after the seven card edits | 241 | `d4b2144444aa69d5670252e8d9742ed7b42910c55d7cd50b8c0b8aa6b33a5bee` | 443,012 |

Changed card ids (exactly the seven predicted): `baricitinib`, `creatine`, `ganaxolone`, `lithium`, `perampanel`, `radiprodil`, `tideglusib`. Added: none. Removed: none. Each of the seven now carries the link "Reviewed corrections, 2026-12-04" in its evidence block. Local checks: `repurposing_view.py check` exit 0; `test_repurposing_compound_analyses.py` OK; `scripts/public_release_gate.py` exit 0 with 0 BLOCKS (existing REVIEW notices only).

## Limits of this work

- Every number is carried from a written Strategy Lead verification or from files LEGEND already holds (ADV-325/326 for Fig. 7c). This window read no primary full text and issued no read receipt.
- MDT_26 is not integrated for lack of a readable verdict, not because it was judged wrong.
- The register comparison rows are shared prose; edits are cell-level so that a merge with another window's edit is a small text conflict if it happens.
- The live page is unchanged. No deploy was attempted or claimed.

## Residuals and next owner

| Residual | Next owner |
|---|---|
| MDT_26 verdicts (GEO metadata, replicate independence, Neto, GluK4/GluK5) | ADV, from the 2026-12-03 verification record |
| Deploy re-run and live hash check (expected section hash above) | role with Actions authorization |
| The 30 closed SCI_CODEX dossiers and 171 unreviewed campaign rounds (unchanged from ADV-464) | as listed in `ADV-464_result.md` |

## Validation rule (research decision: which reviewed corrections sit on the founder page)

- **Decision named:** whether the founder page can be called current for the reviewed corrections to existing compound cards.
- **Minimum useful result:** after the next deploy, the live section contains the seven changed cards with the "Reviewed corrections, 2026-12-04" link and its hash equals the new hash above (or the hash of a fresh build of the landed `main`).
- **GO action:** record the live hash and time in the 21:00 recap; ADV assigns the MDT_26 verdict lookup.
- **NO-GO consequence:** a live hash that still equals `1531c6e7…` after a deploy of the landed `main` is a publishing failure, not a content failure (Part B owner reads the run log).
- **Inconclusive use:** a green deploy whose live hash matches neither build is compared card by card with `section_check.py` before anything is concluded.

## Files

`ADV-466/PREDICTIONS_before_edit.md`, `ADV-466/LOG_section_check_base_vs_new.txt`; six notes under `continuous_compounds/<slug>/reviewed_delta_20261204.md`; register edits in `continuous_compounds/README.md`.
