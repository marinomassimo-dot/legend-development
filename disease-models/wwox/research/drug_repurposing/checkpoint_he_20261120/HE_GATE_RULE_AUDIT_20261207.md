# Audit of the other word-list rules of the release gate (HE, 2026-12-07, asked by ADV)

Two defect classes were looked for, with synthetic sentences only: a match without word boundaries that can hide something, and a vocabulary that reads one form of a word and not its plural, its variant or its Italian form. A probe is a miss when the rule's finding does not appear. Words are not listed here, so that this note does not trip the rules.

| rule | missed, English | missed, Italian |
|---|---|---|
| words naming a person, plurals | 7 of 7 | 6 of 6 |
| words naming a person, other forms | not probed | 3 of 4 |
| clinical terms | 7 of 7 | 8 of 8 |
| geography | 1 of 3 | 4 of 5 |
| parental words beside a variant | 2 of 5 | 6 of 8 |
| the two parental sides paired | 0 of 1 | 2 of 2 |
| words linking two variants | 6 of 6 | 5 of 5 |
| report identifier with a separator | 1 of 3 | 2 of 3 |
| README privacy contradiction, markers | 4 of 5 | 2 of 4 |
| README privacy contradiction, claim phrases | 2 of 4 | 2 of 2 |
| README sponsorship | 3 of 4 | 2 of 2 |
| README capability overclaim | 1 of 2 | 1 of 1 |
| unresolved-provenance placeholders | 3 of 6 | 3 of 3 |

- **Not applicable:** links and wikilinks, e-mail addresses, keys and tokens, machine paths, digest-listed identifiers, variant notations, the provenance field, the clean-clone check.
- **Boundary class:** no other suppressing clause was found beyond the negation fixed the same day. The substring tests of the README and provenance rules can only over-match.
- **No-concentration rule (ADV-568, ADV-570):** not a gate rule. Only one-off scans exist; they missed 2 of 10 English and 2 of 7 Italian probes.
- **Effect on the tree** (a widened copy of the gate, all privacy families together): 7 more blocking lines, 1 more REVIEW, no current finding lost. Six of the 7 name a study and have no reference allele nearby; the seventh is a spoken word quoted from a published patient table, which argues against adding the two colloquial English parental words. No line concerns a private person.

No rule was changed. The proposal sent to ADV: add the privacy-scan forms without those two words, and report a hit that comes only from a new form as REVIEW when a study is named and no reference allele is near, as BLOCK otherwise.
