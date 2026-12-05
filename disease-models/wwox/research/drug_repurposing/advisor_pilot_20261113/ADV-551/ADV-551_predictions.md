# ADV-551 predictions (fixed before any GEO page, PubMed record, source paper or diff was opened in this window)

Window: SCI (orchestrator by stated assumption), no mandate, no delegate, own worktree `sci-adv551`. Read so far: the assignment, ADV-549_result.md, the four card paragraphs in continuous_compounds/README.md, the repo tables `bulk.tsv`, `screen.tsv`, `axon_markers.tsv`, `cell_types.tsv` (these tables are the card's own analysis, not a primary source).

Two explanations for "seven identifier faults survived two repair rounds":
- H1: the own-analysis clauses were written against the card's sibling files (bulk.tsv, screen.tsv), so the identifier sits in the file and not in the sentence; the repair rules of ADV-547 targeted source statements and never reached them. Predicted observable: every accession and group size can be copied from the repo tables and they match the GEO series pages (cortex 4 v 3, hippocampus 2 v 3, organoid 2 v 4 as wild type v knockout).
- H2: the group sizes in the repo tables are the analysis subset, not the deposited design (a series may hold more samples, other ages or other genotypes). Predicted observable: at least one GEO series page lists more or different samples than bulk.tsv; the sentence would then need "n used" and not "n deposited".
Counterexample to H1: any GEO design that differs from bulk.tsv in a group size, or a nuclei accession that is not the one the code reads.

Item-level predictions:
1. T1 tiagabine pointer: KIND B delete (the sentence carries no identifier; the dated note is still linked at the end of the card). Near certain.
2. T2 tiagabine negative: the three query strings are recoverable from the repo (reviewed_delta_20261205.md) with probability about 0.6; if not, KIND A can state only the queries I re-run today and say so.
3. C1 carisbamate "late recruitment": the referent is not defined in one clause on the card; probability of KIND B (delete the phrase) about 0.6, KIND A about 0.4.
4. N1 and R1: accessions GSE158682, GSE158681, GSE156243 with 4 v 3, 2 v 3, 2 v 4 confirmed on GEO (0.8).
5. N2 nuclei: accession GSE158684 (named in riboflavin/flavins.md), one pooled library per genotype. I predict the sentence takes the accession and "one pooled library per genotype" only; per-class nuclei counts are optional and lengthening.
6. N3: stage 1 six healthy adults, stage 2 six healthy adults and six people with Parkinson's disease, confirmed in the PMC12996706 body (0.85).
7. Net characters added: NR under about 220, riboflavin under about 180; zero doses; probability that at least one of the four cards is among the ADV-550 cards about 0.5.
8. Probability that a diff reader finds at least one error in my own seven edits: 0.2.
