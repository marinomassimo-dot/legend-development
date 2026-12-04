"""ADV-438 independent recount of addendum v2 preparation counts.
Enumerates preparations explicitly from the design text (A2, A4, A5), not from the author's formulas.
Written BEFORE opening the author's recount_plate_v2.py. No dose/amount figure here."""
import csv
import sys

ROUTES = (1, 2)
CONDS = ("NMDdis", "ctrl")
REPS = 3


def round_preps(lines, route):
    return [(route, l, c, r) for l in lines for c in CONDS for r in range(REPS)]


four = ["parent", "edA", "edB", "mock"]
five = four + ["donor"]


def n_plate(lines):
    return sum(len(round_preps(lines, r)) for r in ROUTES)


def ext_clone_route(arm=True, baseline=True):
    # ARM ext: clone 3 NMDdis + 3 ctrl; parent 3 NMDdis + 3 ctrl.
    # BASELINE ext: clone 3 ctrl + parent 3 ctrl. Union = one round when both.
    s = set()
    if baseline:
        s |= {("clone", "ctrl", i) for i in range(3)} | {("parent", "ctrl", i) for i in range(3)}
    if arm:
        s |= {("clone", c, i) for c in CONDS for i in range(3)} | {("parent", c, i) for c in CONDS for i in range(3)}
    return len(s)


rows = []


def add(k, v, note=""):
    rows.append((k, v, note))


g0 = 3
add("gate0", g0)
add("round_4lines", len(round_preps(four, 1)))
add("round_5lines", len(round_preps(five, 1)))
add("plate_4", n_plate(four))
add("plate_5", n_plate(five))
add("plate_4+g0", n_plate(four) + g0)
add("plate_5+g0", n_plate(five) + g0)
add("ext_ARM+BASELINE_one_clone_route", ext_clone_route(True, True))
add("ext_ARM_only", ext_clone_route(True, False))
add("ext_BASELINE_only", ext_clone_route(False, True))
mx = 2 * 2 * ext_clone_route()
add("max_ext_no_sharing", mx)
mx_sh = 2 * (2 * 6 + 6)
add("max_ext_shared_parent_set", mx_sh, "text does not say whether sharing is allowed; 48 is the no-sharing ceiling")
add("total_4_max", n_plate(four) + g0 + mx)
add("total_5_max", n_plate(five) + g0 + mx)
cont = 2 * (6 + 6)
add("third_clone", cont)
add("second_mock", cont)
add("upper_bound_text_159", n_plate(five) + g0 + mx + 2 * cont)  # 111 + 48 = 159 uses two contingencies of 24
add("upper_bound_4lines_variant", n_plate(four) + g0 + mx + 2 * cont, "four-line base plus both contingencies")
add("third_clone_extended_both_routes", 2 * ext_clone_route(), "not priced in the text")
add("upper_bound_if_third_clone_extended", n_plate(five) + g0 + mx + 2 * cont + 2 * ext_clone_route())
add("mock_NMDdis_preps_two_rounds", 2 * REPS, "feed no call as written; savable, not an error")

w = csv.writer(sys.stdout, delimiter="\t")
w.writerow(["quantity", "value", "note"])
for r in rows:
    w.writerow(r)
