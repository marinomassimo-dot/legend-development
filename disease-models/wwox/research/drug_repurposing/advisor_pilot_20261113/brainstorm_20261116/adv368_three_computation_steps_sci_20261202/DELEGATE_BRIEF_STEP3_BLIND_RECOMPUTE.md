# Brief: blind recompute of an arithmetic table (ADV-368 step 3). Hypothesis level, not medical advice. No dose, concentration or exposure figure of any drug appears or may be written. No outside contact; use only plain python3 (stdlib, `python3 -I`) and write files only under the folder `delegate_step3/` next to this brief.

You are given printed numbers and two models. Compute the requested tables with your own code. You have NOT been given the producer's results; do not look for them (do not open any other file in this repository or folder).

## Inputs (all numbers are as stated; do not look up anything)
- P = 36/42: fraction of knockout slices that show spontaneous bursts at baseline.
- s: fraction of a delayed evoked response that is NMDA-receptor dependent. Three values to run: 0.54, 0.59, 0.75.
- f: fraction of that NMDAR-dependent component that is blocked, 0 to 1. The remaining delayed response relative to baseline is R(f) = 1 - s*f.
- A complete NMDAR block (f = 1) abolished bursts in 5 of 5 slices.
- Two baseline burst rates (bursts per minute): 2.29 and 0.84.

## Model G (graded)
Burst rate = I0 * (1 - f).

## Model T (threshold, slice-to-slice spread)
Each slice has a drive D_i with ln D_i ~ Normal(mu, sigma). Slice i bursts if D_i * R(f) >= theta. Choose mu - ln(theta) so that at f = 0 the fraction of bursting slices equals P. Rate inside a bursting slice does not change. So incidence relative to baseline = P(f)/P, where P(f) is the fraction of slices with D_i * R(f) >= theta.

## Tasks
1. For each s and for sigma in {0.1, 0.2, 0.3, 0.4, 0.6}, find the block fraction f needed to reduce relative incidence under model T by 25, 50, 75 and 90 percent. Say "not reachable" if f would exceed 1. For model G give f too.
2. For each s, find the largest sigma for which, at f = 1, the probability that all 5 of 5 independent slices are silent is at least 0.5, and the largest sigma for which it is at least 0.05.
3. Check: 60/26.2 and the ratio 2.29/0.84. For each baseline rate give the minutes needed to expect 30 events per slice and condition, and the target rates for the four reductions.
4. At f = 0.5 and s = 0.59, for each sigma give the fraction of baseline-bursting slices silenced under model T.

Write a single file `delegate_step3/TABLES.md` with the tables (3 decimals for sigma bounds, 2 decimals elsewhere) and a short note of the code approach (root finding or closed form). Also save your script as `delegate_step3/compute.py`. Reply in 5 lines: files written, any ambiguity in the brief you had to resolve and how.
