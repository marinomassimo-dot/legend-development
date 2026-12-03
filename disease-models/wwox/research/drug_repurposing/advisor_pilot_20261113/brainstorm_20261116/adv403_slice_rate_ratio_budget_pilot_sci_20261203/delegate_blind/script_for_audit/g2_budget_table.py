"""ADV-403 G2: slice budget with the extra (last-step) window, per arm and in total, and which arms fall out under a cap.
stdlib only; run with  python3 -I g2_budget_table.py g3_rate_ratio_sim_output.txt [outfile]
Reads the G3 receipt for the bursting slices of the AMPAR arm (rule R3, joint), so no number is carried by hand.
Inputs (printed unless marked): 36 of 42 knockout slices burst, 24 mice (Breton 2021 Results 2.1; slice; mouse) -> 0.857, 1.75 per animal;
reference of 9 bursting slices per arm (addendum section 6, E1 rule at 70 percent silent, noise 0.10); window of 22 or 61 minutes for a
50 percent change at 2.29 or 0.84 events per minute (brief section 2.5; one window; the 'stabilisation' time of a drug is NOT counted: unmeasured);
verified shares v from the G1 receipt (0.68, 0.45 = per-slice P(g >= 0.9) at held means 94 and 89 percent, SD 8.7, ASSUMED normal).
Windows per slice are counted from the brief and addendum; where the washout is not stated the arm is counted as NOT washable (the addendum's own default).
"""
import sys
from math import ceil

P_BURST, M = 36 / 42, 1.75
OUT = []


def P(s=""):
    OUT.append(s)
    print(s)


def read_g3(path):
    d = {}
    for ln in open(path):
        p = [x.strip() for x in ln.split("|")]
        if len(p) >= 8 and p[0] in ("R1", "R2", "R3"):
            try:
                d[(p[0], int(p[1]), float(p[2]), float(p[3]))] = int(p[4])
            except ValueError:
                d[(p[0], int(p[1]), float(p[2]), float(p[3]))] = None
    return d


g3 = read_g3(sys.argv[1])
nA = g3.get(("R3", 50, 0.25, 0.0))
nB = g3.get(("R3", 50, 0.25, 0.5))
nC = g3.get(("R3", 20, 0.5, 0.5))
P(f"G3 receipt, rule R3 joint, bursting slices per arm: E=50 tau=0.25 rho=0: {nA}; rho=0.5: {nB}; E=20 tau=0.5 rho=0.5: {nC}")

# arm, tier, windows (without the extra window), extra window (1 or 0), is_ampar (verification share applies)
ARMS = [
    ("A1 time control (vehicle)", 1, 2, 0, False, 1),
    ("A2 complete NMDAR block (competitive, washable)", 1, 2, 0, False, 1),
    ("A3 AMPAR arm, g >= 0.9, then competitive antagonist as last step", 1, 2, 1, True, 1),
    ("A4 graded competitive block, one washable series slice (baseline, 3 levels, complete)", 2, 5, 0, False, 1),
    ("A5 GluN2B-class modulator at B = 0.5 (not washable)", 2, 2, 1, False, 1),
    ("A6 GluN2A-class inhibitor at B = 0.5 (washout not stated: counted not washable)", 2, 2, 1, False, 1),
    ("A7 AMPAR arm at g about 0.5 and 0.8 (2 arms)", 3, 2, 1, True, 2),
    ("A8 GABA-block alone", 4, 2, 0, False, 1),
    ("A9a GABA-block replicate of the AMPAR arm at g >= 0.9", 4, 2, 1, True, 1),
    ("A9b GABA-block replicate of the competitive block at B = 0.5 (washable; complete block counted as its own window)", 4, 3, 0, False, 1),
    ("A9c GABA-block replicates of the GluN2B and GluN2A arms (2 arms, not washable)", 4, 2, 1, False, 2),
    ("A10 release-reducing control (washout unmeasured: counted not washable)", 5, 2, 1, False, 1),
]


def cost(n_b, v, w, extra, mult, with_extra, W):
    cut = ceil(n_b / (P_BURST * v)) * mult
    wins = w + (extra if with_extra else 0)
    return cut, cut * wins * W / 60.0


