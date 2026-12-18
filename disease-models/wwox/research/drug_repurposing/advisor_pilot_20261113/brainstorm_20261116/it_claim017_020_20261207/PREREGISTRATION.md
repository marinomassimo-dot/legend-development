# Pre-registration: evidence edges for CLAIM 017 and CLAIM 020 (IT54, 2026-12-07)

Fixed before opening any paper read for this row. ADV approved the row on 2026-12-07.

## Question

`CLAIM 017` and `CLAIM 020` are `consolidated baseline` and no `PAPER` record declares them in
`Claim links`. For which cited papers does the held read justify declaring that edge?

Prior art: the SCI anchor-integrity scan of 2026-11-19
(`../anchor_integrity_scan_sci_20261119/ANCHOR_INTEGRITY_SCAN_SCI_20261119.md`) named the gap as a
registry-side change. It did not test which paper supports which sentence.

## Pairs

* `CLAIM 017` against `PAPER 043`, `025`, `018`, `015`, `040`.
* `CLAIM 020` against `PAPER 015`.

## Claim elements

`CLAIM 017` (Summary sentence):

* E1: a severe end exists (WOREE / WWOX-DEE: profound developmental and epileptic encephalopathy).
* E2: milder phenotypes exist (SCAR12-like).
* E3: the milder phenotypes go with slower development.
* E4: the milder phenotypes go with later seizure onset.
* E5: the milder phenotypes go with survival into later childhood or adulthood.

`CLAIM 020` (Summary sentence):

* F1: survival into adulthood (40 years in at least one WWOX-DEE case).
* F2: persistent severe disability.
* F3: late motor regression (stated as possible).

## Rule

1. A pair gets an edge only if the paper's own data (its patients, or for a review or meta-cohort the
   patients it tabulates) support at least one element, with a locator in the held read.
2. A sentence the paper only cites from another study does not count.
3. A paper that reports one end of the spectrum supports that element only; the elements it supports
   are written down per pair. It is not credited with the whole spectrum.
4. A paper whose data bound or contradict an element, and support none, gets no edge; the bound is
   recorded here.
5. An element with no supporting paper among these is reported as unsupported by them.
6. Reading depth below complete is stated beside the edge.
7. No status, type or summary change. One commit candidate, not applied while the translation branch
   is unlanded.

## Separate correction

The `CLAIM 017` `Wikilinks` line says Abdel-Salam 2014 is not in the registry. It is `PAPER 043`
(PMID 24456803). The candidate corrects that note whatever the edge result is.

## Check

An independent reader receives the elements, the rule and the held reads, not the producer's
verdicts, and fills the same pair table. Disagreements are resolved against the source text.

## Amendment 1 (2026-12-07, before opening any PMID 30356099 evidence)

Added pair: `CLAIM 017` against `PAPER 117` (PMID 30356099, Piard, Genetics in Medicine, 20-case
cohort), held reads `deepdive_manifests/PMID30356099.json` and, if present, its dossier. Rule unchanged.

Reason: the claim's `Wikilinks` labels `PAPER 025` "(Piard)", but `PAPER 025` is PMID 30853297
(Weisz-Hubshman); its byline was corrected on 2026-09-27 and the label on the claim was not. The
claim's `Source` ("Piard 2018") means PMID 30356099. `PAPER 025` stays in the pair list and is tested
on its own data.

## Amendment 2 (2026-12-07, made AFTER the producer saw article sentences of the other six papers)

Added pair: `CLAIM 017` against `PAPER 042` (PMID 24369382, Mallaret), held reads
`deepdive_manifests/PMID24369382.json` and its dossier. Rule unchanged.

Reason: the milder end of the claim (E2 to E5) is the SCAR12 description; the cohort and review papers
in the list report it from earlier patients, and the claim cites no paper that reports SCAR12 patients
of its own. This pair was not in the list fixed first.
