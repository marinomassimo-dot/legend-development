# Blind recompute: statistical design arithmetic (arithmetic only)

You are an independent statistician. Everything below is arithmetic on stated inputs. You do not need to know what the
experiment is about. Python 3 with numpy is available (no scipy). Work in this folder only: `delegate_blind/`. Write your files
into `delegate_blind/mine/` (create it). Run Python with `python3 -I path/to/script.py`.

**Do not open anything else in the repository.** In particular do not open `receipts/` or any `.txt` or `.md` file outside this folder.

## Step 1 (do this first, before you open any other file): write your OWN implementation of T1 to T7 and save your numbers

Write `mine/compute.py` (your own code, your own method: exact integration or Monte Carlo, your choice; for Monte Carlo use 200,000
draws and say the seed) and `mine/RESULT_BLIND_RECOMPUTE.md` with every number below, three decimals for probabilities.

Conventions. All quantities in units of the within-group SD (sigma = 1). Unpaired two-group comparison with n animals per group,
pooled variance, nu = 2n - 2 d.f., standard error of a difference s*sqrt(2/n). All tests are t tests.
"Two one-sided tests" (TOST) with margin delta: the claim is made if (d + delta)/se > t(0.95, nu) and (delta - d)/se > t(0.95, nu);
d = difference of group means; power = probability of the claim when the true difference is 0.

T1. TOST power at true difference 0 for n = 8, 12, 16, 20 per group and margins 0.75, 1.0, 1.5. Smallest n per group with power at least 0.80
    for each margin. Smallest margin at which n = 8, 16 and 24 reaches power 0.80.

T2. Sequential rule. A pilot of 5 animals per group (10 animals) gives s_b = the ordinary sample SD of all 10 animals pooled with group labels
    ignored (9 d.f.). Let m_hat = M / s_b where M is an absolute margin fixed before the pilot. The final n per group is the smallest of
    8, 12, 16, 20, 24 whose T1-type power at margin m_hat is at least 0.80; if none, no equivalence claim is made and n stays 8 (and no claim).
    The final TOST uses the first n animals per group (pilot animals included), margin M, true sigma = 1, true difference 0.
    For M = 1.0 and M = 1.5 report: the probability that each n is chosen (and that none is), the mean n over all draws (no-claim counted as 8),
    and the probability that equivalence is claimed. Also, with the true difference equal to M (the boundary of the null), the probability
    that equivalence is claimed, for M = 1.0 and M = 1.5.

T3. Fixed margin tied to the pilot: M = s_b (margin equals the pilot SD). Probability of claiming equivalence at true difference 0 with final n = 8, 16, 20
    per group, averaged over the sampling distribution of s_b (9 d.f.).

T4. Litters. A litter has 7 pups; each pup is a "knockout" with probability 0.25, independently. (a) Probability a litter has at least one knockout.
    (b) Smallest number of litters L such that the number of litters having at least one knockout is at least 7 with probability >= 0.80 and >= 0.90.
    (c) Smallest L such that the total number of knockouts is at least 16 with probability >= 0.80. (d) Stage totals: arms with knockouts/controls of
    (n, n), (n, n), (8, 8), (8, 8), (8, 4) for n = 16; total knockouts, total controls, total animals, litters = ceiling(total knockouts / 1.75).

T5. Design effect. DE = 1 + (m - 1) * rho, effective n per group k_eff = 8 / DE (may be fractional; use nu = 2 k_eff - 2, standard error
    s*sqrt(2/k_eff)). Smallest standardised difference d with two-sided 0.05 t-test power 0.80 for (m = 3.2, rho = 0.1), (m = 3.2, rho = 0.5), and for
    8 independent animals per group (DE = 1).

T6. Event criterion. Two groups with equal exposure (24 animal-days each: "untreated" U and "treated" K). Events are Poisson. The criterion is met
    if K <= U/2 and the one-sided exact (Clopper-Pearson) upper 95 % bound of the proportion K/(K+U) is below 0.5.
    (a) For K = 0, 1, 2, 3, the smallest U for which the criterion is met. (b) For true untreated rate lambda per animal-day and treated rate
    r*lambda: the smallest lambda (grid step 0.005) at which P(criterion met) >= 0.80, for r = 0 and r = 0.25. (c) P(criterion met) at lambda = 0.30 and r = 0.
    (d) The same as (a) and (b, r = 0) when the untreated exposure is 48 animal-days and the treated 24 (the condition then uses the share
    p0 = 24/72: K/24 <= 0.5 * U/48 and the upper bound of K/(K+U) is below p0).

T7. Six cell means (three conditions A1, A2, A4 times two genotypes), n animals per cell, sigma = 1, pooled variance over the six cells (6(n-1) d.f.).
    d1, d2, d4 = difference of genotype means in A1, A2, A4 (independent, each variance 2/n). I = d2 - d1, R4 = d2 - d4.
    (a) One-sided 0.05 power (t test on I with standard error s*sqrt(4/n)) when the true I is 0.75, for n = 8, 12, 16.
    (b) World W2: true d1 = 1.5, d2 = 2.25, d4 = 1.5. Claim = all three: d1/(s sqrt(2/n)) > t(0.9875), I/(s sqrt(4/n)) > t(0.95),
        (R4 - 0.375)/(s sqrt(4/n)) > t(0.95). Joint probability of the claim for n = 8, 16 (Monte Carlo, shared cells).
    (c) World W3: true d1 = 0, d2 = 1.5, d4 = 0. Claim = all three: TOST on d1 with margin 1.0 (standard error s sqrt(2/n), t(0.95)), d2/(s sqrt(2/n)) > t(0.9875),
        R4/(s sqrt(4/n)) > t(0.95). Joint probability for n = 8, 16.

## Step 2 (only after your files from step 1 are saved)

Open `script_for_audit/design_options.py` (a script that claims to compute the same things; it also contains other computations you were not asked for).
Do NOT run it before step 1 is saved. Read the parts that correspond to T1 to T7 and list in `mine/RESULT_BLIND_RECOMPUTE.md`, section "Audit of the other script": any place where
the formula or the definition differs from the text above, any off-by-one in degrees of freedom, any place where the code does not do what its comment says.
Then you may run it once (`python3 -I script_for_audit/design_options.py > mine/their_output.txt`) and compare its numbers with yours for T1 to T7;
list every difference larger than 0.01 (probabilities) or any integer that differs, and say which of the two you believe, with the reason.

Report in the end: your table of numbers, the differences, and in one sentence whether you would change anything in the other script. Keep the report short.
