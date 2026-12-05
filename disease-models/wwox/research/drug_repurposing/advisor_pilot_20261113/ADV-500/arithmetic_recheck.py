"""ADV-500 own arithmetic on printed source values (no value is read from a round file).

usage: python3 -I arithmetic_recheck.py
Inputs are typed from the sources named in the comments; every output line names its source row.
"""
import math

print("== Patnaik et al. (PMC7247704): printed group means, cortical neuron cultures, 7 days in vitro")
panels = {
    "Mecp2 total intersections (Fig. 4G)": (41.02, 42.25, 26.13, 38.74),  # WT veh, WT treated, mutant veh, mutant treated
    "Mecp2 total neurite length, um (Fig. 4I)": (455.7, 467.8, 279.6, 417.2),
    "Cdkl5 total intersections (Fig. 5G)": (45.51, 45.17, 37.18, 40.63),
    "Cdkl5 total neurite length, um (Fig. 5I)": (526.1, 514.7, 427.2, 478.1),
}
for k, (wv, wt, mv, mt) in panels.items():
    deficit = wv - mv
    c1 = (mt - mv) / deficit  # treated mutant against vehicle wild type
    c2 = ((mt - mv) - (wt - wv)) / deficit  # wild-type treatment change subtracted
    print(f"{k}: vehicle deficit {deficit:.2f}; fraction closed, treated mutant vs vehicle WT {100*c1:.0f}%; "
          f"with the WT treatment change subtracted {100*c2:.0f}%; treated mutant / vehicle WT {100*mt/wv:.0f}%")
print("TrkB-Fc, healthy hippocampal neurons, pERK1/2-positive fraction (Fig. 3G): vehicle 1.000, parent 1.862, "
      "vehicle+TrkB-Fc 1.000, parent+TrkB-Fc 1.291")
print("  remaining increment with TrkB-Fc:", round((1.291 - 1.0) / (1.862 - 1.0), 3))

print("== Kartalou et al. (PMC7734581): Fig. 3B fEPSP slope 45-60 min after tetanus, % of baseline")
wv, wt, av, at = 133.4, 116.8, 107.6, 135.9
print("APP/PS1 change with treatment", round(at - av, 1), "| WT change with treatment", round(wt - wv, 1),
      "| difference of differences", round((at - av) - (wt - wv), 1), "| treated APP/PS1 minus vehicle WT", round(at - wv, 1))

print("== Relutrigine arithmetic (hypothetical inputs; availability = 1/(1+exp((V-V1/2)/k)))")
V_wt, V_ko = -79.25, -73.62  # Breton et al. Table 1, layer 2/3 pyramidal resting potential, S-WT vs S-KO (mean)
print("shift", round(V_ko - V_wt, 2), "mV")
for label, vh, k in (("P14-15 (Mistry Table 4, F1.WT)", -58.2, 6.4), ("P21-24 (Mistry Table 4, F1.WT)", -65.2, 7.3)):
    for off in (0.0, -10.0):
        def a(v):
            return 1 / (1 + math.exp((v + off - vh) / k))
        print(f"{label}, common offset {off:+.0f} mV: availability {a(V_wt):.4f} -> {a(V_ko):.4f}, "
              f"relative loss {100*(1 - a(V_ko)/a(V_wt)):.1f}%")
print("late-to-peak ratio at constant absolute late charge: peak x0.8 ->", round(1 / 0.8, 3), "fold; peak x0.9 ->",
      round(1 / 0.9, 3), "fold")
print("== Berecki et al. (PMC11706276) Table 1, WT vs F1651C: persistent fraction ratio", round(4.86 / 1.06, 2),
      "| inactivation midpoint shift", round(-38.92 - (-51.70), 2), "mV | recovery time constant ratio",
      round(0.67 / 1.19, 2))