P("\n## Per arm: knockout slices to cut and rig hours (upper bound: every cut slice runs all its windows; one window = 22 or 61 min)")
P("Columns: reference n_b = 9 bursting slices, v = 1 | the extra window removed vs added | AMPAR arms sized by G3 (R3 joint at E=50, tau=0.25, rho=0.5) and v = 0.68")
P("arm | tier | windows without / with the last-step window | cut slices (ref) | rig hours ref without extra, W=22 / 61 | with extra, W=22 / 61 | cut slices (AMPAR G3-sized, v=0.68) | rig hours with extra W=22 / 61")
tot = {k: [0, 0, 0, 0, 0, 0, 0] for k in range(1, 6)}
rows = []
for name, tier, w, ex, is_amp, mult in ARMS:
    c0, h0a = cost(9, 1, w, ex, mult, False, 22)
    _, h0b = cost(9, 1, w, ex, mult, False, 61)
    _, h1a = cost(9, 1, w, ex, mult, True, 22)
    _, h1b = cost(9, 1, w, ex, mult, True, 61)
    nb = nB if (is_amp and nB) else 9
    v = 0.68 if is_amp else 1
    c2, h2a = cost(nb, v, w, ex, mult, True, 22)
    _, h2b = cost(nb, v, w, ex, mult, True, 61)
    rows.append((name, tier, c0, c2, h0a, h0b, h1a, h1b, h2a, h2b))
    P(f"{name} | {tier} | {w} / {w + ex} | {c0} | {h0a:.1f} / {h0b:.1f} | {h1a:.1f} / {h1b:.1f} | {c2} | {h2a:.1f} / {h2b:.1f}")
    t = tot[tier]
    for i, x in enumerate((c0, c2, h0a, h0b, h1a, h1b)):
        t[i] += x
    t[6] += h2b

P("\n## Stage 1 of the addendum (A1, A2, A3: vehicle, complete NMDAR block, AMPAR arm at g >= 0.9), three variants")
for lab, nb, v in (("reference 9 bursting per arm, all slices verified", 9, 1.0), ("A3 sized by G3 (R3, E=50 tau=0.25 rho=0.5), v = 1", nB, 1.0),
                   ("A3 sized by G3, v = 0.68", nB, 0.68), ("A3 sized by G3, v = 0.45", nB, 0.45)):
    c1, c2 = ceil(9 / P_BURST), ceil(9 / P_BURST)
    c3 = ceil(nb / (P_BURST * v))
    tot_cut = c1 + c2 + c3
    h_no = (c1 * 2 + c2 * 2 + c3 * 2) * 22 / 60, (c1 * 2 + c2 * 2 + c3 * 2) * 61 / 60
    h_ex = (c1 * 2 + c2 * 2 + c3 * 3) * 22 / 60, (c1 * 2 + c2 * 2 + c3 * 3) * 61 / 60
    P(f"{lab}: cut A1 {c1}, A2 {c2}, A3 {c3}; total {tot_cut} slices, {ceil(tot_cut / M)} animals at 1.75; rig hours without the extra window {h_no[0]:.1f} / {h_no[1]:.1f}, with {h_ex[0]:.1f} / {h_ex[1]:.1f} (W = 22 / 61 min)")

P("\n## Cumulative budget in the proposed priority order (tier by tier), reference n_b = 9, extra window included; animals at 1.75 slices per animal, slices of different arms shared over animals")
cum_cut = cum_cut2 = 0
cum_h = [0, 0]
P("through tier | arms added | cumulative cut slices (ref) | animals (ref) | cumulative cut slices (AMPAR sized by G3, v=0.68) | animals | rig hours (G3-sized, W=22 / 61)")
for tier in range(1, 6):
    cum_cut += tot[tier][0]
    cum_cut2 += tot[tier][1]
    cum_h[0] += sum(r[8] for r in rows if r[1] == tier)
    cum_h[1] += sum(r[9] for r in rows if r[1] == tier)
    names = ", ".join(r[0].split()[0] for r in rows if r[1] == tier)
    P(f"{tier} | {names} | {cum_cut} | {ceil(cum_cut / M)} | {cum_cut2} | {ceil(cum_cut2 / M)} | {cum_h[0]:.0f} / {cum_h[1]:.0f}")

P("\n## Which arms fall out first under a cap on animals (priority order: tier 5 first out, then 4, 3, 2; tier 1 never)")
cum = 0
order = []
for tier in range(1, 6):
    for r in rows:
        if r[1] == tier:
            cum += r[3]
            order.append((r[0].split()[0], cum))
for cap in (19, 30, 45, 60, 90):
    kept = [a for a, c in order if ceil(c / M) <= cap]
    P(f"cap {cap} animals (G3-sized AMPAR arms, v = 0.68): kept {', '.join(kept)}; dropped {', '.join(a for a, c in order if ceil(c / M) > cap) or 'none'}")

if len(sys.argv) > 2:
    open(sys.argv[2], "w").write("\n".join(OUT) + "\n")
