# ADV-489 predictions (written before any card text was displayed)

Date: 2026-12-05. Build: Pages package from landed main f01323991 (local, built with
`repurposing_view.py package --pages-out`). Dose scan on the build: 0 unreviewed dosing hits;
card count 241 (both printed by the tools, no card text seen).

What I had seen before writing this file (disclosed): the assignment text; the roadmap Standing
method bullets; commit subjects only (ADV-477: "no number fails; 17 REPAIR items, 2 hard errors";
ADV-475: "five qualifier repairs on the perampanel card"; ADV-476: "section hash e1cfb92d, re-scan zero").
No card text, no register row, no reviewed_delta note, no earlier blind record.

Scope: seven cards: baricitinib, creatine, radiprodil, amlexanox, BTX-A51 (five blind-unread or
repaired cards) and ov329, calcitriol (dosing sentence removed by ADV-476).

Two explanations for what the repairs did to the repaired cards (baricitinib, creatine, radiprodil):
- E1: the repairs removed the original over-reads and the cards are now clean.
- E2: repairs added qualifiers that created new faults (long limit stacks that clip, undefined
  terms, a qualifier that contradicts the claim it qualifies, a limit that now says more than the source).
Predicted observable: under E1, at most readability items; under E2, at least one REPAIR item that
is a new sentence rather than a leftover. Counterexample for E1: a repaired sentence that still reads
as availability or efficacy. Counterexample for E2: every repaired sentence matches the source.

Predictions (numbers):
1. Cards with at least one REPAIR item among the seven: 5 of 7 (never-read amlexanox and BTX-A51 at
   least one each; at least two of the three repaired cards; ov329/calcitriol most likely clean on
   the sentence but one may leave a dangling pointer).
2. Any number that fails against its primary record: at least one across the seven cards (p ~ 0.6);
   if one fails, most likely a ratio or a count from a table rather than a prose number.
3. Hard error (a statement that reads as efficacy, availability or recommendation): 1 card at most.
4. Changed-card list vs build before ADV-475: perampanel, ganaxolone, tideglusib, lithium, baricitinib,
   creatine, radiprodil, ov329, calcitriol, plus amlexanox and BTX-A51 only if they were created after
   that base (they were created by ADV-464, which I believe is earlier, so predicted absent from the list).
5. Card count 241, unchanged from the base.
