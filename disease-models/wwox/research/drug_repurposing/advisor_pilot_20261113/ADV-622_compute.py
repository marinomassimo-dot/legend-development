#!/usr/bin/env python3
"""ADV-622 arithmetic: reach table and order rule for the NMD decision design.

Rerun: python3 -I ADV-622_compute.py
Inputs are family counts carried from ADV-619 (enlarged, 56 LoF/LoF families) and ADV-616 (42).
Nothing here is measured; outcomes are enumerated, not observed.
"""
from itertools import product
from math import sqrt

def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return 100 * p, 100 * (c - h), 100 * (c + h)

N56, N42 = 56, 42
NS56, NS42 = 19, 15           # any-allele nonsense families
# family counts per allele under three counting rules (see ADV-616 s6, ADV-619 s4.3 and table)
VARIANTS = {
    "main (ADV-619 table)":            {"R264": 7, "R54": 3, "C606": 4},
    "c606 merged (Saudi candidate)":   {"R264": 7, "R54": 3, "C606": 3},
    "lineage-collapsed":               {"R264": 3, "R54": 3, "C606": 2},
}
OUT = ("R", "D", "U")          # RETAINED, DEGRADED, UNINTERPRETABLE
RATIO = 1.5

def order(stop_sup, spl_sup):
    """Rule 2 of section 0. Returns 'stop', 'splice', 'tie->splice' or 'moot' (both zero)."""
    if stop_sup == 0 and spl_sup == 0:
        return "moot"
    if stop_sup >= RATIO * spl_sup and stop_sup > 0:
        return "stop"
    if spl_sup >= RATIO * stop_sup and spl_sup > 0:
        return "splice"
    return "tie->splice"

def supported(n, call):
    return n if call == "R" else 0

print("== 1. Stop-class floor and ceiling ==")
for name, k, n in (("ADV-619 enlarged", NS56, N56), ("ADV-616 original", NS42, N42)):
    print(f"any-allele nonsense, {name}: {k}/{n} = %.1f%% (%.1f-%.1f)" % wilson(k, n))
core56, core42 = 10, 8
print(f"recurrent core (R264*+R54*): {core56}/{N56} = %.1f%% (%.1f-%.1f);  ADV-616: {core42}/{N42} = %.1f%%" % (wilson(core56, N56) + (100 * core42 / N42,)))
print(f"open whatever the result: {NS56-core56}/{NS56} nonsense families = {NS56-core56}/{N56} of all = %.1f%% (%.1f-%.1f);  ADV-616 floor {NS42-core42}/{N42} = %.1f%%" % (wilson(NS56 - core56, N56) + (100 * (NS42 - core42) / N42,)))
print("  of the 9 open: position rule predicts 5 NMD-degraded (C248*, W288*, W44*, K297*, Y328*), 1 borderline (W335*, 51 nt), 3 last-exon retained (Q354*, G372*, W398*)")

print("\n== 2. Stop-class consequence of the two recurrent-allele calls (denominator 56; 19 nonsense families) ==")
print("R264*  R54*  | supported | lost-from-core | open (incl. 9 never-measured) | supported share of 56")
for a, b in product(OUT, OUT):
    sup = supported(7, a) + supported(3, b)
    lost = (7 if a == "D" else 0) + (3 if b == "D" else 0)
    opn = NS56 - sup - lost
    print(f"  {a}     {b}    |   {sup:2d}      |     {lost:2d}         |   {opn:2d}                         | %.1f%%" % (100 * sup / N56))

print("\n== 3. Order of routes: stage-1 pairs (R264* x c.606-1G>A), rule 2 of section 0 ==")
print("current order (RP-064): stop route reopened, splice route not reopened -> 'stop first'")
for vname, v in VARIANTS.items():
    flips = confirms = moot = 0
    rows = []
    for a, c in product(OUT, OUT):
        o = order(supported(v["R264"], a), supported(v["C606"], c))
        rows.append((a, c, o))
        if o == "moot":
            moot += 1
        elif o == "stop":
            confirms += 1
        else:
            flips += 1
    print(f"-- {vname}: R264*={v['R264']}, c.606-1G>A={v['C606']}: flips {flips}, confirms stop-first {confirms}, moot (both supported counts 0) {moot} of 9")
    print("   " + "; ".join(f"{a}/{c}:{o}" for a, c, o in rows))

print("\n== 4. Rule 3: can an allele's result change the order? (main counts) ==")
v = VARIANTS["main (ADV-619 table)"]
sizes = {"R264": v["R264"], "R54": v["R54"], "C606": v["C606"]}
def final_order(calls):
    s = supported(sizes["R264"], calls["R264"]) + supported(sizes["R54"], calls["R54"])
    p = supported(sizes["C606"], calls["C606"])
    return order(s, p)
for allele in sizes:
    others = [x for x in sizes if x != allele]
    can = False
    for oc in product(OUT, repeat=2):
        base = dict(zip(others, oc))
        res = set()
        for call in ("R", "D"):
            res.add(final_order({**base, allele: call}))
        if len(res) > 1:
            can = True
    print(f"  {allele}: result can change the order for some outcome of the others: {can}")
print("  after R264* RETAINED (7 supported): max splice supported =", sizes['C606'], "-> ratio %.2f -> splice allele cannot change the order" % (7 / sizes['C606']))
for a in ("D", "U"):
    cases = {}
    for b, c in product(OUT, OUT):
        cases[(b, c)] = order(supported(3, b), supported(sizes['C606'], c))
    print(f"  after R264*={a}: order depends on R54* and c.606 (R54* R, c606 not R -> {cases[('R','D')]}; c606 R, R54* R -> {cases[('R','R')]}; c606 R, R54* not R -> {cases[('D','R')]})")

print("\n== 5. Independent units (decision-level counts) ==")
for label, alleles in (("stage 1: R264* only", 1), ("stage 2a: + c.606-1G>A", 2), ("full: + R54*", 3)):
    lines = 2 * alleles + 3
    print(f"  {label}: {2*alleles} patient-derived family lines + 3 unrelated controls = {lines} lines; x3 independent preparations x2 conditions = {lines*3*2} preparations")
