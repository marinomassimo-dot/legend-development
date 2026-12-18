"""ADV-613 arithmetic. Inputs are (a) printed values of Breton 2021 (PMID 34634460, PMC8609180) text and Table 1,
(b) model-parameter ratios as stated in the bodies of MDT_32, MDT_42, MDT_44 (private; not copied), (c) the
report MDT_32's own extrusion sweep (model output used only as a lookup, not re-simulated).
No drug dose, concentration or exposure value is used or printed. Run: python3 -I compute_adv613.py"""
import math

print("== C1 printed Breton ratios (KO over control), layer II/III pyramidal cells, mouse, P13-P17 ==")
p = {
    "sEPSC amplitude (pA) CTL 23.3 KO 24.7": 24.7 / 23.3,
    "sEPSC frequency (Hz) CTL 9.9 KO 10.1": 10.1 / 9.9,
    "sIPSC amplitude (pA) CTL 57.3 KO 27.5": 27.5 / 57.3,
    "sIPSC frequency (Hz) CTL 10.3 KO 8.4": 8.4 / 10.3,
    "sag at -200 pA, Table 1 KO 2.57 / WT 1.18": 2.57 / 1.18,
    "post-inhibitory rebound, Table 1 KO 1.86 / WT 0.96": 1.86 / 0.96,
    "interneuron AP amplitude, Table 1 KO 45.03 / (WT+HT) 60.78": 45.03 / 60.78,
}
for k, v in p.items():
    print(f"  {k}: ratio {v:.3f} ({(v-1)*100:+.1f} percent)")
ipsc_amp, ipsc_freq = 27.5 / 57.3, 8.4 / 10.3
print("  printed inhibitory charge proxy (amp ratio x freq ratio):", round(ipsc_amp * ipsc_freq, 3))

print("\n== C2 resting potential, Table 1 pyramidal (mV) ==")
wt, ht, ko = -79.25, -75.51, -73.62
ctl = (13 * wt + 15 * ht) / 28
print("  KO minus WT:", round(ko - wt, 2), "| KO minus HT:", round(ko - ht, 2), "| pooled control (cell-weighted WT 13 + HT 15, my derivation):", round(ctl, 2), "-> KO minus pooled", round(ko - ctl, 2))
print("  MDT_32 model WT -65 KO -60: delta 5.0; absolute offsets above printed:", round(-65 - wt, 2), round(-60 - ko, 2))
print("  MDT_42 network -70 -> -65: delta 5.0; absolute offsets:", round(-70 - wt, 2), round(-65 - ko, 2))
print("  spike threshold, Table 1 pyramidal: WT -43.77 KO -41.32; MDT_32 model -45 -> shift to printed WT", round(-43.77 + 45, 2), "to printed KO", round(-41.32 + 45, 2), "mV")

print("\n== C3 central model inputs against printed (inhibitory side) ==")
fam = {
    "MDT_32 (single cell; GABA-A event amp 0.6x, interneuron event rate 0.6x)": (0.40, 0.40),
    "MDT_42 network (inhibitory amplitude 0.65; 36 percent of interneurons silenced)": (0.35, 0.36),
    "MDT_42 Monte Carlo midpoints (frequency loss 25-55, amplitude loss 20-50)": (0.35, 0.40),
    "MDT_44 network (GABA weight 1.6 -> 0.9; 45 percent release failure)": (1 - 0.9 / 1.6, 0.45),
}
print("  printed: amplitude loss", round((1 - ipsc_amp) * 100, 1), "percent; frequency loss", round((1 - ipsc_freq) * 100, 1), "percent")
for k, (al, fl) in fam.items():
    print(f"  {k}: amp loss {al*100:.1f} (printed minus model {((1-ipsc_amp)-al)*100:+.1f} pts); freq loss {fl*100:.1f} (model over printed x{fl/(1-ipsc_freq):.2f}); charge fold of control {(1-al)*(1-fl):.3f} against printed {ipsc_amp*ipsc_freq:.3f}")

print("\n== C4 MDT_42 phasic-charge arithmetic (the report's own identity Q = f x q) ==")
def shapley_f(lf, la):
    return 0.5 * (lf + lf * (1 - la))
for lf, la, lab in [(0.25, 0.35, "report low end"), (0.55, 0.35, "report high end"), (1 - ipsc_freq, 1 - ipsc_amp, "printed")]:
    tot = 1 - (1 - lf) * (1 - la)
    sf = shapley_f(lf, la)
    print(f"  {lab}: total loss {tot*100:.1f} pts; frequency share by symmetric decomposition {sf*100:.1f} pts = {sf/tot*100:.1f} percent; frequency-alone residual if charge per event were restored {lf*100:.1f} pts = {lf/tot*100:.1f} percent")
print("  report quoted 19.6 of 51.3 (38 percent) at its low end; recomputed symmetric value is 20.6 (40.2 percent)")
print("  gain needed to restore control charge: at printed baseline", round(1 / (ipsc_amp * ipsc_freq), 2), "; at the report median 0.325:", round(1 / 0.325, 2))

print("\n== C5 burst rate, MDT_44 network against Breton ==")
print("  model KO 1.33 per second =", round(1.33 * 60, 1), "per minute; printed 2.29 per minute (Results 2.1, layer II/III, 18 slices 9 animals for the interval fit): x", round(1.33 * 60 / 2.29, 1), "; against 0.84 per minute (Supplementary Table S1 as read by ADV-348/ADV-360, not opened here): x", round(1.33 * 60 / 0.84, 1))

print("\n== C6 MDT_32 margin lookup in the report's own extrusion sweep (not re-simulated) ==")
sweep = [(2, 10.98, 26.3), (4, 7.99, 14.8), (8, 5.37, 3.3), (15, 3.66, -2.2), (30, 2.51, -6.8), (60, 1.89, -9.0)]
for dm in (1.23, 3.68):
    m = 2.51 + dm
    # linear interpolation between sweep points ordered by margin
    pts = sorted([(mm, late) for _, mm, late in sweep])
    late = None
    for (m0, l0), (m1, l1) in zip(pts, pts[1:]):
        if m0 <= m <= m1:
            late = l0 + (m - m0) / (m1 - m0) * (l1 - l0)
    print(f"  threshold shift +{dm} mV -> margin {m:.2f} mV (from 2.51 at the reference, extrusion time constant 30 s) -> report's own sweep late suppression about {late:+.1f} percent (reference -6.8); sign change near 4.7 mV in its F4")

print("\n== C7 cell-level uncertainty IF the printed SDs were across cells (the text does not say: unit unstated) ==")
for name, m1, s1, n1, m2, s2, n2 in [("sIPSC frequency", 10.3, 11.5, 14, 8.4, 10.0, 9), ("sIPSC amplitude", 57.3, 31.0, 14, 27.5, 19.4, 9)]:
    se = math.sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)
    t = (m1 - m2) / se
    print(f"  {name}: difference {m1-m2:.1f}, SE {se:.2f}, t {t:.2f} (cells 14 control, 9 KO; Fig. 4 legend); hypothetical only")
