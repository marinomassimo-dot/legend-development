"""ADV-377: G3 (block levels against the printed remainder) and G4 (slice budget per arm and level).

Stdlib only. Run: python3 -I g3_g4_design_table.py
Every input is labelled: source, panel or row, replicate unit, species. Graph reads are pixel reads of
Breton 2021 (PMID 34634460) Supplementary Fig. S3 panels B and C (mouse, neuron-targeted Wwox knockout,
acute neocortical slices, P13 to P17; unit: slice; KO 6 slices from 3 animals; WT 7 slices from 4 animals
in panel B), reading error about 0.03 on the normalised scale (about 0.015 mV on panel B). No drug amount.
"""
import math

# ---------------- G3 inputs ----------------
# Supp. Fig. S3C, normalised amplitude of the delayed evoked response (normalised to 100 uA, per the legend)
# pixel-read centroids of the marker circles (receipts/read_s3c_pixels.py and the notes in RESULT)
S3C_BASELINE = {40: 0.870, 50: 0.907, 100: 0.994}
S3C_APV = {40: 0.423, 50: 0.408, 100: 0.406}
S3C_WASHOUT = {40: 1.355, 50: 1.223, 100: 1.293}
# Supp. Fig. S3B, amplitude in mV (marker centres), 100 uA
KO_AMP_100_MV = 0.458
WT_AMP_100_MV = 0.114
# the brief's printed bar on the d-APV remainder: 0.07 to 0.10, type not stated (graph read)
BAR = (0.07, 0.10)

print('G3.1 ratio d-APV / own baseline, Supp. Fig. S3C (KO, slices)')
for s in (40, 50, 100):
    print('  %3d uA: apv %.3f / baseline %.3f = %.3f ; washout/baseline = %.3f' % (
        s, S3C_APV[s], S3C_BASELINE[s], S3C_APV[s] / S3C_BASELINE[s], S3C_WASHOUT[s] / S3C_BASELINE[s]))

R_C = S3C_APV[100]
print('\nG3.2 the d-APV remainder at 100 uA in mV: %.3f x %.3f = %.3f mV ; WT amplitude %.3f mV ; ratio to WT %.2f' % (
    R_C, KO_AMP_100_MV, R_C * KO_AMP_100_MV, WT_AMP_100_MV, R_C * KO_AMP_100_MV / WT_AMP_100_MV))
floor = WT_AMP_100_MV / KO_AMP_100_MV
print('  WT amplitude as a fraction of the KO baseline: %.3f (sensitivity: WT amplitude taken as a non-NMDAR floor)' % floor)
print('  floor-corrected remainder after complete block: (%.3f - %.3f) / (1 - %.3f) = %.3f' % (
    R_C, floor, floor, (R_C - floor) / (1 - floor)))

print('\nG3.3 the brief levels (fractions remaining r) as a fraction B of the d-APV-sensitive amplitude removed,')
print('     B = (1 - r) / (1 - R_c), for the complete-block remainder R_c (anchor 0.406; bar edges)')
rc_grid = [R_C - BAR[1], R_C - BAR[0], R_C, R_C + BAR[0], R_C + BAR[1]]
print('  R_c grid:', ['%.2f' % v for v in rc_grid])
for r in (0.3, 0.5, 0.7):
    row = []
    for rc in rc_grid:
        b = (1 - r) / (1 - rc)
        row.append('%.2f%s' % (b, '*' if b > 1 else ''))
    print('  r = %.1f  B =' % r, row, ('  (* B > 1: below the complete-block remainder, not reachable)'))
print('  floor-corrected scale: raw r maps to r_fc = (r - f)/(1 - f)  with f = %.3f' % floor)
for r in (0.3, 0.5, 0.7):
    print('    raw r %.1f -> r_fc %.3f (complete block r_fc %.3f)' % (r, (r - floor) / (1 - floor), (R_C - floor) / (1 - floor)))

print('\nG3.4 proposed grid: B = 0.25, 0.50, 0.75 (and 1.00 = complete block) -> raw remainder r = 1 - B (1 - R_c)')
for rc in rc_grid:
    print('  R_c %.2f ->' % rc, ['B %.2f: r %.3f' % (b, 1 - b * (1 - rc)) for b in (0.25, 0.5, 0.75, 1.0)])

# ---------------- G4 inputs ----------------
KO_SLICES, MICE = 42, 24      # Breton Results 2.1: knockout slices, animals (unit: slice, mouse)
BURST_SLICES = 36             # of the 42
YIELD = KO_SLICES / MICE      # 1.75 knockout slices per animal in the printed experiment
BURST_FRAC = BURST_SLICES / KO_SLICES
# bursting slices per arm-level for the per-slice rule, from the ADV-373 table (q0, true silent share) cells
N_BURST = {'reference (q0 0.10, share 0.50)': 11, 'upper (share 0.40)': 22, 'table minimum (q0 0.05, share 0.60)': 4}
# baseline minutes for a 50 percent change (ADV-373 receipts: 22 min at 2.29 per min, 61 min at 0.84 per min)
WINDOW_MIN = (22, 61)


