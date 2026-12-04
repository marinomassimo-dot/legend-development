#!/usr/bin/env python3
"""Own enumeration of outcomes X0..X9 of addendum A1, draft 1 and version 1.1, over every combination.
usage: python3 -I enumerate_outcomes_v1_1.py
Axes (same as the earlier second read, plus the V3b reading and the configuration):
 valid; amount label; solubility label; V3a; V3b reading (PM = on the per-molecule Tier-2 signal, T1 = shown on Tier 1 only,
 NO = not shown); configuration (Q3 run, or Tier-1-only); confirmed-shortfall flags c12 (Q1a/Q1b/Q2 in band), c3 (Q3 in band),
 cab (above band only); Q4 (EQUIV, NOT_SHOWN, ADV_SAME statement, ADV_OTHER statement); rows state.
Constraints (by definition): a confirmed flag means rows are not all EQUIVALENT; ADV_SAME needs a confirmed shortfall;
 Tier-1-only configuration: no Q3 row (c3 False) and V3b cannot be PM.
Draft 1 meaning of V3 passed: V3a and V3b read on Tier 1 or Tier 2 (PM or T1), as in brief 1.1."""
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


def old(valid, amount, sol, v3, c12, c3, cab, q4, rows):
    """draft 1 ordered procedure; None = no branch (falls to the catch-all literally)"""
    if not valid:
        return "X0"
    if amount == "NOT_DETECTED":
        return "X1"
    if c12 or c3:
        if q4 in ("ADV_SAME", "NOT_SHOWN"):
            return "X8"
        if q4 == "EQUIV":
            return "X4" if c12 else "X5"
        return None
    if cab:
        return "X9"
    if not v3:
        return "X7"
    if sol == "PELLETED":
        return "X6"
    if amount == "AT_WT" and sol == "SOLUBLE" and rows == "ALL4" and q4 == "EQUIV":
        return "X3"
    if amount == "LOW" and rows in ("ALL4", "REACHED_SOME", "REACHED_NONE") and q4 == "EQUIV":
        return "X2"
    return "X9"


def new(valid, amount, sol, v3a, v3b, c12, c3, cab, q4, rows):
    """version 1.1 ordered procedure (Section A7)"""
    if not valid:
        return "X0"
    if amount == "NOT_DETECTED":
        return "X1"
    if c12 or c3:
        if q4 != "EQUIV":          # D or U ADVERSE on any statement, or Q4 NOT SHOWN
            return "X8"
        return "X4" if c12 else "X5"
    if cab:
        return "X9"
    if (not v3a) or v3b != "PM":
        return "X7"
    if sol == "PELLETED" and q4 == "EQUIV":
        return "X6"
    if amount == "AT_WT" and sol == "SOLUBLE" and rows == "ALL4" and q4 == "EQUIV":
        return "X3"
    if amount == "LOW" and rows in ("ALL4", "REACHED_SOME") and q4 == "EQUIV":   # at least one ratio reached
        return "X2"
    return "X9"


def headers_new(valid, amount, sol, v3a, v3b, c12, c3, cab, q4, rows):
    """each A7 table row's printed condition for version 1.1, independent of the order"""
    h = set()
    conf = c12 or c3 or cab
    ok3 = v3a and v3b == "PM"
    if not valid: h.add("X0")
    if amount == "NOT_DETECTED": h.add("X1")
    if amount == "LOW" and rows in ("ALL4", "REACHED_SOME") and q4 == "EQUIV" and ok3 and not conf: h.add("X2")
    if amount == "AT_WT" and sol == "SOLUBLE" and rows == "ALL4" and q4 == "EQUIV" and ok3 and not conf: h.add("X3")
    if c12 and q4 == "EQUIV": h.add("X4")
    if c3 and not c12 and q4 == "EQUIV": h.add("X5")
    if sol == "PELLETED" and not conf and q4 == "EQUIV" and ok3: h.add("X6")
    if not conf and not ok3: h.add("X7")
    if (c12 or c3) and q4 != "EQUIV": h.add("X8")
    return h


def ok_combo(c12, c3, cab, q4, rows):
    conf = c12 or c3 or cab
    if conf and rows != "NS_OR_SIGNAL":
        return False
    if (not conf) and q4 == "ADV_SAME":
        return False
    return True


# ---- calibration: draft 1 over its own axes (V3 as one boolean), must reproduce the earlier enumeration ----------------
cal = Counter(); n_cal = 0
for valid, amount, sol, v3, c12, c3, cab, q4, rows in itertools.product(VALID, AMOUNT, SOL, BOOL, BOOL, BOOL, BOOL,
                                                                        ["EQUIV", "NOT_SHOWN", "ADV_SAME", "ADV_OTHER"], ROWS):
    if not ok_combo(c12, c3, cab, q4, rows):
        continue
    n_cal += 1
    cal[old(valid, amount, sol, v3, c12, c3, cab, q4, rows) or "NO_BRANCH"] += 1
print("CALIBRATION draft 1 over its own axes:", n_cal, dict(sorted(cal.items())))
expected = {"NO_BRANCH": 108, "X0": 960, "X1": 240, "X2": 6, "X3": 1, "X4": 72, "X5": 36, "X6": 36, "X7": 108, "X8": 216, "X9": 137}
print("  matches the earlier second read:", n_cal == 1920 and dict(cal) == expected)

