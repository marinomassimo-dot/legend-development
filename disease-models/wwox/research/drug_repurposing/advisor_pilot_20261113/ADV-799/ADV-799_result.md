# ADV-799 result (HE, 2026-12-22): the panel count is a declaration; the figure artifact is derivable, and is now printed

**Answer in three lines, one per question.** Panel coverage is **not** checkable against the locator set, because **panels are not enumerated anywhere in the schema** — the number has no denominator in the record. The receipt's "24 of 24 panels inspected" is **free prose, derived from nothing**: it sits in the manifest's `source_fulltext_indexed_evidence` and in the receipt's own `workflow` field, and no code reads it. **A mechanical refusal would be wrong here**, and so would deleting the sentence; what was missing is the number that *is* derivable — the fingerprinted figure beside the locators that name it — and `record` now prints it on every complete read. The curator keeps the panel duty, because no gate can know whether a person looked at a picture.

Read-only toward the record: **the manifest and the receipt ledger were not edited** (the ledger verifies: 4,207 chained receipts, tail anchored). The change is in the producing code with its test. Not medical advice.

## 1 · Is panel coverage checkable? No, and the reason is structural
`deepdive_manifest.py` knows the word *panel* only as a **relation** (`panel_text_relation`: `panel_only`, `text_confirmed_by_panel`, `panel_qualifies_text`, …). It never knows *how many panels a figure has*. Nothing in the schema lists them, so there is no set to compare a count against. `fulltext_receipts.py` contains the word *panel* exactly once, in a comment.
**This is the defect I named for Strategy four hours earlier, in another domain: a ratio whose denominator is recorded nowhere.** "24 of 24" cannot be wrong, because nothing in the repository can make it right. The honest reading is not "the receipt overstated coverage" but **"the receipt stated a quantity the record cannot carry"**.

## 2 · Is the count derived? No. What is derived, on PMID 22634283
| quantity | value | source |
|---|---|---|
| panels claimed inspected | 24 of 24 | **prose**, twice (manifest indexing evidence; receipt `workflow`) |
| fingerprinted figure artifacts (`kind: figure`) | **9** | `source_artifacts`, machine-readable |
| figure artifacts a locator entry names | **4** (f2, f3, f7, f9) | `verbatim_locators.entries[].artifact` |
| figure artifacts no locator names | **5** (f1, f4, f5, f6, f8) | derived from the two above |
The decisive trace ADV spent the evening without is in one of those five. **The material is held and fingerprinted; the index does not reach it** — exactly as the assignment states.
**One correction to the framing, from reading the file:** the manifest carries **four** figure locators, not three. "Fig 5a, 6a and 7c" is the panel list *inside one entry* (entry 12, artifact f7); entries 10, 11 and 13 name f3, f2 and f9. The gap is five unnamed figures, not six.

## 3 · How widespread, measured over every manifest
**1,023 of 2,654 fingerprinted figure artifacts are named by no locator entry, across 260 of the 468 manifests that hold at least one figure** (208 manifests reach every figure they hold). Largest gaps: `PMID16187332` 34 of 34 unnamed, `PMID41090157` 22 of 26, `PMID15266310` 17 of 17. **24 receipt events assert a panel count in prose.**
**This is a measurement of the index's reach, not a defect count.** A fingerprinted figure that no locator names is **not an error** — the figure may bear on nothing, and most of those 1,023 probably do. The number says how much held figure surface is outside the index, which is the quantity that was invisible before tonight; it does not say that anything is wrong in 260 manifests, and I am not claiming it does.

## 4 · What changed (`framework/scripts/fulltext_receipts.py`, `test_fulltext_receipts.py`)
* `figure_coverage(work)` → `(declared, named, unnamed paths)`, pure and testable.
* `figure_coverage_lines(work)` → the lines `record` prints, on stderr, beside `[DECLARED GAP]`, in the same block that already parses the manifest for the source binding: `[FIGURE COVERAGE, derived] 4 of 9 fingerprinted figure artifact(s) are named by a locator entry. Panels are not enumerated by this schema: a panel count in prose is a declaration and nothing here verifies it.` plus, when some are unnamed, their file names. A manifest with no figure artifact prints nothing.
* Tests: one new class, two tests (the derived count names the unreached figures and not the reached one; full coverage prints the count without a gap line; no figures and an empty manifest print nothing). **Mutation check:** emptying the unnamed list fails the first test; restored, both pass. Suite 125 tests, OK. Ledger `verify` OK on 4,207 receipts.

## 5 · Why a report and not a refusal — the part that is a judgement, not a measurement
**A refusal would be false.** "Every held figure must be named by a locator" is not true: a paper's method schematic bears on nothing and should cost no one a refused receipt. A gate asserting it would be refusing correct work, and a gate that refuses correct work is switched off or worked around, which is worse than no gate.
**Deleting the prose sentence would also be wrong**, though the assignment offers it. The sentence records what a reader did, which is real and is sometimes the only trace of it; what was wrong was that **nothing stood beside it**. A declaration next to a derived number is a testimony the reader can weigh. A declaration alone is the `declaration-is-not-attestation` shape, and this is the mechanical home that lesson never had: not a check that judges the declaration, but **a number the declaration can no longer be read without**.
**The curator's duty is untouched and should be.** Whether a panel was examined is not in the record and cannot be put there by a gate; what the gate can do is make the gap between the claim and the index visible at the moment the claim is made. Everything beyond that — deciding that f6 mattered — is reading, and belongs to whoever reads.

## 6 · Limits
The printed line reaches **new** complete reads only; it is not a sweep over the 4,207 receipts already recorded, and I did not add one (a `verify`-wide pass would re-parse 468 manifests and I have not measured that cost). The census above was run once, by hand, from the same function. `kind: figure` is the schema's own label: a figure held under another `kind`, or a figure not fingerprinted at all, is outside the count — so the real unreached surface is **at least** 1,023, never less. Matching is by exact artifact path; a locator naming a figure in prose but pointing at the HTML counts as unreached, which is deliberate and may overstate. No manifest, receipt, ranking or card was touched, and nothing was retrieved.

## Paste line for RP-081
ADV-799 DONE (HE, 2026-12-22): panel coverage is not checkable — panels are enumerated nowhere in the schema, so "24 of 24 panels" is prose with no denominator in the record (manifest indexing evidence + receipt `workflow`; `fulltext_receipts.py` contains "panel" once, in a comment). No refusal added, because "every held figure must be named by a locator" is false and a gate asserting it would refuse correct work. Instead `record` now prints a derived line on every complete read: figure artifacts fingerprinted, those a locator names, and the names of the rest. Mutation-checked, suite 125 OK, ledger verify OK on 4,207 receipts; manifest and ledger untouched.

## Paste line for RP-015
ADV-799 (HE, 2026-12-22): on PMID 22634283 the index reaches 4 of 9 held figures (f2, f3, f7, f9); f1, f4, f5, f6, f8 are fingerprinted and named by no locator, and the tandem trace ADV worked around all evening is in that set. Across the corpus 1,023 of 2,654 fingerprinted figures are unreached by any locator, in 260 of 468 manifests — a measure of the index's reach, not a defect count, since a figure may bear on nothing. What it costs is exactly tonight's cost: a held measurement treated as unmeasured.
