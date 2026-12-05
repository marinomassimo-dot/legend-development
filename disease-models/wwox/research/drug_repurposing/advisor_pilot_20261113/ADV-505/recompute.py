"""ADV-505 recomputations from printed values (no drug concentration or exposure figure is used or printed)."""
import math


def avail(v, v12, k):
    return 1 / (1 + math.exp((v - v12) / k))


print("Patnaik 2020, fraction of vehicle deficit closed (neurite intersections), all printed means")
wt, mut, tr, wttr = 41.02, 26.13, 38.74, 42.25
print("  Mecp2: raw %.1f%%, wild-type change subtracted %.1f%%" % (100 * (tr - mut) / (wt - mut), 100 * ((tr - mut) - (wttr - wt)) / (wt - mut)))
wt, mut, tr, wttr = 45.51, 37.18, 40.63, 45.17
print("  Cdkl5: raw %.1f%%, wild-type change subtracted %.1f%%" % (100 * (tr - mut) / (wt - mut), 100 * ((tr - mut) - (wttr - wt)) / (wt - mut)))
print("  Mecp2 treated / wild-type vehicle: %.1f%%" % (100 * 38.74 / 41.02))

print("Kartalou 2020, late LTP, % of baseline (slices; 11/3, 8/3, 8/3, 8/3)")
print("  APP/PS1 treated - vehicle = %.1f ; wild-type treated - vehicle = %.1f" % (135.9 - 107.6, 116.8 - 133.4))

print("Berecki 2024, Table 1 (F1651C v wild type)")
print("  persistent current ratio %.2f ; inactivation midpoint shift %.2f mV (depolarising)" % (4.86 / 1.06, -38.92 + 51.70))

print("Breton 2021 (Table 1, pyramidal) and Mistry 2014 (Table 4, F1 wild type)")
d = -73.62 + 79.25
print("  resting-potential difference %.2f mV" % d)
for lab, v12, k in (("P14-15", -58.2, 6.4), ("P21-24", -65.2, 7.3)):
    for off in (0.0, -10.0):
        v0 = -79.25 + off
        a0, a1 = avail(v0, v12, k), avail(v0 + d, v12, k)
        print("  %s offset %+.0f mV: availability %.4f -> %.4f ; relative loss %.2f%% ; absolute %.2f points" % (lab, off, a0, a1, 100 * (1 - a1 / a0), 100 * (a0 - a1)))

print("Relutrigine arithmetic: 1/0.8 = %.2f ; 1/0.9 = %.2f" % (1 / 0.8, 1 / 0.9))
print("Kahlig 2022 Table 1 ratios (peak-block midpoint / persistent midpoint) were recomputed from the printed midpoints in the job tmp, not committed (the midpoints are drug concentrations): 60.1, 1.92, 2.25")
print("Dates: 2026-04-25 to 2026-10-26 = 184 days (6 months)")
