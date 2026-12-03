# Brief: recompute a base rate from a 26-row table (blind recompute)

You are given ONE file, `INPUT_control_table_26.tsv`, in this folder (read-only for you). Do not open any other file of the repository and do not search the web. Write your answer only to `delegate_blind/OUTPUT_recompute.md` (same folder) and your code to `delegate_blind/recompute.py`. Standard-library Python only (no scipy is installed); run python with `-I`.

The table has 26 rows, one per variant: `class` (donor_last or acc_first), `outcome` (A = aberrant in the source paper, N = not aberrant), `source_pmid`, `site` (a genomic coordinate; two rows with the same site are two different substitutions at the same base), `spliceai_max` (a predictor score between 0 and 1).

Compute and report, each as k/n, the proportion, and the 95 percent interval by two named methods (exact Clopper-Pearson and Wilson score):
1. the proportion with outcome A among all 26 rows;
2. the proportion with outcome A among rows with spliceai_max below 0.2;
3. the same as 2 but only rows of class acc_first;
4. the same as 2 but with the unit changed to the site: collapse rows with the same site into one unit (aberrant if any row at that site is A) before counting;
5. the same as 2 leaving out each source_pmid in turn (one line per source);
6. for the rows with spliceai_max below 0.2 and the rows at or above 0.2: the count of A and of N in each, as a 2 by 2 table, and the likelihood ratio for outcome A of a score below 0.2, defined as P(score below 0.2 | A) divided by P(score below 0.2 | N).

Show your own arithmetic (the code and its printed output). State every rule you had to choose (rounding, bounds) in one line each. Say in one line anything in the table that looks inconsistent or ambiguous. Do not interpret biologically; do not infer what the genes or the variants are. Report only what you computed; if a number is not computable, say so.
