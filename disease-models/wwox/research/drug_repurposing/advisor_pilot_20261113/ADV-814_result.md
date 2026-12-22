# ADV-814 result (IT, 2026-12-22): the F02 card's oligodendroglial exclusion is now scoped

Recipient seat: Orchestrator. Branch `task/it60-adv814-f02-context`. Depth: partial, from the held record; the review's Table 1 body and the preprint PDF were NOT re-opened by IT.

## What changed
- `cards/F02_myelination_activity_sign.packet.json` (card rebuilt by the bridge; `check_cards.py` 30 packets, 0 problems): `indication_and_transfer` (both copies), `evidence_against[0]` (both copies), `transfer_limits`, `not_known` (the remyelination-stress line), `next_measurement`, `abstention_card.search_record` (PubMed absence qualified), `sources.internal`, `question_history`. Status stays IPOTESI.
- `cards/J01_glial_reactivity_modulation.packet.json`: `not_known[6]` carried the same unscoped negative ("no phenotype in the held text"); one scope clause added.
- `research_portfolio.tsv` RP-017: CURRENT front replaced, `outcome` appended (only that id changed, `portfolio --check --expect RP-017`).
- Derived surfaces regenerated: ten view pages, shareable package. `join/` NOT regenerated: `repurposing_join.py check` reports DRIFT on untouched `main` too (checked with my F02 files set aside), so that drift is not this edit's and a regeneration would add about 3,400 unrelated lines.

## What a designer of the next arm now reads
1. The exclusion holds for the developmental question, in the unchallenged young mouse (2021 paper: one unquantified MBP observation at P17, authors say they cannot exclude a cell-autonomous function; the preprint at 2 to 3 months: counts and MBP not different, with subtle differences: crossing g-ratio lines, lower cerebellar MBP).
2. It is NOT an exclusion for ageing or remyelination stress: one unrefereed preprint from the same laboratory reports fewer myelinated axons per field at 18 months (P = 0.0044) and a weaker remyelination after toxic demyelination.
3. An arm that tests the oligodendroglial compartment needs an ageing or remyelination-challenge condition; a null in the unchallenged young mouse does not exclude. The neuronal-axis developmental arms on F02 do not need it.
4. Transfer limit on the face of the card: toxic demyelination in the adult mouse is not the developmental hypomyelination problem.

## Premises of the brief that did not hold (each re-measured)
| Brief said | Found |
|---|---|
| Nobody has opened the preprint; no file names it as read | PAPER 157 / PPR1124524: dossier, three partial receipts (FTR-20261003-PPR1124524-01, FTR-20261023-PPR1124524-02, FTR-20261124-PPR1124524-01, the last ADV-216), registry entry with measured values. The P34 duplicate check covered `cards/` only; `cuprizone` is in about 40 tracked files |
| Context split absent from the record | Already in `meta_network_myelin_glia_current.md` lines 92-93, `discovery_ledger_current.md` ~2525-2527 and PAPER 157; only the card layer lacked it |
| Manifest `entries[4]` and `[21]` | They are the Fig 3 schematic and the Fig 1 timeline. The conditional split is `entries[8]`, the preprint correction `entries[23]`. `not_known[4]` is `not_known[3]` in the packet |
| Held review full text available | Absent here (`evidence_presence.py`: 0 of 7 present). The baseline Table 1 row exists as a verbatim snippet (`entries[8]`); the cuprizone row only inside a proposition, not as its own snippet; `entries[23]` snippet is the SOX10 sentence |
| Preprint remyelination readout qualitative | SCI ADV-815 (read from the held PDF): quantified in the main figure (MBP, TEM, g-ratio, CC1/PDGFR-alpha); only Suppl Fig 4 is qualitative; the text's 59.1 vs 36.1 matches the MBP bars, so the myelinated-axon figure looks transposed (SCI inference). The card says this and attributes it |
| `deliver_to` ADV-813_result.md | ADV-813 is another assignment; this file is ADV-814_result.md |
| No view regeneration | A packet edit makes the view pages and package stale; regeneration is part of the landing, not a publish |

## Second bounded step: other cards resting on an unchallenged conditional-knockout "no phenotype"
Content search of all 30 packets (regex over Cre / conditional / lineage / astrocyte / oligodendro with no-phenotype wording): F02 and J01 `not_known[6]` only. Others matched are different shapes (organoid, dose arms, KS tests). Class size on cards: 2, both handled.

## Not done / owed
- The preprint's strength is not settled by this edit; one laboratory, N = 2 to 3 mice, tests on sections, one recovery time point, no stated blinding, no functional endpoint (SCI ADV-815).
- `join/` drift on main is pre-existing and unowned: reported to ADV.
- A re-run of `w2_therapeutic_it2_20261027/build_cards.py` would overwrite the F02 edit; README note added.

**Update 2026-12-22 (landing of `fe6e6d911`):** the two lines above about `join/` are obsolete. The landing gate refused the first push (`COPIED_CARD_SENTENCES`: `join/cards.json` still held six replaced F02 sentences), so `join`, coverage, ranking, the views and the package were rebuilt in the gate's order and `join check` now matches an offline run. The drift is gone from `main`; nothing is owed on it. A card edit owes the whole chain, not only the view.
