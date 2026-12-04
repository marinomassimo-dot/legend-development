# ADV-479 · predictions fixed BEFORE any source is opened

Written 2026-12-04, SCI window (no mandate bound), own worktree. At this moment the following have been read: the assignment, ADV-471's `REVIEW_lonafarnib.md`, and the SCI_CODEX dossier README (read-only `git archive` of the branch tip `codex/sci-trigonelline-20261202` into a private temp folder). No source in the dossier's links has been opened in this window; the progeria trial text and every other unreached source are still unread.

## Counting rule (the assignment says count from `access.tsv`)

The dossier folder has **no `access.tsv`** (confirmed again: files are README, pretest, bulk, cell_types, mixture, comparisons, source_values, replay, replay_expression). The count is therefore made from the **README's own links**, which are the dossier's cited source objects. Unique targets in the README: 17 (the Hernandez author-laboratory PDF is linked three times and counts once). ADV-471's coverage table listed 16 objects; the README's "Related primary article, Introduction" link (PMC4981022) is **not in ADV-471's table**: it is a further object to reach.

## Two explanations for the "13/25" sentence (claim 17), the observable each predicts, and a counterexample

- **E1, the figure is in the same trial report** (a supplement or a section the open main-text search missed): predicts that the PNAS 2012 supplement or the final published page carries a pharmacodynamic statement naming HDJ-2 or farnesylation with a count over 25 children. Counterexample: the supplement and final text carry no such count.
- **E2, the figure belongs to a different source** (a companion paper on the same trial, a later progeria paper, the label, or a regulator document): predicts that a count of the form "x of 25" for peripheral farnesylation inhibition appears in one of those and not in PMC3478615. Counterexample: no such count in any of them.
- **E3 (third, not exclusive), the sentence is the dossier's own derivation or a mis-carry** (for example the pediatric-oncology HDJ-2 result transferred to the progeria trial): predicts that no source holds 13/25 for HDJ-2 and that the nearest number is a different readout (a different endpoint or a different denominator).

**Prediction (stated before values):** E3 or "nowhere findable in open text" about 45%; E2 (different paper or the label/regulator document) about 30%; E1 (supplement of PMC3478615 or the final page of the same trial) about 25%. Verdict if E1 holds with the same wording: SUPPORTED with a changed locator (supplement, not main text). Verdict if E2: SUPPORTED with a changed attribution. Verdict if E3: UNSUPPORTED.

## Reach prediction

Unreached sources to attempt (ADV-471's list plus the PMC4981022 object): final Hernandez text, PK supplement (CloudFront), EMA assessment report, Sugiura (journal pages and any other open copy), Otvos 1994, GEO GSE156243, GSE158684, PMC4981022. **Predicted: 5 of these 8 reached to a usable depth** (GEO series and PMC4981022 reachable; EMA report reachable; Hernandez final text uncertain: the laboratory PDF may or may not serve; the PK supplement and the Sugiura journal PDF probably refuse; Otvos 1994 only as an abstract). A 403 or a challenge page is recorded as a result and not retried.

## Per-claim-group predictions (groups previously unreached or partly reached: 2, 9, 10, 11, 12, 13, 14, 18)

- 9 and 10 (final-text-only claims): REPRODUCE if the final Hernandez text is reached; otherwise stay NOT CHECKED.
- 11 (Sugiura panel numbers): stays NOT CHECKABLE (journal PDF behind a challenge page).
- 12 (Bjorkli CSF legend): the n=8 / n=4 and six-degrees-of-freedom statements probably located in the full text at a CSF legend: REPRODUCES or PARTLY, no new failure expected.
- 13 (PK supplement and EMA ratio): the EMA ratio REPRODUCES if the report is read; the supplement values only if the supplement opens.
- 14: the 27/63 and 23/63 counts REPRODUCE if the label's adverse-reaction table is searched by row.
- 18: organoid and nuclei values REPRODUCE (GEO tables public).

**Predicted label outcome:** "independently reviewed, all cited sources reached, no failed claim" will **not** be earnable (at least the PK supplement or the Sugiura panels will stay unreached), and claim 17 will be the only failing or changed row.

## Method

Own worktree; no delegate; public read-only endpoints only (PMC/Europe PMC, publisher open pages, DailyMed, EMA public document, GEO, supplements); 403/challenge recorded and that route stopped; no dose, regimen, concentration, exposure or PK figure is written in any file I author (rows say "matches / does not match" and name the table or panel).
