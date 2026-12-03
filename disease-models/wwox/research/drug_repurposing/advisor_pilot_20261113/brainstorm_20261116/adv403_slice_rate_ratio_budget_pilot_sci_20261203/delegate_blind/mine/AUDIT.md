# AUDIT of script_for_audit/ against my blind recompute (mine/RESULT_BLIND_RECOMPUTE.md)
Producer outputs read: g1_g4_silent_ceiling_output.txt, g2_budget_table_output.txt, g3_rate_ratio_sim_output.txt; g3 script read lines 1-130.
Not read line by line: g1 and g2 script bodies, g3 script lines 131-205 (comparison made on their outputs only).

## T1 (exact)
- T1a all 12 cells: MATCH (q=0.05 and 0.10, n=10,19,20,29,30,100; table A of g1 output, identical to 3 decimals).
- T1b q=0.05 -> 20 : MATCH. q=0.10 -> none : MATCH.
- T1c max 0.736 : MATCH.
- T1d 22 : MATCH.
## T2
- T2a (12 cells, mu 0.805/0.89/0.94/0.97 x SD 0.04/0.087/0.12): MATCH (g1 B1 prints 2 decimals; all agree).
- T2b 0.9337 / 0.9732 / 1.0010 : MATCH (their 0.934, 0.973, 1.001). Note for SD 0.12 mu > 1, unattainable.
## T3
- T3a k=9, s=6, 0.025, 0.834, v=0.18/0.45/0.68 = 0.002/0.166/0.683 : MATCH.
- T3b kmax=12, v=0.18, 0.45, 0.68, 0.75: all P and mean slices MATCH (0.002/0.994/0.003/3.1; 0.158/0.718/0.124/6.1; 0.678/0.214/0.108/6.8; 0.829/0.113/0.058/6.4).
## T4
- T4a n = 6, 12, 18 : MATCH (their "cells per type" D15 row 6, 12, 18).
- T4b max SD at 18 cells: 15.6/13.1/10.7 : MATCH (mine 15.63/13.06/10.73).
## T5 (Monte Carlo)
The producer printed no per-cell probabilities at n=24 or n=30; only the smallest stable n per rule and the P(fav) / max P(unfav) at that n.
- T5(i) Rule A = their R3, n=24, E50, tau.25: NOT COMPARABLE as point cells (they never print n=24). Indirect: their n=20 rho0 values
  P(fav Sa)=0.925, max unfav 0.035 vs mine at n=20: 0.925, and (0.30,1.0) 0.036 (I print n=20 grid: 0.925 / 0.003 / 0.036): MATCH.
- T5(ii) Rule B = their R2, n=24: NOT COMPARABLE as point cells. Indirect: their R2 E50 tau.25 rho0 n=20 P(fav)=0.920, unfav 0.000.
  Mine at n=24 Rule B (0.05,0.5)=0.884 (n=24, consistent with the leg 0.884 at that n); no n=20 Rule B value computed by me, so not checked directly.
- T5(iii) Rule C = their R1, n=30, E20, tau.5: NOT COMPARABLE as point cells. Their R1 E20 tau.5 rho0 and rho0.5 "not reached by 60,
  best P(fav) 0.735 / 0.681 at n=60"; my n=30 values 0.554 / 0.498 are consistent in direction (power rises slowly with n) but cannot be matched to the digit.
- T5(iv) smallest n on grid = 20 : MATCH (their R3 E50 tau.25 rho0 n joint = 20; my whole row for n=10..40 satisfies their pass criteria from n=20).
  Producer's grid is not the spec grid (they use COARSE 6..60 then a window refinement), so an equal answer is partial confirmation only.
- Their self-checks (g3 output): n=9 K<=3 sim 0.0248 vs exact 0.0253; design-effect check 1.170 vs 1.167 etc. I did not repeat these (NOT COMPARABLE).
## T6
- A1 = 11, A2 = 11 slices; rig hours 8.1 / 22.4 (2 windows, W=22/61) : MATCH (mine 8.07 / 22.37).
- A3: NOT COMPARABLE as specified. The producer sizes A3 from the G3 n=30 at v=0.68 -> 52 slices (ceil(30/(0.857142857*0.68))=52) or n_b=9, v=1 -> 11.
  Spec says n_b=25, v=0.68 -> mine 43. Their formula reproduces mine: with n_b=30, v=0.68 I get 52; with n_b=9 I get 11. The 25 versus 30 is an input difference, not an arithmetic one.
- Totals/animals/hours for the spec's A1+A2+A3 triple (mine 65 slices, 38 animals, 47.67 / 132.17 h without, 63.43 / 175.88 h with extra window on A3):
  not printed by the producer. Their analogous G3-sized v=0.68 line (74 slices, 43 animals, 54.3 / 150.5 h without extra, 73.3 / 203.3 h with) is consistent with
  slices 11+11+52 and 1.75 slices/animal (74/1.75 = 42.3 -> 43; hours 22*(22+22+104)/60 = 54.3). Arithmetic consistent on their inputs.
## Counts
By group: MATCH 12 (T1a, T1b, T1c, T1d, T2a, T2b, T3a, T3b, T4a, T4b, T5iv, T6-A1/A2); DIFFERENT 0;
NOT COMPARABLE 5 (T5i, T5ii, T5iii point cells; T6-A3 as specified; T6 triple totals).
## (a) Ambiguities in the spec and the reading I took
1. T1 floor(0.1 n) with float error: used floor(0.1*n + 1e-9); same for ceil(0.3 n) with -1e-9 (n=10, 20, 30 would otherwise misround).
2. T1b/T1d "for every n' from n to n+59": I tested up to n=400 as start, evaluating through n=459.
3. T4b: "invert for SD" taken without rounding up n (continuous inversion of n_eff = 18/DE).
4. T5 median of survivors: average of the two middle values when c is even. Poisson zero in drug window with a non-silent slice counts as observed silent (as the spec says D = 0).
5. T5 slices-per-animal: first n-A animals get 2 slices. rho=0 for the log ratio gives u=0 (sd sqrt(rho) tau = 0).
6. T6 "extra window" applied to A3 only (A1, A2 stay at 2 windows). Hours = slices x windows x W / 60, no rounding of intermediate slices.
7. T3b boundary equalities (LLR exactly equal to boundary) cannot occur with these ratios; no tie rule needed.
## (b) Possible problems in the scripts
- g3_rate_ratio_sim.py lines 120-129: refinement window is only nc-6..nc+10 at 60000 draws; stability beyond nc+10 relies on the coarse 20000-draw check.
  Cells with max P(unfav) printed 0.050 (R3, E20, tau.5, rho.2, n=26) sit on the 0.05 boundary within MC noise (~0.001): n there is not robust.
- g3 line 9 reads "within 15 percent of baseline" as two-sided [0.85, 1.15], flagged ASSUMED; the spec uses the same, so no conflict.
- g3 line 42: rho>0 and 0<s<1 falls back to p=s otherwise (rho=0 matches spec). No error found.
- g2 hours rows (e.g. A3 "57.2 / 158.6" = 52 slices x 3 windows x 22/60 = 57.2) check out; "cut slices (ref) 11" for A3 uses n_b=9, v=1 — consistent with table header, not an error.
- I found no outright arithmetic error in the parts compared.
