# CC-20261219-IT-LACTATE-PYRUVATE-SPLIT-01

- **Class:** ORDINARY (research-layer; wording of one ranking caveat and one card sentence; touches no consolidated baseline claim). It owes the ranking regeneration and the view trio (ranking first).
- **target_wm_version:** none.
- **Source:** ADV-701 (host decision, 2026-12-19) and the held MetaboLights assignment file of MTBLS12344, read again for this candidate by the Orchestrator (own script, not a blind reader): `files/deepening_downloads/n_acetylneuraminic_acid_20261126/m_MTBLS12344_LC-MS_alternating_hilic_metabolite_profiling_v2_maf.tsv`, 4,342 bytes, SHA-256 prefix 8bd1add7e482; the two other copies are `…/SLC7A11_20261216/SCI_CODEX/timecourse/inputs/` (byte-identical) and `…/l_glutamine_loop_20261124/` (JSON under a `.tsv` name). Receipts `FTR-20261026-42909904-01` and `FTR-20261026-42909904-02`.
- Class-level; a *Drosophila* head metabolomics deposit; no dose, no concentration, no suitability statement; not medical advice.

## What was read (held bytes only; nothing fetched)
The table has 14 rows, 12 distinct metabolites, and 81 columns. **Identification columns:** `metabolite_identification` (row name), `chemical_formula`, `mass_to_charge`, `retention_time`, `reliability` (MSI:1 in 14 of 14). **Value columns:** `smallmolecule_abundance_sub`, `…_stdev_sub`, `…_std_error_sub` (empty in all 14 rows), 18 blank and pooled-QC columns (`Matrix_Blank_1-6`, `Pool1_1-6`, `Pool2_1-6`; populated in 14 of 14 rows, except three blank columns empty for citrate) and **40 experimental-sample columns** (`C1_KDExp` … `L5_OEExp`), **all empty: 0 of 560 cells**. Rows: `L-Lactate` is row 3 (formula `C3H6O3`, `reliability` MSI:1); **no row is named pyruvate** (formula `C3H4O3` does not occur in `chemical_formula`).

## Reading, stated so that the three claims stay apart
1. **Lactate, identification:** present as an identified row. ADV-701's "lactate is held" is true in this sense.
2. **Lactate, per-sample experimental values:** **not carried by this table** (0 of 40 experimental columns populated, as for every other row, 2-hydroxyglutarate and citrate included). So "could not be read" **is true for the experimental values of the deposit's assignment table, for lactate as for the other 13 rows**; ADV-701's "lactate is held and readable" holds for the row, not for a quantitation. This is the narrower-quantitation case the brief allowed: it makes the proposal below a **clarification of scope**, not a correction of a false fact.
3. **Lactate, in the paper itself:** read. The Results lactate section and Figure 5A-C report fly lactate with and without amyloid (receipt `FTR-20261026-42909904-02`; the E04 card already carries "fly lactate rows"). The sentence in the ranking says "could not be read" without saying which source, so it contradicts E04.
4. **Pyruvate:** **absent from this table as deposited** (no row; formula absent). Not a finding that pyruvate is absent from the animals or untested: the paper's supplementary tables carry only the significant metabolites, so whether pyruvate was tested is not established by either source.

## Proposals
1. **`ranking_it8_p9_20261029/units.tsv`, unit `U14`** (line 15; `unit_caveats.tsv` and `ranking.json` are rebuilt from it by `ranking_it8.py run`): replace "lactate and pyruvate could not be read, so the lactate and PDH question stays open" with: "the paper itself reports fly lactate (Figure 5A-C); the held assignment table of the deposit lists L-lactate as an identified row but carries no per-sample values for the experimental samples and has no pyruvate row, and the supplementary tables carry only significant metabolites, so whether pyruvate was tested is not established; the lactate and PDH question stays open." (No number from the paper is added.)
2. **`cards/E04_ketogenic_lactate_axis.packet.json` (then card by the bridge), `search_record`:** replace "or the pyruvate rows of MTBLS12344 if released" with "or per-sample pyruvate values of MTBLS12344 (the held assignment table has no pyruvate row and carries no per-sample values for the experimental samples)".
3. **Own notes of `BATCH_20261219_001`, append-only qualifier** (the clause "L-lactate present" invites the reading ADV-701 first took): on `PAPER 567`, `LIT-0838` and `PMID42909904.json` `declared_reading_gap`, add "the table carries no per-sample values for the experimental samples (0 of 560 cells)". The E03 card sentence already says only "14 rows, MSI:1, no pyruvate row" and needs nothing.

## Not claimed
No biological statement about pyruvate or lactate in the animals; no use of the blank or pooled-QC values; no analysis of the 40 experimental columns (they are empty). The raw-spectra bundle of the deposit (about 7.5 GB) is not retrieved and may carry the per-sample values; that is a retrieval decision, not made here.

## Checked and not checked
Checked by the Orchestrator's own script on the held file: columns, row names, formulas, `reliability`, populated cells per row. Not checked by a blind reader; not re-checked against the other two copies (the first two are byte-identical by hash; the JSON copy has the same 14 rows by count).

## BATCH DISPOSITION — `BATCH_20261219_002` (2026-12-19, ACTOR_ID `orchestrator`, MANUAL, mandate IT59, starter: ADV-704 and the 2026-11-25 selection rule), append-only

**Status:** PROPAGATED (clarification of scope; all three proposals; one variant)

(1) The `U14` caveat sentence rewritten with the split. **Variant:** the candidate named `units.tsv`; that file is rebuilt by `ranking_it8.py run`, and the input is `unit_caveats.tsv` (read at its line 179), so the edit was made there and `units.tsv`, `ranking.json` and the views follow; the candidate's statement that `units.tsv` is the only plain-text source was wrong. (2) `E04` packet `search_record` reworded and the card rebuilt by the bridge. (3) Qualifier on `PAPER 567`, `LIT-0838` and the `PMID42909904.json` reading-gap note (0 of 560 cells). Re-derived blind from copies of the held table: 14 rows, 81 columns, 12 distinct metabolites, `reliability` MSI:1 only, no pyruvate row and no `C3H4O3`, 0 non-empty cells in the 40 experimental columns and in the three abundance columns, 252 in the 18 blank and pooled-QC columns. Ranking order unchanged; views in five languages and the shareable package regenerated.