def ko_slices(nb):
    return math.ceil(nb / BURST_FRAC)


def animals(slices):
    return math.ceil(slices / YIELD)


print('\nG4 inputs: yield %.3f KO slices per animal (42/24), burst fraction %.3f (36/42)' % (YIELD, BURST_FRAC))
for k, nb in N_BURST.items():
    print('  %s: %d bursting slices -> %d KO slices to cut per arm-level' % (k, nb, ko_slices(nb)))

# arm-levels (burst arms), one drug exposure per slice
arms_full = {
    'time control (vehicle)': 1,
    'complete block (competitive antagonist)': 1,
    'graded partial block, competitive antagonist': 3,
    'GluN2B-selective negative modulator': 3,
    'GluN2A-selective inhibitor': 3,
}
n_full = sum(arms_full.values())
n_full_gaba = 2 * n_full  # GABA block added to each of the above, in separate slices
print('\nG4.1 full design of brief section 1, one exposure per slice:')
print('  arm-levels without GABA block: %d ; with GABA block on each: %d' % (n_full, n_full_gaba))
for k, nb in N_BURST.items():
    s = n_full_gaba * ko_slices(nb)
    print('  %s: %d KO slices, %d animals at %.2f per animal; per-animal slices if every animal runs every arm-level: %d (x%.1f the printed yield)' % (
        k, s, animals(s), YIELD, n_full_gaba, n_full_gaba / YIELD))

stages = {
    'stage 1 (platform and mapping)': {
        'time control': 1, 'complete block': 1, 'competitive antagonist, B = 0.25, 0.5, 0.75': 3},
    'stage 2 (subunit arms at the middle level B = 0.5 and GABA block)': {
        'GluN2B modulator at B = 0.5': 1, 'GluN2A inhibitor at B = 0.5': 1,
        'GABA block alone': 1, 'GABA block + competitive at B = 0.5': 1,
        'GABA block + GluN2B at B = 0.5': 1, 'GABA block + GluN2A at B = 0.5': 1},
    'stage 3 (the other two levels of the two subunit classes)': {
        'GluN2B modulator at B = 0.25 and 0.75': 2, 'GluN2A inhibitor at B = 0.25 and 0.75': 2},
}
print('\nG4.2 staged design (one exposure per slice; middle level carries the per-slice rule, other levels the table minimum or the same n)')
tot_ref = tot_up = 0
for name, arms in stages.items():
    units = sum(arms.values())
    print('  %s: %d arm-levels' % (name, units))
    for k, nb in N_BURST.items():
        s = units * ko_slices(nb)
        print('     %s: %d KO slices, %d animals' % (k, s, animals(s)))
    tot_ref += units * ko_slices(11)
    tot_up += units * ko_slices(22)
print('  all three stages: reference %d KO slices (%d animals), upper %d KO slices (%d animals)' % (
    tot_ref, animals(tot_ref), tot_up, animals(tot_up)))

print('\nG4.3 a stage-1 variant with n at the middle level only: middle level 11 (reference) or 22 (upper), other four arm-levels at the table minimum 4')
for mid in (11, 22):
    s = ko_slices(mid) + 4 * ko_slices(4)
    print('  middle %d: %d KO slices, %d animals' % (mid, s, animals(s)))

print('\nG4.4 washable series in one slice (competitive antagonist only): windows needed per slice = baseline + levels + complete block')
for levels in (3,):
    w = 1 + levels + 1
    print('  %d windows of %d to %d minutes (50 percent detection windows, section 2.5) = %d to %d minutes, excluding washouts and equilibration' % (
        w, WINDOW_MIN[0], WINDOW_MIN[1], w * WINDOW_MIN[0], w * WINDOW_MIN[1]))
    nb = 11
    print('  stage 1 with one series slice per bursting slice: %d series slices cover time control (separate), complete block and 3 levels -> %d KO slices + %d time-control KO slices = %d, %d animals' % (
        nb, ko_slices(nb), ko_slices(nb), 2 * ko_slices(nb), animals(2 * ko_slices(nb))))

print('\nG4.5 whole-cell native-fraction arm (brief section 5 cells per type at a 15-point difference: PV-like 6, SST-like 18, SD-21 pyramidal-like 33)')
cells_own = 6 + 18 + 33
cells_max = 3 * 33
for comp in (2,):
    print('  one within-cell fraction per slice for a non-washable compound (assumption): per compound %d (own SD) to %d (largest SD in every group) slices; %d compounds: %d to %d slices; %d to %d animals at %.2f per animal' % (
        cells_own, cells_max, comp, comp * cells_own, comp * cells_max, animals(comp * cells_own), animals(comp * cells_max), YIELD))
print('  slice-exposures per animal implied by 2 to 3 cells per type per animal (brief section 5), 3 types, 2 compounds: %d to %d (x%.1f to x%.1f the printed yield)' % (
    2 * 3 * 2, 2 * 3 * 3, 2 * 3 * 2 / YIELD, 2 * 3 * 3 / YIELD))
