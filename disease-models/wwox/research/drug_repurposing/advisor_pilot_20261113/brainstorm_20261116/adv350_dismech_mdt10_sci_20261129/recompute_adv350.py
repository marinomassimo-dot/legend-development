"""ADV-350 self-checks of arithmetic printed in MDT_10 (the report's constructions; none is used as evidence).
Run: python3 -I recompute_adv350.py   (pure python, no third-party package)
"""
import math

print("A. Implied catch-up rate from a fraction of the deficit restored in 14 days (report: first order, f = 1 - exp(-lambda * dt), mouse to human by 345.8/20.3)")
ratio = 345.8 / 20.3
dt = 14.0 / 365.25
print("   scale ratio 345.8/20.3 = %.2f" % ratio)
for f in (0.30, 0.50, 0.80, 0.95):
    lam_mouse = -math.log(1 - f) / dt
    print("   f=%.2f  lambda_mouse=%.2f /yr  lambda_human=%.2f /yr  (report: 0.55 1.06 2.46 4.58)" % (f, lam_mouse, lam_mouse / ratio))
print("   note: this treats a single end-point comparison as a rate; if the deficit was fully restored at 14 days, f is a LOWER bound and lambda has no upper bound; if no time course exists, the 30 to 95 percent grid is an assumption.")

print()
print("B. Capacity clock: k = 0.057 per rat month; half-life; retained capacity relative to an age-6 reference at 1 rat month = 3 human years")
k = 0.057
print("   half-life = %.2f rat months (report 12.1)" % (math.log(2) / k))
ref = 6.0 / 3.0
for y in (1, 2, 5, 10, 18, 30, 40):
    r = math.exp(-k * (y / 3.0 - ref)) * 100
    print("   human %2d y: %.0f percent" % (y, r))
print("   report: 110 108 102 93 80 63 52")

print()
print("C. Printed 'myelination runway' (fraction of the human program still ahead): 1 month 95, 6 months 69, 12 months 48, 24 months 28 percent; t50 = 345.8 days")
pts = [(30.4, 0.95), (182.6, 0.69), (365.25, 0.48), (730.5, 0.28)]
t50 = 345.8


def logit(p):
    return math.log(p / (1 - p))


print("   implied logistic scale s = (t50 - t)/logit(R) from each printed point (a single symmetric logistic needs one value):")
for t, r in pts:
    z = logit(r)
    print("     t=%6.1f d  R=%.2f  logit=%.3f  s=%s" % (t, r, z, ("%.0f d" % ((t50 - t) / z)) if abs(z) > 1e-9 else "n/a"))
s = (t50 - 182.6) / logit(0.69)
print("   using s from the 6-month point (%.0f d), predicted R at 1 month, 12 months, 24 months:" % s)
for t, r in pts:
    pred = 1.0 / (1.0 + math.exp((t - t50) / s))
    print("     t=%6.1f d  predicted %.2f  printed %.2f" % (t, pred, r))
s2 = 117.0
print("   using the term-birth anchor (5 percent at t = 0 gives s = %.0f d):" % (t50 / -logit(0.05)))
s2 = t50 / -logit(0.05)
for t, r in pts:
    pred = 1.0 / (1.0 + math.exp((t - t50) / s2))
    print("     t=%6.1f d  predicted %.2f  printed %.2f" % (t, pred, r))

print()
print("D. Cross-report: fraction of the myelination program still ahead at about 6 months")
print("   MDT_09 F006 printed 84 percent at 3 to 9 months (ADV-349 recompute from its stated calibration: 56 to 67 percent, 61 at 6 months);")
print("   MDT_10 printed 69 percent at 6 months; same quantity, different curve.")
