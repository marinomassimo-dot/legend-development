# COMMIT CANDIDATE — CC-20261207-ORCHESTRATOR-EN-TRANSLATION-HEADINGS-01

**Actor:** `orchestrator` (IT) · **Date:** 2026-12-07 · **target_wm_version:** `WM_v7.29` (unchanged) · **Change class:** MINOR (translation only: headings and the links that name them; no status, grade, belief, premise or WM block changed; no meaning changed). Hypothesis level; nothing here is medical advice.
**Origin:** operator order of 2026-12-06 relayed by ADV: the whole repository in English; ADV decision of 2026-12-07 for the dedicated headings batch: old-to-new map first, then every link that names a translated heading in the same batch, then the link-target test.

## What changed

1. **Heading map.** 371 headings of the five state files still carried Italian words (discovery ledger 198, full-text queue 148, therapeutic ledger 24, paper registry 1); 364 were translated by a delegate (sonnet, medium) and checked by the script: same level, same record id, same numbers (decimal commas written as points), same backtick spans, same number of wikilinks. The map (old line, new line) is kept in `english_translation_20261206/HEADING_MAP_20261207.json`.
2. **Heading lines.** 364 heading lines replaced in place in the five files; no other line of those files changed except the link updates of point 3. The sequence of heading levels and record ids is identical before and after in every file.
3. **Links.** The 250 occurrences of `#<old heading>` (full-heading anchors, the normal form of `wikilink_schema.md` section 1.2.1, with the `|ID` display alias kept) in 9 living files were rewritten to the new heading: discovery ledger (166), therapeutic ledger (35), `mechanism_intervention_map.md` (25), full-text queue (6), paper registry (2), and one occurrence each in `canonical_impact_and_negative_audit.md`, `md_q230p_protocol.md`, `therapeutic_repair_candidates.md`, `therapeutic_strategies_current.md`. The schema defines no old-slug alias, so none was added; the display alias `|ID` is what keeps links short.
4. **Not touched on purpose.** Frozen artefacts that quote old anchors: the three `adv302_consumer_first_sci_20261128` blind-packet files, the commit candidates `CC-20261003W5-B-REGISTRY-01` and `CC-20261004W12-C-SDR-ABUNDANCE-01`, and `lead_staging/scientist-a/lead_wwox_oe_glycolytic_transcripts.json`. `scripts/test_link_targets.py` resolves wikilinks by record id and treats the text after the id as a label, so those references still resolve.

## Checks

`scripts/test_link_targets.py` 5 tests OK; `legend_lint` unchanged (WARN, the standing informative note); see the batch disposition below for the rest.

## BATCH DISPOSITION — `BATCH_20261206_013` (2026-12-07, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only
**Status:** PROPAGATED (364 heading lines in five state files and 250 link anchors in nine files, exact-once). MINOR. No PAPER record added, so no growth-anchor delta.

```yaml
batch_20261206_013_scope: "No version bump, WM_v7.29 preserved, MANUAL trigger, ACTOR_ID orchestrator, mandate IT59 (IT successor 47, English translation of the repository, operator order 2026-12-06 relayed by ADV, headings batch). Old-to-new map of 364 headings (discovery ledger, full-text queue, therapeutic ledger, paper registry), record ids, levels, numbers and code spans identical; 250 link anchors updated in nine living files in the same batch; frozen blind packets, propagated commit candidates and a lead-staging file not touched; link-target test OK. MINOR, no status or grade changed; no PAPER record added."
batch_20261206_013_candidates: "CC-20261207-ORCHESTRATOR-EN-TRANSLATION-HEADINGS-01 (propagated)"
```
