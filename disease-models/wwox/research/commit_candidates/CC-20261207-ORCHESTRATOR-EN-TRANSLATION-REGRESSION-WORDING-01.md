# COMMIT CANDIDATE — CC-20261207-ORCHESTRATOR-EN-TRANSLATION-REGRESSION-WORDING-01

**Actor:** `orchestrator` (IT) · **Date:** 2026-12-07 · **target_wm_version:** `WM_v7.29` (unchanged) · **Change class:** MINOR (wording only). Hypothesis level; nothing here is medical advice.
**Origin:** release regression run on the translation branch: `test_public_prose_quality`, `test_scientific_consistency`, `test_locator_count_crosscheck` red.

## What changed

1. `CLAIM` registry, one sentence on reclassifying a splice-site VUS: same content, different word order.
2. Paper registry, two lines saying one group holds the experimental pieces for the two alleles: same content, different words.
3. Discovery ledger, polyubiquitination row of the P252A table: the translated parenthesis read as a general rule, which `test_scientific_consistency` guards against. It now says the K63 remark is an analogy from HIF1α via STUB1 and not a general CMA signal. This adds an explicit bound that the Italian "cfr." implied; no source was re-read for it.
4. Paper registry, one Evidence depth line (written on this branch by `BATCH_20261206_003`): the locator count now sits next to its manifest path, so the cross-check can verify it.
5. `scripts/test_scientific_consistency.py`: two anchors now name the English text of the same two corrections.

## BATCH DISPOSITION — `BATCH_20261206_018` (2026-12-07, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only

**Status:** PROPAGATED. MINOR. No PAPER record added, so no growth-anchor delta.

```yaml
batch_20261206_018_scope: "No version bump, WM_v7.29 preserved, MANUAL trigger, ACTOR_ID orchestrator, mandate IT59 (IT successor 48, English translation). Wording fixes asked by the release regressions: one claim line and two paper lines reworded away from forbidden rewrite phrasings, one discovery table cell states the K63 remark as an analogy, one locator count moved next to its manifest path. MINOR, no status or grade changed; no PAPER record added."
batch_20261206_018_candidates: "CC-20261207-ORCHESTRATOR-EN-TRANSLATION-REGRESSION-WORDING-01 (propagated)"
```
