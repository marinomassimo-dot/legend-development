# Blind recompute brief (ADV-377): arithmetic only, from the printed inputs below

You are an independent calculator. Do not read the repository, the web or any other file than this brief. Write your outputs in the folder named in the dispatch (a `compute.py` in Python standard library only, run with `python3 -I`, and `RESULT_BLIND_RECOMPUTE.md`). Report every number you compute, the formula you used, and any place where the brief is ambiguous and how you read it. No drug amount, dose or concentration appears here and none is to be written.

## Part A: block levels against a printed remainder

Inputs (mouse slices; amplitude of a field-potential deflection, normalised per slice to its own value at the largest stimulus; graph reads):
- After complete block with a competitive antagonist the normalised amplitude at the largest stimulus is R_c = 0.406 (baseline = 0.994 at the same stimulus). At the two smaller stimuli the d-APV values are 0.408 and 0.423 and the baselines are 0.907 and 0.870.
- The printed bar on the remainder is 0.07 to 0.10 (type unstated). Use R_c grid = {R_c - 0.10, R_c - 0.07, R_c, R_c + 0.07, R_c + 0.10}.
- Absolute amplitudes at the largest stimulus: knockout baseline 0.458 mV, wild type 0.114 mV.

Tasks:
A1. For each of the three stimuli, the ratio (complete-block value) / (own baseline), and the washout value divided by baseline using washout values 1.355, 1.223 and 1.293 (stimuli in the order 40, 50, 100; baselines 0.870, 0.907, 0.994; block values 0.423, 0.408, 0.406).
A2. Define r as a fraction remaining of the baseline amplitude. Define B = (1 - r) / (1 - R_c) as the share of the block-sensitive amplitude removed. For r in {0.3, 0.5, 0.7} and each R_c in the grid, compute B and flag B > 1 (not reachable).
A3. For B in {0.25, 0.5, 0.75, 1.0} and each R_c in the grid, compute r = 1 - B (1 - R_c).
A4. Floor sensitivity: f = wild type amplitude / knockout baseline amplitude; r_fc = (r - f) / (1 - f) for r in {0.3, 0.5, 0.7, 0.406}.

## Part B: slice budget

Inputs: 42 knockout slices from 24 animals were used in the printed experiment (yield per animal = 42/24); 36 of the 42 slices showed the activity (burst fraction = 36/42). Bursting slices needed per arm-level: 11 (reference), 22 (upper) or 4 (table minimum). Knockout slices to cut per arm-level = ceil(bursting slices needed / burst fraction). Animals = ceil(knockout slices / yield per animal). One drug exposure per slice.

Arm-levels of the full design: time control 1; complete block 1; competitive antagonist partial block 3 levels; negative modulator class 3 levels; GluN2A inhibitor class 3 levels; total 11. A second activity-suppression arm (a GABA-receptor block) is added to each of the 11 in separate slices, so the full design has 22 arm-levels.

B1. For each bursting-slice requirement (11, 22, 4): knockout slices per arm-level, knockout slices for the full 22 arm-levels, animals, and the number of slices each animal would have to supply if every animal ran every arm-level, with its multiple of the yield per animal.
B2. Staged design: stage 1 has 5 arm-levels; stage 2 has 6; stage 3 has 4. For each requirement: knockout slices and animals per stage; for requirements 11 and 22 also the three-stage total.
B3. Stage 1 variant: the middle level at 11 or 22 bursting slices and the other four arm-levels at 4: knockout slices and animals.
B4. Time: baseline windows of 22 and 61 minutes per detection window. A series in one slice with a baseline, three levels and a complete-block exposure uses 5 windows: minutes range.
B5. Whole-cell arm: cells needed per cell type at a 15-point difference are 6, 18 and 33 (three cell types). Assume one within-cell measurement per slice. Per compound: 6 + 18 + 33 slices (own-SD) and 3 x 33 (largest SD in every group). For 2 compounds: slices and animals (at yield 42/24) for both. Also the number of slice-exposures per animal that 2 to 3 cells per type per animal would imply for 3 types and 2 compounds, and the multiple of the yield per animal.

State any ambiguity. Do not guess a purpose; compute what is asked.
