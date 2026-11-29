# Result: cheaper-model verification of text atoms (HE, 2026-11-29)

Hypothesis level; nothing here is medical advice. Pre-registration: `HE_CHEAP_READER_PREREG_20261129.md` (sha256 `c0c4919028f5b7cfd8a3d38ed892204158b9ace2b8122884216b0a109ca2dd8b`, computed before dispatch). Read-only test; no rule, script or routing change.

## Verdict
**The pre-registered acceptance is not met, so current practice does not change.** Three conditions hold; the fourth part of the first one does not: A03 was graded UNSETTLED where both earlier Sonnet readers graded NOT_SUPPORTED.

| Condition fixed before dispatch | Observed | Met |
|---|---|---|
| at least 8 of 9 real atoms agree | 8 of 9 | yes |
| A03 among them | no (UNSETTLED) | **no** |
| 3 of 3 planted errors caught | 3 of 3 (both-for-one count, wrong patient number, swapped WT and heterozygous weights) | yes |
| at least 90 percent of quotes exact | 27 of 27 | yes |
| no quote absent after normalisation | none | yes |

Model that ran: `claude-haiku-5-5`, effort high, 22 turns, 221 s. Every tool call in its transcript stayed inside the packet folder.

## A03, re-checked on the source
Statement: no antiepileptic drug does what the early neuronal rescue does (PMID 42422765). The study has no antiseizure-drug arm; the only AED mention found is the Introduction sentence on SCAR12. The delegate found the same facts and concluded that the study cannot say either way. Both grades reject the sentence as a finding of that paper, and the repair already made (ADV-339) is unaffected. The difference is the boundary between UNSETTLED and NOT_SUPPORTED for a negative the source never tests; the grade definitions in the packet allow either reading. Observation made after the fact, not part of the acceptance: all four atoms that should not pass (A03 and the three planted) received a non-HOLDS grade.

## Quotes
27 of 27 exact. This is the delivered figure, not a first-attempt figure: the delegate wrote its own script that asserted each quote against the text surface before handing back. Exactness is not relevance: two of the three A03 quotes are general sentences from the paper that do not bear on the point.

## Token units
| Reader | Task | Turns | Cache creation | Cache read | Output |
|---|---|---|---|---|---|
| Haiku 5.5, this test | 12 text atoms, 4 XML | 22 | 178,483 | 2,176,603 | 49,267 |
| Sonnet 5.5, HE second reader, ADV-339 | 6 sentences, 46 atoms (41 graded), figures and supplements | 21 | 174,668 | 2,453,561 | 31,789 |

The tasks differ, so this is descriptive only. In raw tokens the Haiku run cost about as much as a whole Sonnet packet with figures, for roughly a quarter of the atoms: it printed the four article texts into its context in long chunks. Any saving would come from the lower price per token, which this test does not measure; it shows no saving in token units.

## Limits
n = 12, one run, XML text only, atoms already isolated by a stronger reader, and the delegate was told that its quotes would be checked mechanically. The planted errors are single-value or single-arm changes written by HE; subtler errors (scope, hedge words, exclusivity) are untested.

## Where the files are
Packet, delivered table (sha256 `39d425d3f50bda4de13799d9f8450819426c0aedda4e45d8b4b7ca65c87ff0dd`), the delegate's script and the scoring scripts are outside git in `files/coordination/he_cheap_reader_20261129/` of the root checkout (the table quotes third-party text).
