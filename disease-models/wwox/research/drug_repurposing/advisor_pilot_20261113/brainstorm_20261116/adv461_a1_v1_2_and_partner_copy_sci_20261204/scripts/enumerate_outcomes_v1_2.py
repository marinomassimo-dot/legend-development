#!/usr/bin/env python3
"""ADV-461: own enumeration of outcomes X0..X9 of addendum A1, version 1.1 (reproduced) and version 1.2 (W2), over every combination.
usage: python3 -I enumerate_outcomes_v1_2.py
The state space and the version 1.1 ordered procedure are those of the ADV-458 script (axes: valid; amount label; solubility
label; V3a; V3b reading PM / T1 / NO; configuration; confirmed flags c12, c3, cab; Q4 four values; rows state), re-typed here.
Version 1.2 differs in one place only (W2, the ADV host's ruling): X6 requires every reached row EQUIVALENT, otherwise X9.
Rows states: ALL4 (all four ratios reached, all EQUIVALENT), REACHED_SOME (some ratios reached, all reached rows EQUIVALENT),
REACHED_NONE (no ratio reached), NS_OR_SIGNAL (some row NOT SHOWN or an unrepeated SIGNAL).
Then the acceptance checks (one outcome each; no X2, X3, X6 without V3a, V3b per molecule, Q4 EQUIVALENT) and the E-local /
E-hidden observables of the predictions file."""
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
    """ordered procedure of Section A7; version 'v1.1' or 'v1.2'"""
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
        if version == "v1.2" and rows == "NS_OR_SIGNAL":      # W2: every reached row EQUIVALENT, else X9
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
c11, c12cnt = Counter(), Counter()
moved = Counter()
moved_examples = []
bad = []
x6_rows = Counter()
no_outcome = 0
for s in space():
    n += 1
    o1 = proc("v1.1", *args(s))
    o2 = proc("v1.2", *args(s))
    c11[o1] += 1
    c12cnt[o2] += 1
    if o2 is None:
        no_outcome += 1
    if o1 != o2:
        moved[(o1, o2, s[10])] += 1
        moved_examples.append(s)
    if o2 in ("X2", "X3", "X6"):
        valid, amount, sol, v3a, v3b, config, c12, c3, cab, q4, rows = s
        if not (valid and v3a and v3b == "PM" and q4 == "EQUIV" and not (c12 or c3 or cab) and amount != "NOT_DETECTED"
                and config == "Q3_RUN"):
            bad.append(("no-effect outcome without its conditions", o2, s))
    if o2 == "X6":
        x6_rows[s[10]] += 1

exp11 = {"X0": 4032, "X1": 1008, "X2": 4, "X3": 1, "X4": 288, "X5": 108, "X6": 12, "X7": 972, "X8": 1188, "X9": 451}
print("combinations:", n)
print("version 1.1 reproduced:", dict(sorted(c11.items())), "-> equals the ADV-458 output:", dict(c11) == exp11 and n == 8064)
print("version 1.2:           ", dict(sorted(c12cnt.items())))
print("combinations with no outcome:", no_outcome, "; every combination in exactly one outcome (procedure is a function):", sum(c12cnt.values()) == n)
print("\nchanges v1.1 -> v1.2 (outcome in v1.1, outcome in v1.2, rows state): count")
for k, v in sorted(moved.items()):
    print("  ", k, v)
print("combinations that move X6 -> X9:", sum(v for (a, b, r), v in moved.items() if (a, b) == ("X6", "X9")))
print("any other change:", sum(v for (a, b, r), v in moved.items() if (a, b) != ("X6", "X9")))
print("E-local: every moved combination has rows NS_OR_SIGNAL and moves X6 -> X9:",
      all((a, b, r) == ("X6", "X9", "NS_OR_SIGNAL") for (a, b, r) in moved))
print("X6 of v1.2 by rows state:", dict(x6_rows), " (E-hidden: REACHED_NONE present ->", x6_rows["REACHED_NONE"] > 0, ")")
print("acceptance violations (no-effect outcome without V3a, V3b per molecule, Q4 EQUIVALENT, Q3 run, nothing confirmed):", len(bad))
for b in bad[:5]:
    print("  ", b)
q = Counter()
for s in space():
    o = proc("v1.2", *args(s))
    if o in ("X2", "X3", "X6"):
        q[(o, s[3], s[4], s[9], s[5])] += 1
print("no-effect outcomes by (outcome, V3a, V3b, Q4, config):", dict(sorted(q.items())))
print("every no-effect outcome has V3a True, V3b PM, Q4 EQUIV, config Q3_RUN:",
      all(k[1] is True and k[2] == "PM" and k[3] == "EQUIV" and k[4] == "Q3_RUN" for k in q))
# the variant of W2 that also closes the vacuous case (not applied; counted for ADV): X6 needs at least one ratio reached
alt = Counter()
for s in space():
    o = proc("v1.2", *args(s))
    if o == "X6" and s[10] == "REACHED_NONE":
        alt["X6->X9 if 'at least one ratio reached' were added"] += 1
print("not applied, for ADV:", dict(alt))
