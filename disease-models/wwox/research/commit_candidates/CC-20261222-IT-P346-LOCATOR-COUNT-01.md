# CC-20261222-IT-P346-LOCATOR-COUNT-01 — the locator count of the PMID 22634283 manifest, 14 to 17

**Class:** MINOR, count repair, text-only. No claim, no figure and no evidence depth changes.

**Origin.** ADV-803 (landed `3aa0a059f`) added three figure locators to
`deepdive_manifests/PMID22634283.json` (entries 14, 15, 16), so the manifest holds 17 locators. The registry
record `CORPUS P346` still said "14 locators". `test_locator_count_crosscheck.py` caught it after the push
(release gate #4657, red): "PMID 22634283 line 5144 (14 vs 17)". The repair of a registry count is a
BATCH_COMMIT act, so it was left out of the manifest landing and is made here.

**Edit.** `CORPUS P346`, line "Evidence depth": `(14 locators, schema v2, strict PASS, 0 gaps)` becomes
`(17 locators, schema v2, strict PASS, 0 gaps; 3 figure locators added 2026-12-22, ADV-803, figure depth, body not held)`.
The receipt `FTR-20260811-22634283-02` and the depth `complete_fulltext_read` are not touched.

---

## BATCH DISPOSITION — `BATCH_20261222_001` (2026-12-22, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only

**Status:** PROPAGATED. One record-scoped `replace-within` on `CORPUS P346` of `paper_registry_current.md`
through `batch_commit.py propagate --apply`; `test_locator_count_crosscheck.py` passes (26 tests) after it.
