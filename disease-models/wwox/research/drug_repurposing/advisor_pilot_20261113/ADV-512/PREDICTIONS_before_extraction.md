# ADV-512 predictions, written before the three cards were extracted or read (2026-12-05)

State of knowledge at this moment: I had read the assignment text (ADV-512.md), which names the
three repaired lead sentences, the lactate result, the narrowed 2026-10-26 negative, the
"higher nominal level" wording, the "sponsor slide, unverified" label and the two dossiers that
print drug-level unit tokens. I had NOT opened ADV-505_result.md, ADV-509_result.md, any
reviewed_delta, any register row or any source. I had run the build and the two scripts only
(build commit 8c8668468; section 22b15400..., 242 cards; only fingolimod, relutrigine,
stiripentol differ from the build of 8aa9574a2; dose_scan: 0 unreviewed hits).

Predictions (fixed before reading):
1. Cards still carrying at least one REPAIR item: 2 of 3 (relutrigine, because ADV-509 itself
   said R-5 was not settled; fingolimod, because F-1 was only partly settled). Stiripentol
   expected clean or with a minor wording item only.
2. Numbers failing against the primary record: 0 to 1; the most likely failure is a number whose
   panel/unit label (cells vs. animals, mV vs. fold) is missing rather than a wrong value.
3. At least one linked dossier printing drug-level unit tokens will be reachable from a card by
   a repository blob URL (the assignment says so for two of them): classification, not judgement.
4. Two competing readings of the result "the repairs were enough": (a) the repairs removed the
   over-reads, so a visitor now gets limit-first sentences; (b) the repairs fixed the lead
   sentence but the body still carries a stronger statement lower down. Observable that
   separates them: any sentence after the lead that restates the claim without the limit.
   Counterexample to (a): a body sentence stating a result with no species/cell-type label.
