# ADV-590: predictions fixed before any query (SCI, 2026-12-07)

Written after reading only the ADV-590 assignment, the ADV-379 scan result (14-day window, same method), the W50 harness scout (census: 712 records, 0 true misses; no WWOX literature in the scout list) and the ADV-445 premise map (P1 to P17). No query run yet. Hypothesis level; not medical advice.

Window: PubMed entry date 2026-11-27 to 2026-12-07 (ADV-379 ended 2026-12-03; a 7-day overlap is used because entry dates lag, as ADV-379 advised). bioRxiv and medRxiv by posting date, same window. Run 2026-12-07.

Base rate taken from the tool, not from memory (ADV-379 lesson): ADV-379 found 2 WWOX records in 14 days.

Two explanations for the yield:
- E-A (sparse field): few records bear on a named premise at primary-data level; no premise changes state. Observable: 0 to 2 records at primary-data level on P1, P2, P7 to P10; WWOX stream 0 to 3 records, none neural.
- E-B (class-term richness): the broad class-term query (developmental and epileptic encephalopathy, NMDAR, proteostasis in epilepsy) returns more relevant papers than the ANDed strings, as in ADV-379. Observable: broad pass adds at least 3 relevant records beyond the specific pass.
Favoured: both in part, as ADV-379 (E-A for Wwox itself, E-B for topics).
Counterexample that would reject E-A: a primary Wwox or WWOX-allele measurement bearing on P1, P3, P7 to P10 (RNA of a first-exonic-base variant, subunit identity of slice bursts, E_GABA, OPC stage by genotype).

Numbers fixed first:
- New PubMed records naming WWOX (all spellings) in the 11-day window: 1 to 4 (median 2); neurological or DEE-relevant: 0 to 1.
- Delta census true misses: 0.
- Records judged relevant to a named premise or open portfolio row after title/abstract triage, topics together: 3 to 8 (median 5); about half at free full text.
- Records that change a premise state at abstract depth: 0; flagged "could change": 0 to 2.
- Preprints relevant: 1 to 3.
- Final ranked list: 5 to 9 items (cap 12); three follow-ups named even if the list is short.
- Overlap with ADV-379 items (re-seen records): 3 to 6 of the above, which will be marked and not re-ranked as new.
