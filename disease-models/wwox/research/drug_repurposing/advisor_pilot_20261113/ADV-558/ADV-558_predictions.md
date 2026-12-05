# ADV-558 — predictions fixed before any card, source or live page was opened

Window: SCI, 2026-12-05, own worktree `sci-adv558`. Written before the build, before the live fetch and before any of the 12 cards was read as rendered.

Disclosure of a breach of blindness, made before the predictions: while looking for the format of earlier results I read the head and section 3 of `ADV-555_result.md` and the head of `ADV-545_result.md`. So for carisbamate, felbamate and fenfluramine I know the three replaced phrases (not the verdicts of ADV-554/556). For lamotrigine and the eight Decision-box cards I read nothing of the delivery results, and I will not open the ADV-554/556 results before the audit is written.

## Two explanations for a fault that a repair introduces

- E1, referent drift: the new clause points at something the card no longer names (a "the curve", "the workbook", "both levels" with no antecedent) because the sentence around it was edited by a different round.
- E2, label drift: the Decision box was generated from a register line or label that is older than the card's own found box (clemastine named by the brief), so box and body disagree.

## Predicted observables (probability that a fault of that kind exists)

1. Carisbamate: the sentence printed twice (once in the "What would move it forward" line, once in the paragraph) reads as a duplicate or as two different claims; "excitatory and inhibitory" is a wording fault only if the source does not support both. P(wording fault found) 0.35.
2. Felbamate: "assumed availability curve" is understood by a cold reader, but the numbers in brackets (midpoint, slope) have no stated owner; a reader cannot tell whether they are assumed by the authors or by LEGEND. P(display or wording fault) 0.4.
3. Fenfluramine: the figshare identifier clause is correct as an identifier but unverifiable by the reader (page 403); "recomputed" asserts an act the reader cannot check. P(source-level fault) 0.15, P(wording) 0.3.
4. Lamotrigine abstract-depth sentence (PMID 16498613): says what the abstract says; risk is over-reading the abstract. P(fault) 0.3.
5. Eight Decision-box cards: at least one box contradicts the card's own found box or its register label. P(at least one of eight) 0.6; clemastine is the most likely, P 0.5 for that card alone.
6. Overall: at least 2 of the 12 cards carry a fault that is a KIND A wording repair; at most 1 carries a source-level fault. P 0.6.

## Counterexamples sought

- For E1: a card where the clause's antecedent is present in the same paragraph (the clause then stands).
- For E2: a Decision box that quotes the register phrase and a body that is consistent with it (then no fault although the phrase is old).

## Comparator defined before comparing

- Live page vs build: sha256 of the section `id="compound-analyses"` from the live page and from `repurposing_view.py package --pages-out` on this worktree (main 32881245d).
- Decision box vs card: the box's verdict word, next action and reopen clause against the card's own found box and against the register row label of the same compound.
