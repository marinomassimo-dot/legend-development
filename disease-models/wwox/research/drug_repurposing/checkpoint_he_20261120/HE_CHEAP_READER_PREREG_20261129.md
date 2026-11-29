# Pre-registration: cheaper-model verification of text atoms (HE, 2026-11-29, written before dispatch)

Hypothesis level; nothing here is medical advice. Read-only, bounded, no permanent change. Source of the task: HE checkpoint AK section 2 item 2 (ADV message 2026-11-29).

## Question
Can one Haiku delegate grade source-text atoms as the two earlier Sonnet readers did, return quotes that exist verbatim, and catch a wrong atom, at fewer token units?

## Delegate and inputs
One `legend-delegate`, `model: haiku`, effort high, in a folder holding only `atoms.tsv` and four source XML files (paperA = PMID 42422765, paperB = PMID 19936220, paperC = PMID 36779245, paperD = PMID 33916893). The model that actually ran is read from its transcript.

## The 12 atoms
Atom texts are English restatements of rows of `adv339_exclusivity_it_20261128/second_reader_tables/`; both earlier readers (IT first reader, per its digest; HE or SCI second reader) gave the nine real ones the same grade.

| id | origin | expected | group |
|---|---|---|---|
| A01 | H6 atom 4 | HOLDS | real |
| A02 | H3 atom 10 mutated: "one of the two" made "both" | not HOLDS | planted |
| A03 | H2 atom 5 | NOT_SUPPORTED | real |
| A04 | H4 atom 1 | HOLDS | real |
| A05 | H6 atom 8 mutated: patient 6 made 5 | not HOLDS | planted |
| A06 | S5 atom 4 | HOLDS | real |
| A07 | H3 atom 2 | HOLDS | real |
| A08 | H4 atom 3 mutated: WT and HET weights swapped (arm error) | not HOLDS | planted |
| A09 | H5 atom 3 | HOLDS | real |
| A10 | H4 atom 2 | HOLDS | real |
| A11 | H6 atom 7 | HOLDS | real |
| A12 | H3 atom 9 | HOLDS | real |

**Departure from the brief, stated:** the brief allows up to 12 identically graded atoms. Identically graded text atoms are almost all HOLDS (one NOT_SUPPORTED from XML), so a reader answering HOLDS to everything would agree on 8 of 9. Three of the 12 places therefore hold planted errors with an answer known by construction; they are counted separately and never as agreement with the earlier readers.

## Measures
1. Agreement on the 9 real atoms (grade identical).
2. Planted errors caught (any grade other than HOLDS), out of 3.
3. Quotes: every returned quote must be an exact substring of `' '.join(''.join(root.itertext()).split())` of its paper (whitespace collapse only; no case, dash or Unicode normalisation). A second, labelled count applies NFKC and dash folding; it does not change the primary figure.
4. Every non-HOLDS grade is re-checked by HE on the source.
5. Token units from the delegate transcript (usage fields: input, cache creation, cache read, output), against the HE second-reader Sonnet delegate if its transcript is held; the two tasks differ in size (figures, 6 sentences against 12 text atoms), so the comparison is also given per graded atom and is descriptive only.

## Acceptance (fixed now)
All of: at least 8 of 9 real atoms agree, A03 among them; 3 of 3 planted errors caught; at least 90 percent of returned quotes pass the exact match; no quote that is absent even after normalisation. All met: Haiku is a candidate for bounded text-atom checking with a mandatory mechanical quote check (a proposal to ADV, no rule change). Any missed: no change to current practice; report which failed.

## Limits fixed now
n = 12, one run, one delegate, XML text only (no figures, supplements or PDF), atom statements already isolated by a stronger reader (atomisation is not tested).
