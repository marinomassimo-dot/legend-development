"""ADV-407 design table. numpy only (no scipy). Every input is either printed in the source
paper (PMID 42909904, held manifest) or an assumption labelled A1..A6 below. Run: python3 -I design_table_adv407.py
Writes nothing; prints the table that is saved as design_table_adv407.txt.
"""
import math
import numpy as np

# ---- printed inputs (source: Lucas-Clarke 2026, PMID 42909904, held manifest and dossier) ----
CHI2_WWOX_LIFESPAN = 30.76      # Fig 1B, neuronal Wwox knockdown vs control, no amyloid, females, log-rank chi-square
N_ARMS_LIFESPAN = (91, 105)     # flies per genotype printed as a range (Fig 1B)
MEDIAN_CTRL, MEDIAN_KD = 57.0, 42.0   # days, as printed in the text for Fig 1B
VIAL_MAX = 10                   # Methods: vials of n < 11 flies
T_CLIMB = 5.198                 # Fig 5E day-28 t (multiple comparison; which contrast is not stated in the held notes)
CLIMB_MEANS_D28 = (1.6, 0.5, 2.6)   # cm, read from the plot (approximate): control, Wwox KD, Wwox KD + Ldh RNAi
VIALS_CLIMB = (4, 6)            # N vials per arm printed as a range

Z_A, Z_B = 1.959964, 0.841621   # two-sided 0.05, power 0.80


def betacf(a, b, x):
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
    h = d
    for m in range(1, 300):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d; d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
        c = 1.0 + aa / c; c = c if abs(c) > 1e-300 else 1e-300
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d; d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
        c = 1.0 + aa / c; c = c if abs(c) > 1e-300 else 1e-300
        de = d * c
        h *= de
        if abs(de - 1.0) < 1e-12:
            break
    return h


def betainc(a, b, x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x))
    if x < (a + 1) / (a + b + 2):
        return bt * betacf(a, b, x) / a
    return 1 - bt * betacf(b, a, 1 - x) / b


def t_cdf(t, df):
    x = df / (df + t * t)
    p = 0.5 * betainc(df / 2.0, 0.5, x)
    return 1 - p if t > 0 else p


def t_q(p, df):
    lo, hi = 0.0, 50.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if t_cdf(mid, df) < p: lo = mid
        else: hi = mid
    return (lo + hi) / 2


def power_interaction_t(n, sd, delta, reps=40000, seed=7):
    """MC power, 2x2, n units per arm, interaction contrast of cell means, pooled-variance t test."""
    rng = np.random.default_rng(seed)
    df = 4 * (n - 1)
    tc = t_q(0.975, df)
    x = rng.normal(0, sd, (reps, 4, n))
    x[:, 3, :] += delta                      # only the double cell carries the contrast
    m = x.mean(2)
    s2 = x.var(2, ddof=1).mean(1)
    c = m[:, 3] - m[:, 2] - m[:, 1] + m[:, 0]
    se = np.sqrt(s2 * 4.0 / n)
    return float(np.mean(np.abs(c / se) > tc))


def n_for_power_interaction(sd, delta, target=0.80):
    for n in range(3, 400):
        if power_interaction_t(n, sd, delta, reps=6000) >= target:
            return n
    return None


print("ADV-407 design table (hypotheses; not medical advice; genetic arms only; no compound anywhere)\n")

# ---- 1. what the source printed, in the units of the design ----
d_events = sum(N_ARMS_LIFESPAN)
ln_hr = math.sqrt(CHI2_WWOX_LIFESPAN * 4.0 / d_events)
print("1. Lifespan, Wwox knockdown vs control without amyloid (Fig 1B; females; replicate unit in the source = fly in a vial of <= 10)")
print(f"   printed: log-rank chi2 {CHI2_WWOX_LIFESPAN}, N {N_ARMS_LIFESPAN[0]} and {N_ARMS_LIFESPAN[1]} flies, medians {MEDIAN_CTRL:.0f} and {MEDIAN_KD:.0f} days")
print(f"   A1 (assumption): every fly dies (no censoring), so events d = {d_events}; log-rank approximation ln HR = sqrt(4*chi2/d)")
print(f"   implied ln HR = {ln_hr:.3f}; HR = {math.exp(ln_hr):.2f}")
ratio = MEDIAN_CTRL / MEDIAN_KD
shape = ln_hr / math.log(ratio)
print(f"   median ratio {ratio:.3f}; if both arms are Weibull with one shape k and a proportional-hazards shift, HR = ratio^k, so k = {shape:.2f}")
print("   (a shape near 2.6 is an ageing-type curve; the median ratio alone, 1.36, would understate the hazard ratio; this is why the scale of the interaction is pre-declared)\n")

