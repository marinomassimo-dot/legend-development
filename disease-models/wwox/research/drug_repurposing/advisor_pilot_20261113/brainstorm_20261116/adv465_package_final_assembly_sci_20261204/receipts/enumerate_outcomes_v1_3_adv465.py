#!/usr/bin/env python3
"""ADV-465 (a): enumeration of the outcomes X0..X9 of addendum A1 over the ADV-458 / ADV-461 state space, versions 1.1, 1.2 (reproduced) and 1.3.
usage: python3 -I enumerate_outcomes_v1_3_adv465.py
State space and the v1.1 / v1.2 procedures: the ADV-461 script re-typed here (axes: valid; amount label; solubility label; V3a; V3b PM/T1/NO;
configuration; confirmed flags c12, c3, cab; Q4 four values; rows state ALL4 / REACHED_SOME / REACHED_NONE / NS_OR_SIGNAL).
v1.3 adds the two host rulings to the X6 step: at least one ratio reached (REACHED_NONE gives X9) and amount label not NOT SHOWN (NOT_SHOWN gives X9).
Checks: v1.1 equals the ADV-458 output, v1.2 equals the ADV-461 output, every combination in exactly one outcome, no no-effect outcome (X2, X3, X6)
without V3a, V3b per molecule, Q4 EQUIVALENT, a Q3 run and nothing confirmed; V3a and V3b per molecule counted per molecule (the axes are per product:
a combination is one product, so 'per molecule' is the V3b = PM axis); X6 and X9 counts; what moves between versions."""
import itertools
from collections import Counter

VALID = [True, False]
AMOUNT = ["AT_WT", "LOW", "NOT_DETECTED", "NOT_SHOWN"]
SOL = ["PELLETED", "SOLUBLE", "NOT_SHOWN"]
V3A = [True, False]
V3B = ["PM", "T1", "NO"]
CONFIG = ["Q3_RUN", "TIER1_ONLY"]
BOOL = [True, False]
Q4 = ["EQUIV", "NOT_SHOWN", "ADV_SAME", "ADV_OTHER"]
ROWS = ["ALL4", "REACHED_SOME", "REACHED_NONE", "NS_OR_SIGNAL"]


def proc(version, valid, amount, sol, v3a, v3b, c12, c3, cab, q4, rows):
    if not valid:
        return "X0"
    if amount == "NOT_DETECTED":
        return "X1"
    if c12 or c3:
        if q4 != "EQUIV":
            return "X8"
        return "X4" if c12 else "X5"
    if cab:
        return "X9"
    if (not v3a) or v3b != "PM":
        return "X7"
    if sol == "PELLETED" and q4 == "EQUIV":
        if version in ("v1.2", "v1.3") and rows == "NS_OR_SIGNAL":
            return "X9"
        if version == "v1.3" and (rows == "REACHED_NONE" or amount == "NOT_SHOWN"):
            return "X9"
        return "X6"
    if amount == "AT_WT" and sol == "SOLUBLE" and rows == "ALL4" and q4 == "EQUIV":
        return "X3"
    if amount == "LOW" and rows in ("ALL4", "REACHED_SOME") and q4 == "EQUIV":
        return "X2"
    return "X9"


def ok_combo(c12, c3, cab, q4, rows):
    conf = c12 or c3 or cab
    if conf and rows != "NS_OR_SIGNAL":
        return False
    if (not conf) and q4 == "ADV_SAME":
        return False
    return True


def space():
    for valid, amount, sol, v3a, v3b, config, c12, c3, cab, q4, rows in itertools.product(
            VALID, AMOUNT, SOL, V3A, V3B, CONFIG, BOOL, BOOL, BOOL, Q4, ROWS):
        if not ok_combo(c12, c3, cab, q4, rows):
            continue
        if config == "TIER1_ONLY" and (c3 or v3b == "PM"):
            continue
        yield (valid, amount, sol, v3a, v3b, config, c12, c3, cab, q4, rows)


def args(s):
    valid, amount, sol, v3a, v3b, config, c12, c3, cab, q4, rows = s
    return valid, amount, sol, v3a, v3b, c12, c3, cab, q4, rows


