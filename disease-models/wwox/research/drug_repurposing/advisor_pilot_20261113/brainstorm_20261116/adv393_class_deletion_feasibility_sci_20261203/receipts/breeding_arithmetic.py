"""ADV-393 breeding and animal-number arithmetic (stdlib only; run with python3 -I).

Every input is stated with its source. Nothing here is a measured Wwox result.
Assumptions are named ASSUMED and are meant to be replaced by the laboratory's own values.
"""
import math

# ---- inputs from held sources --------------------------------------------------
KO_BURST, KO_SLICES, KO_ANIMALS = 36, 42, 24      # Breton 2021 (PMID 34634460) Results 2.1; slice unit; mouse
HT_BURST, HT_SLICES = 4, 23                       # same paper, S-HT slices
SLICES_PER_ANIMAL = KO_SLICES / KO_ANIMALS        # 1.75, ADV-377 convention
P_REF = KO_BURST / KO_SLICES                      # 0.857
P_HI = 0.43                                       # ADV-387 O-PYR / O-INT threshold (>= half of reference)
P_LO = 0.17                                       # ADV-387 heterozygote-level ceiling (4/23 = 0.174)

# ---- ASSUMED values --------------------------------------------------------------
LITTER = {"low": 5, "mid": 6, "high": 8}          # ASSUMED weaned-or-alive pups per litter at P13-P17, C57BL/6 background
RHO = [0.0, 0.3, 0.6]                             # ASSUMED within-animal correlation of burst yes/no (unprinted); ADV-373 convention
Z_A, Z_B = 1.959964, 0.841621                     # two-sided alpha 0.05, power 0.80

def n_two_prop(p1, p2):
    """slices per group, independent slices, normal approximation, equal groups"""
    pbar = (p1 + p2) / 2
    num = (Z_A * math.sqrt(2 * pbar * (1 - pbar)) + Z_B * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return num / (p1 - p2) ** 2

print("== Mendelian fractions (unlinked loci, no sex or Cre-dosage effect) ==")
print("cross A  flox/flox x flox/+;Cre   -> flox/flox;Cre (class knockout) 1/4, flox/+;Cre 1/4, flox/flox 1/4, flox/+ 1/4")
print("cross B  flox/+ x flox/+;Cre      -> flox/flox;Cre 1/8, flox/+;Cre 1/4 (HT class), flox/flox 1/8, flox/+ 1/4, +/+;Cre 1/8, +/+ 1/8")
print("cross C  flox/flox x flox/flox;Cre (only if the class knockout adult is viable and fertile; NOT known) -> flox/flox;Cre 1/2")
print("Cre dosage: hemizygous Cre transmitted by the carrier parent = 1/2 of pups")

print("\n== Slices needed to separate two incidences (80 percent power, alpha 0.05, two-sided) ==")
n0 = n_two_prop(P_HI, P_LO)
print(f"separate {P_HI} from {P_LO}: {n0:.1f} slices per group if slices were independent")
for rho in RHO:
    de = 1 + (SLICES_PER_ANIMAL - 1) * rho
    n_sl = math.ceil(n0 * de)
    n_an = math.ceil(n_sl / SLICES_PER_ANIMAL)
    print(f"  rho {rho}: design effect {de:.3f}; slices {n_sl}; knockout-genotype animals {n_an}")
n1 = n_two_prop(P_REF, P_HI)
print(f"separate {P_REF:.3f} (pan-neuronal reference) from {P_HI}: {n1:.1f} slices per group independent")
for rho in RHO:
    de = 1 + (SLICES_PER_ANIMAL - 1) * rho
    n_sl = math.ceil(n1 * de)
    print(f"  rho {rho}: slices {n_sl}; animals {math.ceil(n_sl / SLICES_PER_ANIMAL)}")

print("\n== Pups to breed per arm: knockout animals needed / (genotype fraction) ==")
scen = [("cross A (1/4)", 0.25), ("cross B (1/8)", 0.125), ("cross C (1/2)", 0.5)]
for label, frac in scen:
    for rho in RHO:
        de = 1 + (SLICES_PER_ANIMAL - 1) * rho
        n_an = math.ceil(math.ceil(n0 * de) / SLICES_PER_ANIMAL)
        pups = math.ceil(n_an / frac)
        row = []
        for k, lit in LITTER.items():
            row.append(f"{k} litter {lit}: {math.ceil(pups / lit)} litters")
        print(f"{label}, rho {rho}: knockout animals {n_an}, pups born {pups}; " + "; ".join(row))

print("\n== Arms of the optional class-selective experiment (animals at the middle case rho 0.3) ==")
de = 1 + (SLICES_PER_ANIMAL - 1) * 0.3
a_cls = math.ceil(math.ceil(n0 * de) / SLICES_PER_ANIMAL)
a_ref_bridge = math.ceil(math.ceil(n1 * de) / SLICES_PER_ANIMAL)
print(f"per class arm (Emx1-class or pan-GABAergic) knockout animals: {a_cls}")
print(f"bridging reference arm (Syn1-Cre x the JAX flox allele; must reproduce {KO_BURST}/{KO_SLICES}): {a_ref_bridge} animals if it is to separate the reference from 0.43")
print("controls: Cre-negative flox/flox littermates come free from cross A (1/4 of pups); HT class (flox/+;Cre) 1/4 of pups; not separately sized here")
tot = 2 * a_cls + a_ref_bridge
print(f"two class arms + bridging arm knockout animals: {tot} (cross A pups: {tot * 4}, at litter 6: {math.ceil(tot * 4 / 6)} litters)")
print("Each added class arm (PV-class, SST-class) adds", a_cls, "knockout animals,", a_cls * 4, "pups at cross A")

print("\n== Timeline (weeks), ASSUMED mouse biology: gestation 3, weaning 3, breeder maturity 8 from birth ==")
for lo_hi, cryo in (("short", 12), ("long", 16)):
    t_arrive = cryo                                  # JAX cryorecovery page: typically 12-16 weeks
    t_g1_born = t_arrive + 3                         # flox carriers x flox/+ or x Cre line
    t_g1_mature = t_g1_born + 8
    t_g2_born = t_g1_mature + 3                      # flox/flox x flox/+;Cre -> class knockouts
    t_slice = t_g2_born + 2                          # P13-P17 is about 2 weeks from birth
    print(f"{lo_hi}: carriers arrive week {t_arrive}; generation-1 pups born {t_g1_born}; mature {t_g1_mature}; "
          f"class knockouts born {t_g2_born}; first P13-P17 slice about week {t_slice} (about {t_slice/4.345:.1f} months)")
print("Generation count from the arriving carriers: 2 breeding generations (G1 = flox/flox and flox/+;Cre, G2 = class knockouts).")
print("Cre line live and orderable: runs in parallel, adds no time. Cryorecovery of the Cre line (Vgat-ires-Cre stock 016962) would be parallel to the flox cryorecovery.")
print("Syn1-Cre bridging arm uses the same G1 and G2 pups, so it adds animals, not generations.")
