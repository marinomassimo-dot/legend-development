#!/usr/bin/env python3
"""ADV-455 part 2b: enumerate every combination of the conditions that A1 section A7 names, apply (a) the ordered
procedure of A7 read literally and (b) each outcome's own header condition from the A7 table read literally, and report
gaps (a combination for which the ordered procedure has no branch and only the catch-all remains), overlaps of the
table headers (resolved only by the order), and disagreements between the two.
Own script, written from the text of A1 only (the author's script was not opened).  python3 -I enumerate_outcomes_adv455.py"""
import itertools
from collections import Counter, defaultdict

VALID = [True, False]                                  # V1,V5,V6,AV1,AV2,tag swap all pass
AMOUNT = ["AT_WT", "LOW", "NOT_DETECTED", "NOT_SHOWN"]  # A5 amount label
SOL = ["PELLETED", "SOLUBLE", "NOT_SHOWN"]             # A5 solubility label
V3 = [True, False]                                     # V3a and V3b both passed
# confirmed shortfall of the added copy at ratios the product reaches (flags)
C12_IN = [True, False]     # ADVERSE CONFIRMED on Q1a, Q1b or Q2 inside the band
C3_IN = [True, False]      # ADVERSE CONFIRMED on Q3 inside the band
C_ABOVE = [True, False]    # ADVERSE CONFIRMED only above the band (on any statement)
# Q4 as a whole, and where D/U adverse sits relative to the product's confirmed shortfall
Q4 = ["EQUIV", "NOT_SHOWN", "ADV_SAME_STATEMENT", "ADV_OTHER_STATEMENT"]
# rows when nothing is confirmed
ROWS = ["ALL_EQUIV_ALL4", "ALL_EQUIV_REACHED_SOME", "ALL_EQUIV_REACHED_NONE", "SOME_NS_OR_SIGNAL"]


def ordered(valid, amount, sol, v3, c12, c3, cab, q4, rows):
    """A7 procedure, step by step. Returns (outcome, branch_note). 'FALLTHROUGH' marks no branch matched."""
    if not valid:
        return "X0", "step1"
    if amount == "NOT_DETECTED":
        return "X1", "step2"
    confirmed = c12 or c3 or cab
    # Step 3: confirmed shortfall "at a ratio the product reaches"; shortfall only above the band is "not placed here"
    in_band = c12 or c3
    if in_band:
        if q4 == "ADV_SAME_STATEMENT" or q4 == "NOT_SHOWN":
            return "X8", "step3"
        if q4 == "EQUIV":
            if c12:
                return "X4", "step3"
            return "X5", "step3"          # c3 only inside band (c12 False)
        return "FALLTHROUGH", "step3 confirmed in band, Q4 adverse on another statement: no branch"
    if cab:
        # confirmed only above the band: text says 'goes to X9'
        return "X9", "step3 above-band rule"
    # Step 4: no ADVERSE CONFIRMED
    if not v3:
        return "X7", "step4"
    if sol == "PELLETED":
        return "X6", "step4"
    if amount == "AT_WT" and sol == "SOLUBLE" and rows == "ALL_EQUIV_ALL4" and q4 == "EQUIV":
        return "X3", "step4"
    if amount == "LOW" and rows in ("ALL_EQUIV_ALL4", "ALL_EQUIV_REACHED_SOME", "ALL_EQUIV_REACHED_NONE") and q4 == "EQUIV":
        return "X2", "step4" + (" (vacuous: no ratio reached)" if rows == "ALL_EQUIV_REACHED_NONE" else "")
    return "X9", "step5"


def headers(valid, amount, sol, v3, c12, c3, cab, q4, rows):
    """The condition printed in each row of the A7 outcome table, read literally, independent of the order."""
    h = set()
    in_band = c12 or c3
    confirmed = c12 or c3 or cab
    if not valid:
        h.add("X0")
    if amount == "NOT_DETECTED":
        h.add("X1")
    if amount == "LOW" and rows != "SOME_NS_OR_SIGNAL" and q4 == "EQUIV" and v3 and not confirmed:
        h.add("X2")
    if amount == "AT_WT" and sol == "SOLUBLE" and rows == "ALL_EQUIV_ALL4" and q4 == "EQUIV" and v3 and not confirmed:
        h.add("X3")
    if c12 and q4 == "EQUIV":
        h.add("X4")
    if c3 and not c12 and q4 == "EQUIV":
        h.add("X5")
    if sol == "PELLETED" and not confirmed and v3:
        h.add("X6")
    if not confirmed and not v3:
        h.add("X7")
    if in_band and q4 in ("ADV_SAME_STATEMENT", "NOT_SHOWN"):
        h.add("X8")
    return h  # X9 is 'none of the above': added by the caller


tot = 0
out_count = Counter()
fall = []
vacuous = []
overlap_examples = defaultdict(list)
disagree = []
nohdr = []
for combo in itertools.product(VALID, AMOUNT, SOL, V3, C12_IN, C3_IN, C_ABOVE, Q4, ROWS):
    valid, amount, sol, v3, c12, c3, cab, q4, rows = combo
    # drop combinations that cannot occur by definition: a confirmed shortfall means rows are not all EQUIVALENT;
    # a non-confirmed combination has no meaning for D/U 'same statement' (no shortfall to share a statement with)
    confirmed = c12 or c3 or cab
    if confirmed and rows != "SOME_NS_OR_SIGNAL":
        continue
    if not confirmed and q4 == "ADV_SAME_STATEMENT":
        continue
    tot += 1
    o, note = ordered(*combo)
    out_count[o] += 1
    if o == "FALLTHROUGH":
        fall.append(combo)
    if "vacuous" in note:
        vacuous.append(combo)
    h = headers(*combo)
    hh = set(h)
    # X9 header: none of the above
    if not hh:
        hh = {"X9"}
    if len(hh) > 1:
        overlap_examples[tuple(sorted(hh))].append(combo)
    if o != "FALLTHROUGH" and o not in hh:
        disagree.append((combo, o, sorted(hh)))
    if o == "FALLTHROUGH":
        nohdr.append((combo, sorted(hh)))

print(f"combinations enumerated (after removing combinations that cannot occur by definition): {tot}")
print("ordered procedure, outcome counts:", dict(sorted(out_count.items())))
print(f"combinations with no branch in the ordered procedure (literal fall-through to the catch-all): {len(fall)}")
for c in fall[:8]:
    print("   FALLTHROUGH", c)
print(f"  table-header outcomes for these: {Counter(tuple(x[1]) for x in nohdr)}")
print(f"LOW product with no ratio reached mapped to X2 by vacuous truth: {len(vacuous)}")
for c in vacuous[:3]:
    print("   VACUOUS", c)
print("table-header overlaps (>1 row header satisfied; only the order separates them):")
for k, v in sorted(overlap_examples.items(), key=lambda kv: -len(kv[1])):
    print(f"   {k}: {len(v)} combinations; e.g. {v[0]}")
print(f"ordered result NOT among the table-header outcomes: {len(disagree)}")
for d in disagree[:10]:
    print("   DISAGREE", d)