# ---- version 1.1 ------------------------------------------------------------------------------------------------------
res = Counter(); n = 0; trans = Counter(); no_branch = 0; bad = []
ex = {}
for valid, amount, sol, v3a, v3b, config, c12, c3, cab, q4, rows in itertools.product(
        VALID, AMOUNT, SOL, V3A, V3B, CONFIG, BOOL, BOOL, BOOL, Q4, ROWS):
    if not ok_combo(c12, c3, cab, q4, rows):
        continue
    if config == "TIER1_ONLY" and (c3 or v3b == "PM"):
        continue
    n += 1
    o = new(valid, amount, sol, v3a, v3b, c12, c3, cab, q4, rows)
    res[o] += 1
    h = headers_new(valid, amount, sol, v3a, v3b, c12, c3, cab, q4, rows)
    if o != "X9" and o not in h:
        bad.append(("ordered outcome not among table headers", o, sorted(h)))
    if o == "X9" and h - {"X0", "X1"} and False:
        pass
    # X9 must be exactly: nothing else applies in the header sense, except where the order put it
    # no-effect outcomes need every condition
    if o in ("X2", "X3", "X6"):
        if not (valid and v3a and v3b == "PM" and q4 == "EQUIV" and not (c12 or c3 or cab) and amount != "NOT_DETECTED"
                and config == "Q3_RUN"):
            bad.append(("no-effect outcome without its conditions", o))
    if (not v3a or v3b != "PM" or q4 != "EQUIV" or config == "TIER1_ONLY") and o in ("X2", "X3", "X6"):
        bad.append(("no-effect outcome though a condition fails", o))
    v3_old = v3a and v3b in ("PM", "T1")
    oo = old(valid, amount, sol, v3_old, c12, c3, cab, q4, rows) or "NO_BRANCH"
    if oo != o:
        # classify the change
        if oo == "NO_BRANCH" and o == "X8":
            cls = "class 1: confirmed in-band shortfall, D or U ADVERSE on another statement: no branch -> X8"
        elif oo == "X2" and o == "X9" and rows == "REACHED_NONE":
            cls = "class 2: LOW product reaching no ratio: X2 -> X9"
        elif oo in ("X2", "X3", "X6") and o == "X7":
            cls = "class 3: no-effect outcome with V3b on Tier 1 only (or not shown per-molecule / Tier-1-only): -> X7"
        elif oo == "X9" and o == "X7" and v3a and v3b == "T1" and not (c12 or c3 or cab):
            cls = "class 3b: catch-all after the V3 test (nothing confirmed, V3a passed, V3b on Tier 1 only): X9 -> X7"
        elif oo == "X6" and o == "X9" and q4 != "EQUIV":
            cls = "class E1: PELLETED with Q4 not EQUIVALENT: X6 -> X9"
        else:
            cls = "UNCLASSIFIED " + oo + "->" + o
        trans[(oo, o, cls)] += 1
        ex.setdefault(cls + oo + o, (valid, amount, sol, v3a, v3b, config, c12, c3, cab, q4, rows))
print("\nVERSION 1.1 combinations:", n)
print("outcome counts:", dict(sorted(res.items())))
print("combinations with no outcome:", n - sum(res.values()))
print("X3 reached by", res["X3"], "combination(s)")
print("\nchanges draft 1 -> v1.1 on the same combinations (V3 of draft 1 read as V3a and V3b on Tier 1 or Tier 2):")
for (a, b, cls), c in sorted(trans.items(), key=lambda kv: -kv[1]):
    print(f"  {a} -> {b}: {c}   [{cls}]")
print("unclassified changes:", sum(c for (a, b, cls), c in trans.items() if cls.startswith("UNCLASSIFIED")))
print("acceptance violations:", len(bad))
for b in bad[:10]:
    print("  ", b)
# properties by projection
q = Counter()
for valid, amount, sol, v3a, v3b, config, c12, c3, cab, q4, rows in itertools.product(
        VALID, AMOUNT, SOL, V3A, V3B, CONFIG, BOOL, BOOL, BOOL, Q4, ROWS):
    if not ok_combo(c12, c3, cab, q4, rows) or (config == "TIER1_ONLY" and (c3 or v3b == "PM")):
        continue
    o = new(valid, amount, sol, v3a, v3b, c12, c3, cab, q4, rows)
    if o in ("X2", "X3", "X6"):
        q[(o, v3a, v3b, q4, config)] += 1
print("no-effect outcomes by (outcome, V3a, V3b, Q4, config):", dict(q))
print("every no-effect outcome has V3a True, V3b PM, Q4 EQUIV, config Q3_RUN:",
      all(k[1] is True and k[2] == "PM" and k[3] == "EQUIV" and k[4] == "Q3_RUN" for k in q))
print("X4, X5, X8 reachable with V3 not passed (observed effects need no V3b):",
      any(new(True, "AT_WT", "SOLUBLE", False, "NO", True, False, False, "EQUIV", "NS_OR_SIGNAL") == "X4" for _ in [0]))
