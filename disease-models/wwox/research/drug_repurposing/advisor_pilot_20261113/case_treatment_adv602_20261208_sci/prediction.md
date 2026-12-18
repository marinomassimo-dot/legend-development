# ADV-602: predictions fixed before the search and the extraction

Written 2026-12-08, before any PubMed query of this window and before opening any case table.
Already known when writing: the ADV-599 README (which states that cohort rows list drugs without a
per-drug outcome) and census section W2.5 (one adult report with a seven-drug list that includes
ethosuximide). Those two items are not predictions.

## Two explanations

- **E1 (the record lists drugs and does not attribute response).** Published WWOX cases report
  polytherapy and "refractory" statements. Observable: a response attributed to one named drug is
  printed for a minority of case rows; memantine and clemastine appear in no case; ethosuximide appears
  in at most a few cases and in none with an attributed benefit; no top candidate has an attributed
  benefit in two independent publications.
- **E2 (a signal is buried in single reports).** Observable: at least one top candidate has a benefit
  attributed to it by name in two or more publications with different author groups.

**Counterexample that breaks E1:** two publications from different groups each attributing seizure
freedom or a clear seizure reduction to the same one of ethosuximide, memantine, clemastine,
topiramate, levetiracetam or clobazam.

## Comparator and counting units, fixed now

- Unit of count: a **case row as one publication prints it**. Persons are never matched between
  publications, so a person printed twice is counted twice; counts are rows, not people.
- A row that a paper copies from earlier literature (review table) is not counted again; the paper's
  own new rows are.
- "Stated response" means the paper writes an outcome tied to that drug by name (alone or as part of a
  named combination). A drug listed beside a global "refractory" statement counts as **listed**, not as
  a stated response, and not as a failure of that drug.
- A response to a named combination is counted under each member as **combination**, never as that
  drug's own effect.
- Comparator for any "benefit" reading: there is none inside a case report (no untreated period of
  matched length, no placebo). Seizure frequency in early-life epilepsies also changes with age.