# ---- 2. lifespan interaction, Cox on log-hazard, design effect for the vial ----
print("2. Lifespan 2 x 2 (Wwox knockdown x Ldh RNAi), interaction on the log-hazard scale")
print("   formula: SE(interaction) = 2/sqrt(n_eff) with n_eff = flies per arm / deff (4 equal arms, all die; exact for exponential, approximate for proportional hazards)")
print("   power 0.80, two-sided 0.05: n_eff = 4*(z_a+z_b)^2/delta^2; deff = 1 + (m-1)*rho, m = 10 flies per vial")
print("   A2 (assumption, no held source): rho (within-vial correlation of survival) = 0, 0.05 or 0.10")
print("   scenario delta = fraction of the Wwox effect (ln HR above) that Ldh RNAi removes in the knockdown arm and not in the control arm")
print(f"   {'fraction':>8} {'delta':>6} {'rho':>5} {'deff':>5} {'n_eff/arm':>9} {'flies/arm':>9} {'vials/arm':>9} {'flies total':>11}")
for frac in (1.0, 0.75, 0.5, 0.25):
    delta = frac * ln_hr
    n_eff = 4 * (Z_A + Z_B) ** 2 / delta ** 2
    for rho in (0.0, 0.05, 0.10):
        deff = 1 + (VIAL_MAX - 1) * rho
        flies = math.ceil(n_eff * deff)
        vials = math.ceil(flies / VIAL_MAX)
        print(f"   {frac:8.2f} {delta:6.3f} {rho:5.2f} {deff:5.2f} {n_eff:9.1f} {flies:9d} {vials:9d} {4*vials*VIAL_MAX:11d}")
print("   baseline gate (does the source effect reproduce in the control background): two arms, d total = 4*(z_a+z_b)^2/ln HR^2")
dg = 4 * (Z_A + Z_B) ** 2 / ln_hr ** 2
print(f"   events needed = {dg:.1f}, about {math.ceil(dg/2)} flies per arm before the vial effect (the 4-arm design contains this many times over)\n")

# ---- 3. Fig 5E repeated: climbing, vial as unit ----
sd_vial = (CLIMB_MEANS_D28[2] - CLIMB_MEANS_D28[1]) / (T_CLIMB * math.sqrt(2.0 / 5.0))
print("3. Fig 5E repeated with the missing arms (amyloid block, females, RING climbing at 4 s, vial of <= 10 as the unit)")
print(f"   printed: t = {T_CLIMB} at day 28, N = {VIALS_CLIMB[0]} to {VIALS_CLIMB[1]} vials per arm; plot means about {CLIMB_MEANS_D28} cm (control, Wwox KD, Wwox KD + Ldh RNAi)")
print(f"   A3 (assumption): the t belongs to the Wwox KD vs Wwox KD + Ldh RNAi contrast, 5 vials per arm, so the between-vial SD = diff/(t*sqrt(2/5)) = {sd_vial:.2f} cm (inference from one printed t and eye-read means; the pairing is not stated in the held notes)")
print("   interaction contrast delta in cm (Ldh RNAi effect in knockdown vials minus its effect in intact vials); MC power, 2 x 2, pooled-variance t, 40000 reps, seed 7")
print(f"   {'SD cm':>6} {'delta cm':>8} {'vials/arm for power 0.80':>26} {'power at 5 vials':>17} {'power at 8':>11}")
for sdm in (1.0, 1.5, 2.0):
    sd = sd_vial * sdm
    for delta in (1.0, 0.75):
        n = n_for_power_interaction(sd, delta)
        print(f"   {sd:6.2f} {delta:8.2f} {n!s:>26} {power_interaction_t(5, sd, delta):17.2f} {power_interaction_t(8, sd, delta):11.2f}   (SD x {sdm})")
print()

# ---- 4. head lactate pools ----
print("4. Head L-lactate (untargeted mass-spectrometry metabolomics in the source; pool of 10 heads as the unit; 5 pools per arm in the source)")
n = 5
t975 = t_q(0.975, 8); t80 = t_q(0.80, 8)
print(f"   no SD is transferred (the source plots SEM bars only). Break-even standardised difference, two arms, 5 pools each, 8 df: (t_.975 + t_.80) * sqrt(2/5) = ({t975:.3f} + {t80:.3f}) * 0.632 = {(t975+t80)*math.sqrt(2/5):.2f} SD of the log intensity")
t975 = t_q(0.975, 16); t80 = t_q(0.80, 16)
print(f"   2 x 2 interaction contrast, 5 pools per arm, 16 df: (t_.975 + t_.80) * 2/sqrt(5) = {(t975+t80)*2/math.sqrt(5):.2f} SD of the log intensity (normal-theory approximation)")
print("   figure-read means (Fig 5C, approximate): amyloid-free 5.0e5 and 3.5e5; amyloid 5.0e5 and 1.2e6 (control, knockdown); interaction on log2 = "
      f"{math.log2(1.2e6/5.0e5) - math.log2(3.5e5/5.0e5):.2f} from the figure-read means against a printed 1.30 (Table 4); the two are different quantities and are not reconciled here\n")

# ---- 5. counts of the design ----
print("5. Counts (planning values; the laboratory sets its own)")
for label, vials_arm in (("lifespan block A, 4 arms", 12), ("lifespan block A, 4 arms (rho 0.05, half effect)", 40)):
    print(f"   {label}: {vials_arm} vials/arm x {VIAL_MAX} flies = {vials_arm*VIAL_MAX} flies/arm; {4*vials_arm} vials; {4*vials_arm*VIAL_MAX} flies")
print("   A4 (assumption, Mendelian): in a cross of hairpin/TM3 x hairpin/TM3 the viable classes are A/B, A/TM3, TM3/B (TM3/TM3 assumed lethal), so A/B is 1/3 of viable progeny and females are 1/2: about 1 eclosed fly in 6 is a target-genotype female, so 120 target females per arm need about 720 eclosed flies per arm, collected over several days from many cross vials; no extra lethality of any hairpin combination is assumed (UNCONFIRMED)")
