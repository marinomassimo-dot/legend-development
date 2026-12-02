"""ADV-368 step 3: block fraction against burst incidence, arithmetic on printed numbers (Breton 2021, PMID 34634460).
Run: python3 -I step3_block_fraction_replay.py     (stdlib only; no network; no drug dose or concentration is used or printed)

Printed or held inputs
  P  = 36/42      S-KO neocortical slices with spontaneous bursts (Results 2.1, Fig. 1 text; 24 mice)
  I0 = 2.29 or 0.84 bursts per minute: Results 2.1 (median inter-burst interval 26.2 s, 2.29 [1.1-4.2] per minute) or Supplementary Table S1 baseline (0.84 [0.57-1.53]; 119 bursts, 18 slices, 9 animals)
  s  = NMDAR-dependent fraction of the delayed evoked response, from the ADV-289 graph read of Supplementary Fig. S3C panel C
       (d-APV leaves 0.41 of baseline at 100 uA -> 0.59; 0.45-0.46 at 40-50 uA -> 0.54-0.55; floor-adjusted 0.7-0.8, exploratory)
  n5 = 5 slices in which d-APV eliminated bursts (Fig. 3C-D legend: 51 bursts, 5 slices, 3 animals)
Mappings (f = fraction of the NMDAR-dependent component blocked, 0..1; remaining delayed response R(f) = 1 - s f)
  G graded:    burst rate = I0 (1 - f)                      -> f_G(x) = x
  T threshold: slice i bursts iff D_i R(f) >= theta, ln D_i ~ Normal(mu, sigma); fraction bursting at baseline fixed to P;
               rate inside a bursting slice unchanged:  P(f) = Phi(z0 + ln(1 - s f)/sigma),  z0 = Phi^-1(P);  incidence = P(f)/P
Free parameters (named, not fitted): s, sigma, the proportionality between block of the evoked response and block of the burst-driving charge, whether the d-APV used is complete block.
"""
import math

def Phi(z): return 0.5 * (1 + math.erf(z / math.sqrt(2)))
def Phiinv(p):
    lo, hi = -10.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if Phi(mid) < p: lo = mid
        else: hi = mid
    return (lo + hi) / 2

P = 36 / 42
z0 = Phiinv(P)
S_VALUES = {"0.54 (S3C 40-50 uA)": 0.54, "0.59 (S3C 100 uA)": 0.59, "0.75 (floor-adjusted, exploratory)": 0.75}
X = [0.25, 0.50, 0.75, 0.90]
SIGMAS = [0.1, 0.2, 0.3, 0.4, 0.6]

def f_threshold(x, s, sigma):
    """block fraction giving a reduction x of incidence (fraction of bursting slices) under T; None if full block cannot reach it"""
    target = P * (1 - x)
    z = Phiinv(target)
    one_minus_sf = math.exp(sigma * (z - z0))
    f = (1 - one_minus_sf) / s
    return f if f <= 1.0 + 1e-12 else None

def p_at_full_block(s, sigma): return Phi(z0 + math.log(1 - s) / sigma)

def sigma_max(s, p_all_silent):
    """largest sigma for which P(all 5 slices silent at full block) = (1 - P(1))^5 >= p_all_silent"""
    lo, hi = 0.01, 3.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if (1 - p_at_full_block(s, mid)) ** 5 >= p_all_silent: lo = mid
        else: hi = mid
    return lo

print(f"z0 = Phi^-1(36/42) = {z0:.3f}")
print("\n(A) Bound on sigma from the printed d-APV result (5 of 5 slices silent), per s")
for k, s in S_VALUES.items():
    print(f"  s = {k}: sigma_max with P(5/5 silent) >= 0.5: {sigma_max(s, 0.5):.2f};  >= 0.05: {sigma_max(s, 0.05):.2f}")

print("\n(B) Block fraction f needed for a stated reduction x of burst incidence")
print("    G: f = x (independent of s, sigma and of the baseline rate). T: f from the formula, per s and sigma; '>1' = not reachable even with full block")
for k, s in S_VALUES.items():
    print(f"\n  s = {k}")
    print("   x      G     " + "   ".join(f"T(sig={sg})" for sg in SIGMAS))
    for x in X:
        cells = []
        for sg in SIGMAS:
            f = f_threshold(x, s, sg)
            cells.append("   >1    " if f is None else f"  {f:5.2f}   ")
        print(f"  {x:4.2f}  {x:5.2f} " + "".join(cells))

print("\n(C) Incidence implied at f = 0.3, 0.5, 0.7 (relative to baseline), s = 0.59")
s = 0.59
print("   f     G      " + "   ".join(f"T(sig={sg})" for sg in SIGMAS))
for f in (0.3, 0.5, 0.7):
    row = []
    for sg in SIGMAS:
        Pf = Phi(z0 + math.log(1 - s * f) / sg)
        row.append(f"  {Pf / P:5.2f}   ")
    print(f"  {f:3.1f}  {1 - f:5.2f} " + "".join(row))

print("\n(D) The baseline rate changes counts and observation time, never f (both rates shown)")
for name, I0 in (("Results 2.1, 2.29 per min", 2.29), ("Supplementary Table S1, 0.84 per min", 0.84)):
    print(f"  {name}: median inter-burst interval {60 / I0:5.1f} s")
    for x in X:
        print(f"     reduction {int(x * 100):2d}%: target rate {I0 * (1 - x):5.2f} per min (absolute change {I0 * x:4.2f}); "
              f"events expected in 10 min per slice: baseline {I0 * 10:5.1f} -> {I0 * (1 - x) * 10:5.1f}")
    print(f"     minutes of recording per slice and condition to expect 30 baseline events: {30 / I0:5.1f}")
print(f"  ratio of the two baseline rates: {2.29 / 0.84:.2f}")

print("\n(E) Same block f, different readouts (what separates G from T): at f = 0.5, s = 0.59")
for sg in SIGMAS:
    Pf = Phi(z0 + math.log(1 - s * 0.5) / sg)
    print(f"   T, sigma={sg}: fraction of baseline-bursting slices now silent {1 - Pf / P:5.2f}; rate in slices still bursting unchanged (ratio 1.00)")
print("   G: fraction silent 0.00 (until f = 1); rate ratio in every slice 0.50")
