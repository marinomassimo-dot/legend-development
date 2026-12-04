# ADV-471 · choice of three dossiers and predictions, fixed BEFORE any dossier is read

Written 2026-12-04, SCI window (no mandate bound), own worktree. At this moment no SCI_CODEX branch, dossier, receipt or dossier README has been opened. Inputs used: the assignment, `ADV-464/COVERAGE_TABLE.md` section 4, `ADV-469_result.md`, and name-level searches of `main` (which files mention a compound; nothing about what a dossier concludes).

**Excluded (reviewed or in flight):** trimethadione, D-serine, bovine lactoferrin (ADV-469); flunarizine, tiratricol, clorazepate, nitrazepam, progabide (ADV-470, which takes the benzodiazepine-site dossier). Mechanism classes already covered by those: T-type Ca-channel block, NMDA co-agonist, iron-binding glycoprotein, thyroid-hormone analogue, GABA-A benzodiazepine site.

## The three

1. **Prazosin** (decision relevance).
   `main` already holds an adrenergic-seizure line: commit candidate `CC-20261019-SCIENTIST-B-H3-ADRENERGIC-SEIZURE-01`, a full-text dossier and deep-dive manifest for PMID 39505840, a second manifest for PMID 41169199, and prazosin rows in the WWOX and GRIN2A drug-gene lookups of `gse156243/kg_lookup/`.
   A verdict that stands (either way) bears on whether that adrenergic line has a compound-level continuation.
2. **Ethyl pyruvate** (verdict looks fragile on its face).
   Only 3 files on `main` mention it, so there is almost nothing to cross-check a verdict against; a small reactive ester is mostly studied in rodent injury and inflammation models (indirect to a WWOX-DEE genotype class), so its evidence is expected to rest on other-disease, other-species work.
3. **Lonafarnib** (mechanism class not covered by the six or by ADV-470).
   A farnesyltransferase inhibitor, i.e. an enzyme-inhibition class (protein prenylation); the covered classes are channels, a receptor co-agonist, a protein, a nuclear-receptor ligand and a receptor-site modulator, none an enzyme inhibitor. 3 files on `main` mention it.

Not chosen, for the next batches: magnesium L-threonate and glucosamine sulfate (many mentions on main, probably decision-relevant too), trofinetide, dapagliflozin, trihexyphenidyl, vinpocetine, tizanidine, tramiprosate, trigonelline (the branch tip is named for it), mefenamic acid.

## Predictions (before values)

- **Share of testable claims that REPRODUCE:** about 85% (ADV-469 observed 100% of the testable ones; shaded down for a third batch and for weaker-evidence compounds). **Share of all claim groups reproducing outright:** about 65% (the rest hit closed full texts, figures or supplements).
- **Claim type expected to FAIL, if any does:** a quantitative or attributional carried number whose species, cell type or unit is stated more broadly than the source row (a "human" label on a mouse or cell-line number); second, a "no WWOX data" negative that a PubMed search for the compound with WWOX or its disease terms contradicts. Expected to hold best: identifier-to-paper mapping and printed ratios (ADV-469: all recomputed).
- **Expected most fragile of the three:** ethyl pyruvate on source reach (indirect, small, old literature); prazosin the most likely to carry a claim failing on attribution, because the adrenergic evidence base mixes receptor subtypes and species.
- Two explanations: **A** faithful carry (identifiers resolve; ratios recompute; failures few and about wording strength) vs **B** summariser drift (a PMID resolving to another paper, species misstated, ratio not recomputing). Counterexample to A: any identifier mismatch or a non-recomputing figure. Counterexample to B: all identifiers resolve and all recomputable figures match. Prior: A, as in ADV-469.

## Method fixed in advance

Read-only `git archive` of the SCI_CODEX tip `codex/sci-trigonelline-20261202` into a private temp folder (own new empty directory); no branch, ref or ledger touched. For each dossier: open the README and every support file it links (pretest, access, source values, derived, replay) and say whether the replay equals the printed table; try to reach EVERY cited source at abstract or open full-text depth or list each unreached source with its reason (coverage target); resolve PMID/DOI/PMC id before any "not held"; label each claim REPRODUCES / FAILS / NOT CHECKABLE / NOT CHECKED with a source row beside it; per dossier say whether and how a reviewed note could reach `main`. No dose, regimen, concentration or exposure figure is written in any file.
