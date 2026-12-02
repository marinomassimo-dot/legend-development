#!/usr/bin/env python3
"""ADV-360 computations (SCI, 2026-12-02). Pure arithmetic on numbers printed in held sources or in the external report MDT_20.
No dose, no exposure, no occupancy-to-exposure mapping. Run: python3 -I compute_adv360.py
Every input is labelled with its source; the report's own numbers are used ONLY as the construction's inputs, never as evidence.
"""
import math

print("== C1. Breton 2021 (PMID 34634460), layer II/III pyramidal cells, printed text means (Fig. 4 text; event-level means, SD printed)")
# source: results text of 2.x; sEPSC amplitude S-CTL 23.3 +/- 12.0 pA, S-KO 24.7 +/- 13.6 pA; sIPSC amplitude 57.3 +/- 31.0 vs 27.5 +/- 19.4 pA;
# sIPSC frequency 10.3 +/- 11.5 vs 8.4 +/- 10.0 Hz (event-pooled summary; S-CTL = WT + HT combined)
for name, ctl, ko in [("sEPSC amplitude (pA)", 23.3, 24.7), ("sIPSC amplitude (pA)", 57.3, 27.5), ("sIPSC frequency (Hz as printed)", 10.3, 8.4)]:
    print(f"  {name}: S-CTL {ctl} -> S-KO {ko}: change {100*(ko-ctl)/ctl:+.1f} percent (report MDT_20 inputs: EPSC +40, IPSC amplitude -40, IPSC frequency -40)")

print("\n== C2. Burst duty cycle, held rates vs the report's model")
rate_min, dur_s = 2.29, 0.66   # Breton, layer II/III: median rate 2.29 per minute [1.1-4.2], median duration 0.66 s [0.53-1.06]
f_hz = rate_min / 60.0
print(f"  held: {rate_min}/min = {f_hz:.4f} Hz; x {dur_s} s = duty cycle {100*f_hz*dur_s:.1f} percent")
print(f"  Supplementary Table S1 baseline reported by ADV-348 as 0.84 per minute: {0.84/60:.4f} Hz, duty {100*0.84/60*dur_s:.1f} percent")
print(f"  report model: 0.75 Hz (and 'duty cycle 17 percent at E close to 1'); ratio model/held = {0.75/f_hz:.0f}x (main text) or {0.75/(0.84/60):.0f}x (Table S1 rate)")

print("\n== C3. Jahr-Stevens Mg block relief, [Mg]=1 mM, B(V)=1/(1+[Mg]/3.57*exp(-0.062 V)), V in mV")
def unblock(v, mg=1.0):
    return 1.0 / (1.0 + mg / 3.57 * math.exp(-0.062 * v))
for label, v0, v1 in [("report: -72 -> -65 mV", -72, -65),
                      ("held Breton Table 1 means, pyramidal S-WT -> S-KO: -79.25 -> -73.62", -79.25, -73.62),
                      ("held, bracket low (WT -79.25-1.99 -> KO -73.62+1.36)", -79.25 - 1.99, -73.62 + 1.36),
                      ("held, bracket high (WT -79.25+1.99 -> KO -73.62-1.36)", -79.25 + 1.99, -73.62 - 1.36),
                      ("held S-HT -75.51 vs S-WT -79.25", -79.25, -75.51)]:
    a, b = unblock(v0), unblock(v1)
    print(f"  {label}: unblocked {100*a:.2f} -> {100*b:.2f} percent, fold {b/a:.2f}")

print("\n== C4. Memantine subunit preference in 1 mM Mg2+ (IC50 ratios only, no concentration carried)")
sets = {
    "report MDT_20 (no PMID given): 2C 2.0, 2D 2.4, 2B 6.0, 2A 7.0 uM": (2.0, 2.4, 6.0, 7.0),
    "held Kotermanski and Johnson 2009 (PMID 19261873; HEK293T, -66 mV): 2C 1.61, 2D 1.76, 2B 10.4, 2A 13.4 uM": (1.61, 1.76, 10.4, 13.4),
}
for k, (c, d, b, a) in sets.items():
    print(f"  {k}: 2B/2C {b/c:.1f}, 2B/2D {b/d:.1f}, 2A/2C {a/c:.1f}, 2A/2D {a/d:.1f}")
