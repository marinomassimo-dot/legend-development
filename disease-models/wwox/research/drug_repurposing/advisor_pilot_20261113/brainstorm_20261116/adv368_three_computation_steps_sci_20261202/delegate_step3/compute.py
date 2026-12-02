import math
import os
from statistics import NormalDist

N = NormalDist()
P = 36 / 42
z0 = N.inv_cdf(P)
S = [0.54, 0.59, 0.75]
SIG = [0.1, 0.2, 0.3, 0.4, 0.6]
RED = [0.25, 0.5, 0.75, 0.9]


def rel(s, f, sg):
    return N.cdf(z0 + math.log(1 - s * f) / sg) / P


def fneed(s, sg, r):
    t = P * (1 - r)
    lnR = sg * (N.inv_cdf(t) - z0)
    return (1 - math.exp(lnR)) / s


def bisect(g):
    lo, hi = 1e-4, 50.0
    if g(lo) < 0:
        return float("nan")
    for _ in range(200):
        m = (lo + hi) / 2
        if g(m) >= 0:
            lo = m
        else:
            hi = m
    return lo


def maxsig(s, thr):
    return bisect(lambda sg: (1 - rel(s, 1, sg)) ** 5 - thr)


def maxsig_u(s, thr):
    return bisect(lambda sg: (1 - P * rel(s, 1, sg)) ** 5 - thr)


o = ["# TABLES (ADV-368 step 3, blind recompute)\n"]
o.append(f"P = 36/42 = {P:.4f}; z0 = Phi^-1(P) = {z0:.4f}\n")
o.append("## Task 1: block fraction f needed (model T; 'n.r.' = not reachable, f>1, raw value in brackets)\n")
o.append("Model G: f equals the reduction (independent of s): 0.25 / 0.50 / 0.75 / 0.90.\n")
for s in S:
    o.append(f"\ns = {s}\n\n| sigma | 25% | 50% | 75% | 90% |\n|---|---|---|---|---|")
    for sg in SIG:
        c = []
        for r in RED:
            f = fneed(s, sg, r)
            c.append("n.r. (%.2f)" % f if f > 1 else "%.2f" % f)
        o.append(f"| {sg} | " + " | ".join(c) + " |")
    o.append("| G | " + " | ".join("%.2f" % r for r in RED) + " |")
o.append("\n## Task 2: largest sigma with P(all 5 of 5 silent at f=1) >= threshold\n")
o.append("Primary: per-slice silencing probability q = 1 - P(1)/P among baseline-bursting slices, probability q^5. "
         "Alternative (unconditional silent probability 1-P(1), any slice) in last two columns.\n")
o.append("| s | sigma max (>=0.5) | sigma max (>=0.05) | uncond. (>=0.5) | uncond. (>=0.05) |\n|---|---|---|---|---|")
for s in S:
    o.append(f"| {s} | {maxsig(s,.5):.3f} | {maxsig(s,.05):.3f} | {maxsig_u(s,.5):.3f} | {maxsig_u(s,.05):.3f} |")
o.append("\n## Task 3: checks\n")
o.append(f"60/26.2 = {60/26.2:.2f}; 2.29/0.84 = {2.29/0.84:.2f}\n")
o.append("| baseline rate (/min) | minutes for 30 events | target 25% red. | 50% | 75% | 90% |\n|---|---|---|---|---|---|")
for b in (2.29, 0.84):
    o.append(f"| {b} | {30/b:.2f} | " + " | ".join("%.2f" % (b * (1 - r)) for r in RED) + " |")
o.append("\n(Target rates in bursts/min = baseline*(1-reduction).)\n")
o.append("## Task 4: f = 0.5, s = 0.59, fraction of baseline-bursting slices silenced (model T)\n")
o.append("| sigma | silenced |\n|---|---|")
for sg in SIG:
    o.append(f"| {sg} | {1-rel(.59,.5,sg):.2f} |")
o.append("\n## Code approach\nClosed form via normal quantile: P(f)=Phi(z0+ln(1-s f)/sigma), z0=Phi^-1(P). "
         "Task 1 inverts analytically; Task 2 uses bisection on sigma (q is monotone decreasing in sigma). "
         "Python stdlib statistics.NormalDist.\n")
d = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(d, "TABLES.md"), "w").write("\n".join(o))
