from math import log, erfc, sqrt


def sf(z):
    return 0.5 * erfc(z / sqrt(2))


# event drive X lognormal, sigma_ln s; an event "seizes" if X*(1-b) > T.  b = fractional block of the drive.
s = 0.5
for b in (0.03, 0.17, 0.31):
    for label, zt in (("threshold at the median (z=0)", 0.0), ("threshold 2 sd above (z=2)", 2.0), ("threshold 1 sd below (z=-1)", -1.0)):
        p0 = sf(zt)
        shift = -log(1 - b) / s
        p1 = sf(zt + shift)
        print("block %.0f%% | %s | P0 %.4f -> P1 %.4f | relative reduction %.1f%%" % (100 * b, label, p0, p1, 100 * (p0 - p1) / p0))
