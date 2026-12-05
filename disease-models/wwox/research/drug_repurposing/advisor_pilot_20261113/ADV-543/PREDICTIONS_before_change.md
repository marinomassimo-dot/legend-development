# ADV-543 predictions (fixed before any build or edit; after reading the assignment and ADV-540_result.md)

Date 2026-12-05. Baseline: landed main a219a1502 (ADV-540 merged).

Two explanations for how the sentence reaches the page: (1) the method paragraph `<p class="ca-method">` is a literal string in `render()` of `framework/scripts/repurposing_compound_analyses.py`, so one string edit is the smallest change; (2) the paragraph is built from a table or template elsewhere (view/i18n), so the edit lives in that table.
Prediction (1). Counterexample that rejects it: the string "Groups reflect the individual dossier records" found in another generator file or a translation table.

Predicted observables:
- Rebuild of landed main: 242 cards; with the edit: 242 cards, 0 added, 0 removed, 0 changed card articles (byte-identical), only the method paragraph differs.
- The new section hash equals ADV-540's test-build value e5637cb14960b9074ee777e0efc27e0a223af7d13aae879118d3feecdf36fbce IF landed main's section equals ADV-540's landing (0bd121f5...8f1) and the sentence is inserted with the same wording and position. It would differ if (a) another landed line changed any card since, or (b) ADV-540's test build put the sentence in a different place or with different escaping (straight double quotes inside the sentence, HTML-escaped as &quot; or not).
- Regression test: fails on the generator before the edit (sentence absent), passes after; counts exactly one occurrence.
- Dose scan: 0 unreviewed (the sentence has no drug, amount or unit).
- Translation: the method paragraph is an English literal; prediction that it is not translated in any other language build (prints English), or translated through a table keyed by the English sentence. Counterexample: a translation table entry for "Groups reflect the individual dossier records".
Consequence fixed in advance: if a translation table for method sentences exists, add the entry; if there is none, say so and do not create one.
