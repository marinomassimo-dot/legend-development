# Blind recompute: design arithmetic for a slice-recording experiment (arithmetic only)

You are an independent statistician. Everything below is arithmetic on stated inputs; you do not need to know what the experiment is
about. Python 3 with numpy is available (no scipy). Work in this folder only (`delegate_blind/`). Write your files into
`delegate_blind/mine/` (create it). Run Python with `python3 -I path/to/script.py`. No outside contact, no web.

**Do not open anything else in the repository** before Step 1 is finished and saved. In particular do not open `script_for_audit/`.

## Step 1 (before opening any other file): write your OWN implementation of T1 to T6 and save your numbers

Write `mine/compute.py` (your own code, your own method; Monte Carlo: say the number of draws and the seed) and
`mine/RESULT_BLIND_RECOMPUTE.md` with every number below (three decimals for probabilities; integers for counts).

**T1. Exact binomial, independent slices.** K = number of silent slices among n, each silent with probability q.
(a) P(K <= floor(0.1 n)) for n = 10, 19, 20, 29, 30, 100 and q = 0.05, 0.10.
(b) For q = 0.05 and q = 0.10: the smallest n such that P(K <= floor(0.1 n)) >= 0.80 for every n' from n to n + 59 (report "none" if no n up to 400).
(c) The maximum over n = 10 to 399 of P(K <= floor(0.1 n)) at q = 0.10.
(d) For true silent share 0.40: the smallest n such that P(K >= ceil(0.3 n)) >= 0.80 for every n' from n to n + 59.

**T2. Verified share.** g ~ Normal(mu, SD) (points = hundredths). v = P(g >= 0.90).
(a) v for mu = 0.805, 0.890, 0.940, 0.970 and SD = 0.04, 0.087, 0.12.
(b) the mean mu needed for v = 0.80 at SD = 0.04, 0.087, 0.12.

**T3. Pilot plans.** A slice is "verified" with probability v.
(a) Fixed plan: the smallest k (3 to 15) and then the smallest cut-off s such that P(verified >= s | v = 0.30) <= 0.05 and P(verified >= s | v = 0.75) >= 0.80.
Report k, s, both probabilities, and P(verified >= s | v) for v = 0.18, 0.45, 0.68.
(b) Truncated sequential plan, slices tested one at a time up to kmax = 12: after each slice compute LLR = S ln(0.75/0.30) + F ln(0.25/0.70)
(S verified so far, F not verified). Stop "REACHABLE" when LLR >= ln(0.80/0.05); stop "NOT REACHABLE" when LLR <= ln(0.20/0.95);
if neither at k = 12, "UNDECIDED". For true v = 0.18, 0.45, 0.68, 0.75: P(REACHABLE), P(NOT REACHABLE), P(UNDECIDED), mean number of slices tested (UNDECIDED counted as 12). Exact enumeration.

**T4. Two-group difference, cells.** n per group needed = 2 ((1.96 + 0.8416) SD / D)^2 + 1.96^2 / 4, rounded up (two-sided 0.05, power 0.80, D and SD in percentage points).
(a) n for D = 15 and SD = 8, 12, 15.4. (b) The largest SD for which a difference D = 15 is resolved with 18 cells per group when cells are clustered:
effective n = 18 / DE, DE = 1 + (m - 1) rho with m = 3 cells per animal and rho = 0, 0.2, 0.5 (invert the formula for SD).

**T5. Simulation of a joint decision rule (Monte Carlo, 200,000 draws per cell).** One arm with n baseline-bursting slices. Slices sit in A = ceil(n / 1.75) animals;
(n - A) animals contribute 2 slices and the other animals 1 slice. Each slice has a baseline window and a drug window of equal length.
- Animal-level silence: animal a has silent probability p_a ~ Beta with mean s and intraclass correlation rho (a = s (1 - rho) / rho, b = (1 - s)(1 - rho) / rho); if rho = 0 use p_a = s.
  A slice is "truly silent" with probability p_a, independently within the animal.
- Log ratio of a non-silent slice: log r_ij = ln(r) + u_a + e_ij, u_a ~ Normal(0, sqrt(rho) tau), e_ij ~ Normal(0, sqrt(1 - rho) tau).
- Counts: baseline B_ij ~ Poisson(E) (replace 0 by 1); drug count D_ij ~ Poisson(E exp(log r_ij)); truly silent slices have D = 0.
- A slice is observed silent when D = 0. K = observed silent slices; c = n - K survivors; median = median of D/B over the survivors (rule cannot be met if c = 0).
- Rule A: K <= floor(0.1 n) and median >= 0.65.  Rule B: K <= floor(0.1 n) and median <= 0.65.
  Rule C: K >= ceil(0.3 n) and 0.85 <= median <= 1.15.
Report P(rule met) for:
 (i) Rule A at n = 24, E = 50, tau = 0.25, (s, r) = (0.05, 1.0), (0.05, 0.5), (0.30, 1.0), each at rho = 0 and 0.5.
 (ii) Rule B at n = 24, E = 50, tau = 0.25, (s, r) = (0.05, 0.5), (0.30, 1.0), (0.05, 1.0), rho = 0.
 (iii) Rule C at n = 30, E = 20, tau = 0.5, (s, r) = (0.40, 1.0), (0.05, 0.5), rho = 0 and 0.5.
 (iv) For Rule A with E = 50, tau = 0.25, rho = 0: the smallest n on the grid 10, 12, ..., 40 such that P(met | (0.05, 1.0)) >= 0.80 and P(met | (0.05, 0.5)) <= 0.05
      and P(met | (0.30, 1.0)) <= 0.05 at that n and at every larger grid value up to 40.

**T6. Budget arithmetic.** Bursting share 36/42; 1.75 slices per animal. Knockout slices to cut for an arm = ceil(n_b / (0.857142857 v)), v = share of slices verified.
Three arms: A1 with n_b = 9, v = 1, 2 windows per slice; A2 with n_b = 9, v = 1, 2 windows; A3 with n_b = 25, v = 0.68, 2 windows per slice, or 3 windows if an extra window is added.
Report for each of A1, A2, A3: slices to cut; the total slices; animals = ceil(total / 1.75); rig hours = sum of (slices x windows) x W / 60 for W = 22 and 61 minutes, without and with the extra window.

## Step 2 (only after Step 1 is saved)

Open `script_for_audit/` (the producer's scripts and their outputs). Compare your numbers with theirs line by line for the items T1 to T6 and write `mine/AUDIT.md`:
for each item, MATCH (probabilities within 0.01 for Monte Carlo cells, exact otherwise), DIFFERENT (give both numbers and your best guess of why), or NOT COMPARABLE (the producer did not compute it).
Also list (a) any input in this specification that you found ambiguous and the reading you took, and (b) anything in the scripts that you think is wrong, with the line.
Report in at most 60 lines. Do not change the producer's files.