n = 0
cnt = {"v1.1": Counter(), "v1.2": Counter(), "v1.3": Counter()}
moved = Counter()
bad = []
x6_cells = Counter()
x6_to_x9_cells = Counter()
none_outcome = 0
noeffect = Counter()
for s in space():
    n += 1
    o = {v: proc(v, *args(s)) for v in cnt}
    for v in cnt:
        cnt[v][o[v]] += 1
        if o[v] is None:
            none_outcome += 1
    if o["v1.2"] != o["v1.3"]:
        moved[(o["v1.2"], o["v1.3"])] += 1
        x6_to_x9_cells[(s[1], s[10])] += 1
    if o["v1.3"] == "X6":
        x6_cells[(s[1], s[10])] += 1
    if o["v1.3"] in ("X2", "X3", "X6"):
        valid, amount, sol, v3a, v3b, config, c12, c3, cab, q4, rows = s
        noeffect[(o["v1.3"], v3a, v3b, q4, config)] += 1
        if not (valid and v3a and v3b == "PM" and q4 == "EQUIV" and not (c12 or c3 or cab) and amount != "NOT_DETECTED"
                and config == "Q3_RUN"):
            bad.append(("no-effect outcome without its conditions", o["v1.3"], s))
        if o["v1.3"] == "X6" and (rows in ("REACHED_NONE", "NS_OR_SIGNAL") or amount not in ("AT_WT", "LOW")):
            bad.append(("X6 outside its v1.3 conditions", s))

exp11 = {"X0": 4032, "X1": 1008, "X2": 4, "X3": 1, "X4": 288, "X5": 108, "X6": 12, "X7": 972, "X8": 1188, "X9": 451}
exp12 = {"X0": 4032, "X1": 1008, "X2": 4, "X3": 1, "X4": 288, "X5": 108, "X6": 9, "X7": 972, "X8": 1188, "X9": 454}
print("combinations:", n)
for v in cnt:
    print(f"version {v}:", dict(sorted(cnt[v].items())), "sum", sum(cnt[v].values()))
print("v1.1 equals the ADV-458 output:", dict(cnt["v1.1"]) == exp11, "; v1.2 equals the ADV-461 output:", dict(cnt["v1.2"]) == exp12, "; n == 8064:", n == 8064)
print("combinations with no outcome:", none_outcome, "; every combination in exactly one outcome in each version:", all(sum(c.values()) == n for c in cnt.values()))
print("\nchanges v1.2 -> v1.3 (outcome in v1.2, outcome in v1.3): count", dict(moved))
print("moved combinations by (amount label, rows state):", dict(sorted(x6_to_x9_cells.items())))
print("X6 of v1.3 by (amount label, rows state):", dict(sorted(x6_cells.items())))
print("X6 =", cnt["v1.3"]["X6"], "; X9 =", cnt["v1.3"]["X9"], "; any outcome other than X6 and X9 changed:",
      any(cnt["v1.3"][k] != cnt["v1.2"][k] for k in cnt["v1.3"] if k not in ("X6", "X9")))
print("X6 combinations in v1.3 with no ratio reached:", sum(v for (a, r), v in x6_cells.items() if r == "REACHED_NONE"),
      "; with amount NOT SHOWN:", sum(v for (a, r), v in x6_cells.items() if a == "NOT_SHOWN"))
print("acceptance violations (no-effect outcome without V3a, V3b per molecule, Q4 EQUIVALENT, Q3 run, nothing confirmed; X6 outside its v1.3 conditions):", len(bad))
for b in bad[:5]:
    print("  ", b)
print("no-effect outcomes by (outcome, V3a, V3b, Q4, config):", dict(sorted(noeffect.items())))
print("every no-effect outcome has V3a True, V3b PM, Q4 EQUIV, config Q3_RUN:",
      all(k[1] is True and k[2] == "PM" and k[3] == "EQUIV" and k[4] == "Q3_RUN" for k in noeffect))
# V3b 'per molecule' reading: V3b is evaluated per product (one product per combination); a molecule-level split is not in the state space.