print(f"  held Yi (PMID 31541561; oocytes, -60 mV, 1 mM Mg): B/B 8.9 vs D/D 0.8 uM: ratio {8.9/0.8:.1f}")

print("\n== C5. Potency and ceiling of radiprodil: report vs held primary table (Banke 2025, PMID 40994429, Table 1; oocytes, rat unless stated)")
print(f"  IC50 used by the report 5 nM; held GluN1-1a/2B 26 nM (rat), 29 nM (human), 130 nM (rat GluN1-1b): fold {26/5:.1f}, {29/5:.1f}, {130/5:.0f} (potency fold only; no exposure derived)")
print("  maximum inhibition: report assumes 'full efficacy' (1.0) at di-GluN2B; held 82 +/- 9 percent (rat, n=16), 91 +/- 1.0 (human, n=13)")
print(f"  triheteromer 2A/2B maximum 45 +/- 10 percent (n=8): relative to di-GluN2B 82 = {45/82:.2f}; relative to human 91 = {45/91:.2f}; report default 0.25, sweep 0.00-0.50")

print("\n== C6. Re-reading the report's own threshold table with the measured ceiling entered (arithmetic on a CONSTRUCTION; model code and parameters not supplied: NOT re-simulated)")
# report threshold: required pyramidal drive loss for 80 percent suppression: PV 0 percent -> 45; PV 5-25 -> 50; PV 30-40 -> 55; PV 45-50 -> 55-60
def required(pv):
    """report table: PV 0 -> 45; 5-25 -> 50; 30-40 -> 55; 45-50 -> 55-60. Gaps (0-5, 25-30, 40-45) return the bracketing range."""
    if pv == 0: return (45, 45)
    if pv < 5: return (45, 50)
    if pv <= 25: return (50, 50)
    if pv < 30: return (50, 55)
    if pv <= 40: return (55, 55)
    return (55, 60)
ops = {"2 months": (58.8, 30.5), "6 months": (50.7, 18.3)}
for age, (py, pv) in ops.items():
    lo, hi = required(pv)
    print(f"  {age}: report operating point pyramidal {py} / PV {pv}; required {lo}-{hi}; unscaled margin {py-hi:+.1f} to {py-lo:+.1f}")
    for lab, sc in [("scaled by measured rat ceiling 0.82", 0.82), ("scaled by measured human ceiling 0.91", 0.91)]:
        py2, pv2 = py * sc, pv * sc
        lo2, hi2 = required(pv2)
        print(f"      {lab}: {py2:.1f} / {pv2:.1f}; required {lo2}-{hi2} -> margin {py2-hi2:+.1f} to {py2-lo2:+.1f} points")
print("  (the scaling is applied to both cell types because the report puts the diheteromeric part at efficacy 1.0; triheteromer parts are not rescaled here)")

print("\n== C7. Replicate unit of the report's statistics")
print("  'wild type 0.00 Hz versus Wwox-KO 0.75 +/- 0.01 Hz, t = 181.0, d = 73.9, n = 12 seeds per genotype': the replicate is a simulation seed, not an animal or a slice; the statistic measures numerical noise of one parameter set")
# check d from printed numbers: pooled sd ~ 0.01 -> d = 0.75/0.01 = 75 (SEM vs SD ambiguity); t for n=12 each: d*sqrt(n/2)
for sd in (0.01,):
    d = 0.75 / sd
    print(f"  d from printed mean/spread with spread read as SD: {d:.1f}; t = d*sqrt(6) = {d*math.sqrt(6):.1f} (printed t = 181.0 and d = 73.9 are consistent with SD about {0.75/73.9:.4f})")
