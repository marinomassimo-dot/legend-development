# ADV-728 result (HE, 2026-12-19): the dose-withdrawal follower search, by surface, stem and paraphrase class

Read-only. Paths, counts and line numbers only; no third-party text, no amount. Files: `ADV-728_followers.tsv` (every file with a context hit: class, verdict, counts, lines), `ADV-728_scan.py` (the one-off measurement, not a tool; executable only because the release-surface test requires it) and `ADV-728_scan_output.tsv` (its raw output). Not medical advice.

## Answer first
* **One false statement of the source stands in four editable living records, and a fifth place persists it.** All say that no treated arm survives at the two Figure 2 doses. The held text says the higher of them was associated with "rescue of lethality", and **the paper's own persisted manifest has carried the correction** (`deepdive_manifests/PMID42422765.json` L593 and L608: the panel agrees with the text; the earlier "no treated arm survives" reading is withdrawn). Correction owed on its own footing, separate from the threshold wording.
* **Superseded, not false:** ten living records still assert the threshold shape or the old guardrail. **Hedged and correct:** the cards, the needs row, and all ten published view pages (they carry only the hedged sentence), so **the published surface is clean on this family.**
* **A stem list misses eight paraphrase classes** (section 4); two of them found records the word search did not.

## 1. Population and method
22,156 tracked text files scanned (595 skipped: binary or over 8 MB). Six families (shape, guardrail, outcome, floor, withdrawn numbers, localising language) plus a seventh the first pass lacked (a vector-dose number beside a rescue verdict, any value). A hit needs an Obeid dose-model context within 500 characters (a looser context returned 463 files, mostly other papers; kept as a lesson in the script header). **427 files have a hit; 342 are dated or history, 85 are living.** Of the 85, I read 21 by hand and applied a tighter filter to the other 64 (a dose-model sentence within 220 characters of the hit): 23 survive it, and reading them added one record (the manifest quote in section 2). Corrected-versus-asserted in the TSV is a **proxy** (a correction word within 260 characters); the verdicts are by reading, not by that column.

## 2. The statement that is false (verdict OPPOSITE_OF_TEXT)
| where | lines | kind | action form |
|---|---|---|---|
| `registries/claim_registry_current.md` (CLAIM 011 adjudication) | **L251** (L250 "strengthened, not established" rests on it) | editable | dated correction at the point, citing the manifest entries |
| `analysis/therapeutic_repair_candidates.md` | L257 | editable | dated line at the assertion |
| `analysis/therapeutic_translation_second_pass.md` | L542 (the threshold lines L584, L786, L851 are superseded) | editable | same |
| `analysis/therapeutic_canonical_repair_package.md` | L333 | editable | same |
| `deepdive_manifests/PMID42128308.json` (another paper's manifest) | L142 | **persisted**; feeds `pathograph_export.jsonl` L1843 | append a correcting entry; never edit; the derived line regenerates |
| `registries/fulltext_read_receipts.jsonl` | L77 | **append-only ledger**; a later event at L858 records the withdrawal for the scaffold | none, or an appended event |
Also false and already queued: the working-model notes at L103 and L148 saying the Figure 2 arms were followed "to P40 only" (batch 1 replaces both). **Already hedged:** `woree_rescue_reference_scaffold.md` carries a banner (L18-19) and a repair (L282-284). **A persisted quote of the withdrawn working-model sentence:** `deepdive_manifests/PMID42395553.json` L62 (append, do not edit). **Dated notes matched and not read:** `analysis/tx007_window_and_ceiling_20260921.md` L339, `cerebellum_layer_localisation_20260922.md` L61 and L63, `wwox_metabolism_reviews_audit_20260921.md` L296, `research/module_batch_selection_scientist-c_20261023.md` L128 (history; pointer only if reused).

## 3. Superseded but not false, and the line-level targets for the three registry points
**Superseded (shape or guardrail asserted):** working model L103, L148, L179 (mirror row), L251 (batch 1) and the floor copies L152 and L255; `mechanism_intervention_map.md` L195, L473, L474 (its L188, L208, L214, L219 are another sense: gene-dose threshold); `therapeutic_routing_and_endpoint_hardening.md` L122, L124, L830; `dismech_legend_evidence_crosswalk_v2.md` L563; `canonical_impact_and_negative_audit.md` L40; `discovery_ledger_current.md` L3512 (L222 generic, L1115 another sense); derived: `pathograph_export.jsonl` L12 and L2139 (from mirror row 011).
**The three registry points, all in `claim_registry_current.md` (line = the line holding the sentence; each is one long line, so the insertion point is the end of the named sentence):**
1. **L224, the flag's heading sentence** (ends before the first mention of the figure): one dated clause stating that two dose points cannot locate a threshold and where the adjudication sits.
2. **L231, the adjudication's "survival is a step, not a gradient" sentence**: same clause, since the narrowing follows it in the same block. Related in the same block: L250 (rests on L251) and **L251** (section 2).
3. **L271 (premise tag: "every dose statement ... concerns clearing a threshold") and L272 (extension: "fixes the FLOOR", "the minimum effective dose is known")**: pointer plus the premise-tag revival rule (CONTRIBUTING rule 3). Copies in the working model: L152 and L255.
**Status: L223** ("flagged for review"; ADV ruled the move to "in observation").

> **Dated correction 2026-12-19 (ADV-734, HE).** Of the 24 line targets of "Superseded but not false" in section 3, three assert something the held text of PMID 42422765 contradicts and move to false: the second_pass DOSAGE row (L584, now L586), canonical_impact L40 ("threshold real across four doses") and the first clause of working-model L148 ("below HD survival is not rescued at all"). All three were already corrected by ADV-729; the superseded group is 21 lines, and the 85-living count is unchanged. Detail: ADV-734_result.md.

## 4. Paraphrase classes a stem list misses (each with the evidence)
1. **Numbers without the stem:** "dead by about day ninety", "reaches zero", plateau percentages (family 5): hits in the working model, the crosswalk, three analysis notes, a scaffold, a dossier, learning documents.
2. **Verdict tokens in tables:** NO_RESCUE, NOT_RESCUED, `RESCUE` cells (the false statement lives here in three notes).
3. **A vector-dose number beside a verdict** (any value): found the three analysis notes by a route that does not use the word "threshold" at all.
4. **Notation variants of the dose:** `E10` and `E11` forms are used in 29 living files; the multiplication-sign regex misses them. **A second route to the false statement** (the other paper's manifest and its derived line) was reachable only through the `E` form.
5. **Other languages:** "SOGLIA" in mirror row 011, "localizzerebbe la soglia" in the revival trigger quoted at routing L830.
6. **Designs that presuppose the thing:** "an intermediate-dose arm would locate the threshold" (registry L256, mechanism map L474, routing L830, scaffold, dossier, learning): standing triggers whose wording assumes a threshold; the experiment stays informative.
7. **Safety-margin or index phrasing conditional on the shape:** routing L827 ("the threshold sits just under the high dose, the index is narrower"), discovery ledger L222 (generic).
8. **Derived copies as escaped strings:** pathograph, join and the ten view pages (JSON inside HTML); counted by file, they follow their sources.
The false-statement class also hides behind a **cross-paper phrase** ("against the same laboratory's earlier paper, which I read today, no treated arm survives ..."): reachable by the dose string, not by any word about the paper being corrected.

## 5. Limits
Hyphenated line breaks are not re-joined (line numbers stay true; a single-word stem rarely breaks). The correction/assertion column is a proxy. 64 living files were read only through the tight filter. The dated notes of section 2 were matched and not read. Not run: the gate, any regeneration. No record edited, nothing applied.
