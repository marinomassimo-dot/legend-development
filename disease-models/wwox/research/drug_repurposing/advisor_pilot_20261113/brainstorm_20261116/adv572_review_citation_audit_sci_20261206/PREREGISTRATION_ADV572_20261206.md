# ADV-572 pre-registration (SCI, 2026-12-06T20:37Z; written before the review body was opened in this window)

context_policy: QUESTION_DRIVEN (prior records named by the question: the ADV-571 section 6 read of
Santos 2023 and the 2026-10-21 Scientist-B caution on the same sentence).

## What was already known before this window (duplicate check by content)
- `repurposing_10h_scientist-b_20261021.md` and commit candidate `CC-20261021-SCIENTIST-B-R2-DLMECH170-01`
  already flagged the cannabidiol sentence from the cited paper's PubMed record (body not read then).
- ADV-571 read the cited paper's body today: no WWOX term.
- No file found that audits the review's other WWOX sentences. The assignment is therefore not narrowed
  away; the one known sentence is reused, not re-derived.

## Two explanations, with predicted observables
- **E1, isolated mislink:** one wrong reference number. Predicted: another reference in the review's list
  reports the described cannabidiol effect in a WWOX-deficient or Dravet organoid, and the other
  WWOX sentences match their cited primaries.
- **E2, synthesis grafting:** the review attaches findings from other preparations to WWOX. Predicted:
  at least one further WWOX sentence carries an element (preparation, drug, readout or direction)
  absent from its cited primary, and no reference in the list holds the cannabidiol-in-WWOX result.
- **Counterexamples:** a WWOX sentence whose preparation, readout and direction all match its primary
  counts against E2 as a general property; a listed reference with cannabidiol applied to
  WWOX-deficient tissue would reverse the ADV-571 label.

## Classification rule (fixed before reading)
Unit = one checkable assertion tied to WWOX or WOREE (a sentence holding two separable assertions is split).
- SUPPORTED: preparation, readout and direction are all in the cited primary.
- PARTLY: the cited primary has the WWOX/WOREE core but an element is added, widened or changed.
- UNSUPPORTED: the cited primary, read at body depth, lacks the WWOX/WOREE core or states the opposite.
- NOT CHECKABLE: no citation attached, or the primary body could not be obtained (abstract-only is
  labelled and cannot by itself give SUPPORTED for a detail the abstract does not state).
Comparator = the cited primary only. Support found elsewhere is recorded in a separate column and never
upgrades the class.

## Sample for the "recurring weak source" paragraph (fixed before counting)
Corpus: tracked text lines in (a) `disease-models/wwox/registries/*current*.md`,
(b) `disease-models/wwox/research/drug_repurposing/continuous_compounds/**/*.md`,
(c) every `open_questions_map.tsv`. Unit: a line carrying at least one PMID written as `PMID <n>`,
`PMID:<n>` or `PMID<n>`. Publication types from NCBI E-utilities (identifiers only are sent).
A line "rests on review only" when every PMID on it has publication type Review or Systematic Review.
Because a line can name a review without resting on it, a random subset of those lines (seed 572,
up to 30) is then read by hand. Blind spot declared now: sentences cited by author-year or DOI only,
and a review that PubMed does not tag as one.
