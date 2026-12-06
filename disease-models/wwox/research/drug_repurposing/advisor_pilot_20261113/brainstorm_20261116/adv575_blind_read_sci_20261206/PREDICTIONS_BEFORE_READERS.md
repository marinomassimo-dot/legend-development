# ADV-575: predictions and rules, fixed before any reader verdict (2026-12-06)

## Population and sample
Hand-edited sources changed by `9032b2533` and `c938421bd`, net old to new, split on sentence and
semicolon boundaries; hash-only cells excluded: 103 rewritten units. Stratified random sample, seed 575:
41 units (card 10, report 10, ranking input 9, reader table 4, needs 3, work order 2, comparison 2,
dossier 1). The dossier stratum has one unit in the population, so "at least twice" cannot apply to it.
`coverage_matrix.json` changed only hashes, so it holds no sentence.

## Two explanations
- **H1 (faithful).** Replacing a figure with words kept the claim. Observable: readers return SUPPORTED
  for almost all units; the few other verdicts concern wording the OLD sentence already had.
- **H2 (silent shift).** Removing a figure removed information the sentence rested on. Observable: other
  verdicts concentrate where the figure carried an order between conditions, a threshold, or a comparison
  with an exposure; typical forms are a sentence that no longer says what was found (UNDERSTATED), or an
  adjective such as high, low or far above that the source does not warrant (OVERSTATED).
- **Counterexample to H2:** a threshold-dependent unit rewritten with the order of conditions still stated
  and judged SUPPORTED.

## What is compared
Reader comparator: the NEW unit against the cited primary or register source only. Second step, done by
the window after the verdicts: NEW against OLD from git. A verdict other than SUPPORTED is attributed to
ADV-570 only if the OLD unit did not share the defect; otherwise it is recorded as pre-existing.
A repair is made for a shifted meaning (KIND A: qualitative restatement at the source).
