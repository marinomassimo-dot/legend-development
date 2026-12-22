# ADV-803 · which figures of PMID 22634283 get a locator

IT Orchestrator, 2026-12-22. Landed in `deepdive_manifests/PMID22634283.json` as entries 14, 15 and 16. The receipt ledger and every current file are untouched.

## Decision per figure

| Raster | Content | Decision | Why |
|---|---|---|---|
| f1 | Domain cartoon of WWOX (WW1, WW2, SDR; 414 aa); WBP1 and WBP2 domain cartoons with PPXY motif sequences | **Left unnamed** | A schematic. It states constructs and peptide sequences and measures nothing; no open question of the campaign rests on it. |
| f2 | GST pulldown | Already named (entry 11) | |
| f3 | ITC isotherms | Already named (entry 10) | |
| f4 | Rendered 3D models of WW1_WT, WW2_WT, WW2_RW with WBP2_PY3 | **Left unnamed** | A model, not a measurement. Residue labels run R25 to W44 on WW1; nothing in the panels bears on P47T or on any open question. Entry 4's prose cites Figure 4 for the point that the bound conformations are modelled; that sentence has no locator of its own, and I did not add one. |
| f5 | Far-UV CD of isolated WW1 and WW2 with three variants each | **Named: entry 14** | Entry 12 describes panel 5a but its artifact is f7, so nothing pointed at this raster; panel 5b had no description anywhere. |
| f6 | DSC of isolated WW1 and WW2 with variants, with Tm bars and error bars | **Named: entry 15** | The only Tm values with error bars in the held figures; they decide whether sub-degree WW1 differences mean anything. Entry 12 describes panel 6a but not 6b, and points at f7. |
| f7 | CD (7a), DSC (7b) and binding enthalpy (7c) of the tandem against the isolated domains | **Named: entry 16, panels a and b** (7c stays in entry 12) | 7b is the only DSC trace of the wild-type tandem and is what ADV-798 read. |
| f8 | MD traces: RMSD, RMSF, distances | **Left unnamed** | A simulation, not a measurement; bears on nothing the campaign asks. |
| f9 | Alignment | Already named (entry 13) | |

On ADV's framing: f7 was already "named" at the artifact level (entry 12), so the mechanical count of 4 named and 5 unnamed hides that panels 7a and 7b had no locator. The unit that matters for the lookup is the panel, not the raster. Three entries now name six panels (5a, 5b, 6a, 6b, 7a, 7b). The three left unnamed are schematic or modelled, as HE ruled they may be.

## Depth, and the one forced choice

Figure depth only. The article body is not held (path absent, digest search negative), so no relation to the text was checked; every value is read off an axis at about ±0.5 and none is printed by the paper. Rasters f5, f6 and f7 re-hashed equal to the manifest SHA-256.

**`panel_text_relation`.** `growth_anchors.py` counts a manifest as "without a panel/text relation" on a single bare entry, so omitting the field raised `RATCHET_VIOLATION` (confirmed; reverted). No admitted value is true for a figure read today with the text unread: `panel_only` denies a text relation that may exist, and `unknown_legacy` is defined as "captured before this field existed". I used `unknown_legacy` and said in each entry that it is used in its other sense, relation not checked and owed a re-read (ADV-801). That is the enum defect its own comment names ("when no admitted value is true, the defect is the enum"). A value such as `text_not_consulted` would have made the entry true; adding it is Harness's decision, not mine.

## Checks run after the edit

`deepdive_manifest.py --pmid 22634283`: PASS, 0 gaps (structure only). `growth_anchors.py check`: PASS. `legend_lint.py`: WARN, no BLOCK. `fulltext_receipts.py verify`: OK, 4207 chained receipts. `candidate_tree_freshness.py`: FRESH.

## Paste line for RP-015

"ADV-803 (IT, 2026-12-22): PMID 22634283 manifest now has locators for Figures 5a-b, 6a-b and 7a-b (entries 14-16), figure depth, body not held, `panel_text_relation: unknown_legacy` used as 'not checked, owed a re-read from the body' because no admitted value is true. Left unnamed with reason: f1 (domain cartoon and peptide sequences), f4 (rendered models), f8 (MD traces). The mechanical 4/5 count hid that f7 was named for panel 7c only. Open: the enum has no value for 'figure read, text not consulted'; Methods and error-bar definition await ADV-801."

## Provenance correction, 2026-12-22 (IT, `BATCH_20261222_003`; the text above is left as written)

This note says the article body of PMID 22634283 is "not held". That was true of the undated filename `files/fulltext/PMID22634283_McDonald2012_PMC.html` only. The body is held as `files/fulltext/PMID22634283_McDonald2012_PMC_20261221.html` (269,318 B) and the efetch XML beside it, saved 2026-12-21 23:49Z. Every value and relation above was read from the figure rasters and stays at that depth; none was re-checked against the body. The Methods questions (error-bar definition, scan conditions, a printed tandem Tm, the authors' reading of the asymmetric peak) remain unanswered and are not answered here.
