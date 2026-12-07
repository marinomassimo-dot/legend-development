# Pre-registration: does CLAIM 028 have identified support? (IT, 2026-12-07)

ADV approved the row on 2026-12-07 after the RP-050 negative. Hypothesis level; not medical advice.

**Question.** `CLAIM 028` states that WWOX output is partner- and context-dependent and that expression level alone does not imply a uniform functional benefit. Its stated support is a "multi-paper convergence" of four corpus numbers, three of which have `Identifier: PENDING`. Do held, identified records carry that statement on their own?

**Not repeated.** The identification of `P207`, `P214` and `P218` (RP-050: not identifiable from held files). No placeholder is guessed or matched by topic.

**Seen before this rule was fixed** (not blind): the `CLAIM 028` block as printed by a head cut; title, type and source of `CLAIM 034`; row 7 of `analysis/blunt_instrument_claim_audit_20260920.md`; one fragment of the CTIP2 evidence boundary; item 4 of the ADV-356 result (p73 Tyr33, 2004 against 2020).

## Pool (mechanical, closed before reading)

Every record with a PMID or DOI that is named in: (i) the `CLAIM 028` block; (ii) every claim block that links to `CLAIM 028`; (iii) the `CLAIM 034` block; (iv) the CTIP2 evidence boundary of the claim that carries it; (v) the comparators that the record of `PAPER 383` names. The pool is registry-linked, not a literature search: a shortfall speaks about the held, linked set only.

## Counting rule

A source is a PASSING INSTANCE only if all of R1 to R3 hold.

- **R1, identified and read.** PMID or DOI, and a read in the full-text ledger at complete or partial depth. Abstract-only sources are listed separately and never counted.
- **R2, manipulated.** The WWOX level, a WWOX variant or domain, or a named partner is changed by experiment. A correlation does not count.
- **R3, one of two contrasts, shown inside one source.**
  - PARTNER: the same WWOX manipulation changes its outcome (sign reversal or loss of effect) when a named partner is removed, added or mutated.
  - CONTEXT: the same manipulation and the same readout give opposite signs, or an effect in one setting and a tested non-effect in another (cell type, state, stimulus or dose).
- **R4, independence.** Instances that share a senior or corresponding author count once.

A cross-source contrast (same readout, same direction of manipulation, opposite sign, independent laboratories) counts as one instance only if both sources pass R1 and R2 and the readouts are the same quantity.

## Decision, fixed now

- **3 or more independent passing instances:** propose replacing the placeholder support with the named sources.
- **Fewer than 3:** propose removing the "multi-paper convergence" wording; the claim stays a flagged method caution. This is the refuting outcome and is reported as such.

Reported beside the count, outside the threshold: how many passing instances are in neural cells or tissue.

## Reader

One blind delegate (sonnet, medium effort) receives the pool and R1 to R3, without the claim, the threshold or the expected answer, and returns one row per source. IT assigns R4 and the decision.
