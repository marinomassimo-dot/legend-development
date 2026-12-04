# ADV-469 · choice of three dossiers and predictions, fixed BEFORE any dossier is read

Written 2026-12-04, SCI window (no mandate bound), own worktree. At this moment no SCI_CODEX branch, dossier, receipt or dossier README has been opened; the only inputs used are the assignment, `ADV-464/COVERAGE_TABLE.md` section 4, `ADV-466_result.md`, and name-level searches on `main` (which files mention a compound, nothing about what a dossier concludes).

## Criterion

Decision relevance: the dossier whose verdict, if it stands, would most change a current comparison or card; plus one chosen for the opposite reason, a verdict that looks fragile on its face. Only `main`-side facts are used to choose.

## The three

1. **Trimethadione** (decision relevance).
   Main's most developed comparison line is ethosuximide with its Cav3/T-type neighbours (ethosuximide_* and cav3_pair_* folders); trimethadione is the other classical T-type oxazolidinedione, so a verdict on it bears directly on whether that line is one compound or a class.
   If its verdict stands it would change the ethosuximide comparison row; it has no card on main today (no dossier on main).
2. **D-serine** (decision relevance).
   Main carries an NMDA-receptor line (memantine, GluN2B comparators, NMDA composition discrimination) that all points one way: reduce or tune receptor activity; D-serine is the co-agonist, the opposite direction.
   A verdict that stands (either way) would change the direction logic of that comparison; it has no card on main today.
3. **Bovine lactoferrin** (opposite reason: verdict looks fragile on its face).
   A heterogeneous, natural-source protein preparation (a name-level search on main finds no file at all that holds it), so primary evidence is likely indirect (other species, other disease models, preparation-dependent), and a verdict resting on it is expected to be the most exposed to species, model and preparation limits.

Not chosen, kept as reasons for the next batch: flunarizine and tiratricol (many mentions on main, i.e. likely decision-relevant too), trofinetide (approved neurodevelopmental drug), the benzodiazepine-site group (clorazepate, nitrazepam, progabide), magnesium L-threonate.

## Predictions (before values)

- **Share of carried claims that REPRODUCE at abstract depth:** about 65% of the claims I can test; of all claims carried, about 50% (the rest NOT CHECKABLE because the number is in a full text I cannot open, or in a figure).
- **Claim type expected to FAIL:** a quantitative or attributional claim (a fold, ratio, n or "in model X" label carried from a table or figure and phrased more strongly or with a different species/unit than the source row). Expected to hold best: existence-and-identity claims (this PMID is that paper, that compound was tested in that assay).
- **Expected worst of the three:** bovine lactoferrin.

Two explanations of the outcome and their observables:
- A. Producer-checked dossiers carry their sources faithfully (read receipts, replay). Observable: identifiers resolve to what the dossier says; recomputed ratios equal the dossier's; failures are few and limited to wording strength.
- B. Summariser drift: claims were compressed from abstracts or from memory. Observable: at least one cited PMID resolves to a different paper or author-year, species or model is misstated, or a ratio does not recompute from all source rows.
Counterexample to A: any identifier mismatch, or a figure that does not recompute. Counterexample to B: all identifiers resolve and every recomputable figure matches.

## Method fixed in advance

Read-only `git show` of the dossier and its receipts on the SCI_CODEX branch (tip `codex/sci-trigonelline-20261202`); primary records via PubMed/PMC (abstract depth where full text is not open); every claim that carries the verdict listed with source row or sentence and labelled REPRODUCES / FAILS / NOT CHECKABLE; one review record per dossier; then, per dossier, the path for a reviewed-delta note of the ADV-466 kind. No dose, concentration or exposure figure is written anywhere; no integration; no touch of SCI_CODEX branches or the ledger.
