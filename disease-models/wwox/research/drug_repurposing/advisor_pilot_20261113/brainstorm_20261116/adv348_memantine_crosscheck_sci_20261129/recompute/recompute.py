from math import comb, erfc, sqrt


def hyp(a, b, c, d):
    n = a + b + c + d
    r1 = a + b
    c1 = a + c

    def p(x):
        return comb(r1, x) * comb(n - r1, c1 - x) / comb(n, c1)

    lo = max(0, c1 - (n - r1))
    hi = min(r1, c1)
    obs = p(a)
    two = sum(p(x) for x in range(lo, hi + 1) if p(x) <= obs * (1 + 1e-9))
    one = sum(p(x) for x in range(a, hi + 1))
    return one, two


def chi(a, b, c, d, yates=False):
    n = a + b + c + d
    num = (abs(a * d - b * c) - (n / 2 if yates else 0)) ** 2 * n
    den = (a + b) * (c + d) * (a + c) * (b + d)
    return erfc(sqrt(num / den / 2))


def mcn(b, c):
    n = b + c
    k = min(b, c)
    return min(1, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


for lab, (m, p) in {"9v2 (responder)": (9, 2), "8v2 (EEG, seizure)": (8, 2), "10v7 (caregiver)": (10, 7)}.items():
    a, b, c, d = m, 27 - m, p, 27 - p
    one, two = hyp(a, b, c, d)
    print(lab, "Fisher one-sided %.4f two-sided %.4f | chi2 uncorrected %.4f Yates %.4f" % (one, two, chi(a, b, c, d), chi(a, b, c, d, True)))
for b, c in [(9, 2), (8, 1), (7, 0)]:
    print("McNemar exact two-sided b=%d c=%d p=%.4f" % (b, c, mcn(b, c)))
t = {"2A": (0.80, 13.4), "2B": (0.57, 10.4), "2C": (0.52, 1.61), "2D": (0.54, 1.76)}
for k, (i0, i1) in t.items():
    print(k, "shift %.2f" % (i1 / i0), "block at 0.36uM (nH=1): 0Mg %.1f%%  1mM Mg %.1f%%" % (100 * .36 / (.36 + i0), 100 * .36 / (.36 + i1)))
print("2A/2D selectivity in Mg: %.2f ; 2B/2D %.2f" % (13.4 / 1.76, 10.4 / 1.76))
print("Otton memantine shift", 6.6 / 1.0, "Kotermanski 2A", 13.4 / 0.80, "ratio", (13.4 / 0.8) / 6.6)
print("Frankiewicz relief ratio (block 83.7 -> 21.8):", 83.7 / 21.8, " residual current ratio", (100 - 21.8) / (100 - 83.7))
