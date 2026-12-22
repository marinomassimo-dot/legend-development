# CC-20261222-IT-BODY-PROVENANCE-01 — "article body of PMID 22634283 not held" corrected to "held as a dated copy, not consulted"

**Class:** MINOR, provenance wording only. No value, locator, relation or evidence depth changes.

**Origin.** ADV, 2026-12-22 (after ADV-810): the body of PMID 22634283 is held as `files/fulltext/PMID22634283_McDonald2012_PMC_20261221.html` (269,318 B) and the efetch XML, saved 2026-12-21 23:49Z. The Orchestrator's statements "body not held" (ADV-798, ADV-803, the ADV-800 notes, `CORPUS P346`, the manifest entries 14 to 16, the DL-BIO-011 addendum) were true of the undated filename only. Verified by `ls` of the two files; their content was not read by this correction.

**Edit.** `CORPUS P346` Evidence-depth line: "figure depth, article body not held" becomes "figure depth; the article body is held only as a dated copy … and was not consulted by those locators" (one record-scoped `replace-within`). Manifest entries 14, 15 and 16: the CAVEAT wording, same content. A dated provenance sentence appended to the ADV-800 note in three analysis files, to the `DL-MECH-017` correction line and to the DL-BIO-011 addendum in `discovery_ledger_current.md`, and a dated section in `ADV-798_result.md` and `ADV-803_result.md`. The attribution of the 400–500 µM phosphate conditions to ADV-805 is kept as an attribution and said not to have been re-read.

---

## BATCH DISPOSITION — `BATCH_20261222_003` (2026-12-22, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only

**Status:** PROPAGATED. One record-scoped `replace-within` on `CORPUS P346` through `batch_commit.py propagate --apply`; the rest are dated appended sentences or a wording edit in a non-current file.
