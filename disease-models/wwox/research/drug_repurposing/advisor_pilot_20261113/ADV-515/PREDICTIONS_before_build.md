# ADV-515 predictions, fixed before any build or card-level measurement

Written 2026-12-05. State of knowledge when written: I have read `render_card` in `framework/scripts/repurposing_compound_analyses.py` (not yet its tests or the history of the branch, and not yet built anything).

What the code shows: `summary = card["result"] if card.get("why") or reopen else ""`, and the visible boxes take `rationale` (text before the "Reopen for/when/if" sentence) for "What the analysis found" and, for the third box, `next_step` (the first sentence after the Reopen marker, when the card has no comparison-table `next_step`). The collapsed block prints the whole `result` paragraph.

Two explanations
- A (intended collapsed full-text copy): the author wanted a collapsed block with the whole register paragraph for readers who want the unabridged text, accepting overlap with the visible boxes. Predicted observable: the commit that introduced the branch or its test names a "full paragraph" / "full text" in the detail block; the 99 detail blocks all contain the visible rationale text verbatim plus the remaining sentences.
- B (defect): the line was written for cards with a comparison row (`why`), where the checkpoint paragraph is a different text from the visible boxes, and the `or reopen` clause was added without noticing that for cards without `why` the visible boxes already show the same sentences. Predicted observable: the history shows `or reopen` added later or without a test for the no-`why` case; no test asserts the detail contents for a reopen-only card.

Predictions on the 99
- Pure duplicates (every sentence of the detail paragraph is present in the visible boxes of the same card): few, about 10 to 25, those whose paragraph is one rationale plus one Reopen sentence.
- Partly different (the detail repeats the rationale and the first Reopen sentence, and adds one or more later sentences): the majority, about 70 to 85.
- Text NOT present elsewhere on the card: none expected as a whole paragraph, but the later Reopen sentences are expected to be the not-present part in the partly different group.
- Consequence: removing the whole paragraph would lose sentences on the partly different cards, so a plain "remove the duplicate" is predicted NOT to be sentence-safe; at most a sentence-level removal (print only the sentences not already visible) is safe, and that is a larger change than "smallest".
- Intended design: more likely A (a collapsed copy) than B, because the code names the paragraph `summary` and pairs it with the "Evidence and scientific detail" label.

Counterexample that rejects my reading: for most of the 99, a detail paragraph identical in every sentence to the visible boxes (then B and a full removal would be safe), or any of the 99 whose visible boxes already contain the later sentences.
