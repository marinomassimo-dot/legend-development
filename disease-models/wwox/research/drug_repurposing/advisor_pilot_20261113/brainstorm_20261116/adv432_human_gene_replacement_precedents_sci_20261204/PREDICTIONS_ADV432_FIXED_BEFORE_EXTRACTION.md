# ADV-432 predictions and duplicate check (SCI, 2026-12-04), fixed BEFORE any clinical cell was extracted

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, titre, amount or regimen of any vector or drug is recorded in this folder (held sources print them; they are not carried). No mandate bound, no outside contact, no spend, Codex dossiers not opened, the held ADV-407 worktree not read.

## What I had already seen when writing this file (stated, as in ADV-413)

- The assignment text; the five held result headlines named by it (ADV-412 map sections 5 and 6, RP-040 result, ADV-413 result, ADV-428 result, ADV-419 result).
- By content grep, the research-lines record RL-GT-001/002/003 (DRG, transgene immunity, cargo) and the dossier of the review PMID 42134074, **including its prose table of the human intrathecal programmes** (I read that prose before writing this file; so predictions about it are not blind). I had NOT read: the primary papers of the clinical rows, any outcome cell of SMA intravenous, AADC deficiency, MPS IIIA, GAN or Rett programmes, nor any figure.

## 0. Duplicate check by content (first act; query, corpus, date)

2026-12-04, tracked `.md`, `.tsv`, `.json` under `disease-models/` and `framework/`, case-insensitive: `onasemnogene|zolgensma|eladocagene|libmeldy|atidarsagene|TSHA-|NGN-401|spinal muscular atrophy|AVXS|OAV101|nusinersen`, then `intrathecal|intracisternal|intracerebroventricular|first-in-human|dorsal root ganglion|CRIM`, then the held results named by the assignment.

Result, by content:
1. **A partial map exists, organised by immunity, safety and cargo, not by programme.** `research/research_lines_current.md` RL-GT-001 (DRG), RL-GT-002 (transgene immunity, CRIM-negative recipients), RL-GT-003 (cargo size), with held full texts of PMID 41314141 (CLN7 trial), 42134074 (review of human CSF-route programmes), 41966056 (single-patient MPS I), 39358605 (AP4B1 IND package) and dossiers under `research/fulltext_dossiers/`. Its columns are regimen, DRG finding, immune event and cargo. It has no age-at-treatment-versus-onset column, no primary clinical endpoint column, no count of children treated per programme as a table, no delivery-reach column, and no pairing with the programme's own questions.
2. **Two age-versus-onset human rows are held** in `drug_repurposing/batch_sci_20261105/r1_restoration_ndd` and `r2_restoration_dee` (evidence rows R45 to R49 for metachromatic leukodystrophy, PMID 35065785, an ex vivo lentiviral route; R50 to R53 for pre-symptomatic SMA, PMID 35715566), at partial full-text depth, for a different question (restoration timing), with no safety or reach columns.
3. No file tabulates programmes by disease, vector class and route, age, number treated, endpoint, safety aggregates, reach limitation and cargo or promoter. **By content, the requested map does not exist; the window builds it**, citing the held reads as pointers with their own depth labels and not re-deriving what they already say.
4. Not searched: the two large registries (read only through their own tools and by named PAPER entries), `files/` outside the held XML list, Codex dossiers.

## Two explanations for "what clinical programmes show about age, route and safety"

- **E1 (timing explains the benefit):** in the programmes where children were treated at several ages or stages, benefit is ordered by treatment age relative to onset; route and vector are secondary.
  - Predicted observable: in every programme with two or more age or stage strata, the earlier or pre-symptomatic stratum has the larger published motor or developmental gain.
  - Counterexample that would refute: a programme with two strata where the later stratum gained as much or more, or a programme whose pre-symptomatic dosing still failed on its primary endpoint.
- **E2 (reach and safety explain the limit):** what stops or narrows clinical gene replacement is delivery reach (regions or cell types not transduced) and safety (liver, sensory ganglion, immune), not treatment age.
  - Predicted observable: the programmes that were halted or narrowed cite a safety or reach cause in the publication, not a futility result at early age.
  - Counterexample: a halt published as futility with children dosed early, or a success that dosed late with unrestricted reach.
The two are not exclusive; the map reports which rows support which.

## Predictions (numbers fixed now)

Unit: one programme-row per disease-vector-route-age stratum as published; at most 12 rows; counts of children are programme aggregates, not patient-level.

- **P1.** Controlled evidence (randomised or sham or external-control arm of the same trial, reported as such) exists in at most 2 of the rows; both are SMA. All other rows are single-arm with natural history as comparator.
- **P2.** Median number treated per row, outside SMA, is 10 or fewer; the largest non-SMA row has 30 or fewer.
- **P3.** At least 8 of the rows report a hepatic signal (transaminases) or a sensory-ganglion signal as a published aggregate; at least 1 row reports a death or a clinical hold or sponsor halt.
- **P4.** Human regional reach (a measured proportion of cerebellum or any named brain region transduced in a living child) is measured in 0 of the rows; the reach limitation is stated from animal data or by inference in the publication. If one row has a measured human regional read-out (imaging of expression or post-mortem tissue), P4 fails.
- **P5.** Promoter cell-type restriction (a neuron-specific promoter) or cargo size is named by the authors as mattering in at most 2 rows; ubiquitous or small-cargo cassettes dominate.
- **P6.** No row treats a child within 6 weeks of birth for a disease other than SMA; the youngest age at dosing in non-SMA rows is more than 6 months. (Contrast: WWOX onset median about 5 weeks, 1 day to 10 months, ADV-413.)
- **P7.** Direction of E1: in 3 of 3 or more rows with strata, the earlier stratum wins (E1 holds as an ordering). Direction of E2: at least 2 rows halted or narrowed for safety. Both could be true.
- **P8 (about the pairing).** The map will not close any of the four WWOX questions (a) to (d); it will move at most one of the held mouse questions from "open" to "reordered", and no mouse question is retired.

Frozen. Any later change to a prediction is a dated edit below this line, never an overwrite.
