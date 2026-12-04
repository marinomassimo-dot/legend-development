#!/usr/bin/env python3
"""ADV-434: enumerate the independent preparations of the addendum v2 design from its structure.

Written 2026-12-04 from the design (lines, conditions, rounds), before the old counts of the
first addendum (48, 60) were reopened. It prints a table and a TSV; it reads no file.

Design of v2 (one round per route, every line in the round):
  gate 0       : 3 untreated parent preparations (before editing; not part of any round)
  round route r: for each line, two conditions (route r arm, route r control) x 3 preparations
  lines        : parent, edited clone A, edited clone B, mock-edited clone, [donor-edit line]
  L            : formed per round from the parent's 3 control-condition preparations of that round
  extension    : per clone and route called UNDECIDED on exactly one positive of three:
                 one new round of clone arm 3, clone control 3, parent arm 3, parent control 3
  no-RT        : one per independent preparation
"""
import csv
import sys

PREP_PER_CONDITION = 3
ROUTES = ("route 1", "route 2")
CONDITIONS_PER_ROUTE = ("arm", "control")
LINES_CORE = ("parent", "edited clone A", "edited clone B", "mock-edited clone")
LINE_DONOR = "donor-edit line"
EDITED_CLONES = ("edited clone A", "edited clone B")
GATE0 = 3
EXT_COMPONENTS = ("clone arm", "clone control", "parent arm", "parent control")


def core(lines):
    rows = []
    for route in ROUTES:
        for line in lines:
            for cond in CONDITIONS_PER_ROUTE:
                rows.append((route, line, cond, PREP_PER_CONDITION))
    return rows


def main():
    out = []
    c4 = core(LINES_CORE)
    c5 = core(LINES_CORE + (LINE_DONOR,))
    n4 = sum(r[3] for r in c4)
    n5 = sum(r[3] for r in c5)
    per_round_4 = {rt: sum(r[3] for r in c4 if r[0] == rt) for rt in ROUTES}
    per_round_5 = {rt: sum(r[3] for r in c5 if r[0] == rt) for rt in ROUTES}
    ext_one = len(EXT_COMPONENTS) * PREP_PER_CONDITION
    ext_cells = len(EDITED_CLONES) * len(ROUTES)
    ext_worst = ext_one * ext_cells
    l_values = len(ROUTES)
    parent_control_for_L = PREP_PER_CONDITION  # per round

    def add(q, v, note=""):
        out.append((q, v, note))

    add("core plate, 4 lines (no donor-edit line)", n4, f"per round {per_round_4}")
    add("core plate, 5 lines (with donor-edit line)", n5, f"per round {per_round_5}")
    add("gate 0 (untreated parent)", GATE0, "before editing")
    add("independent preparations, core + gate 0, 4 lines", n4 + GATE0)
    add("independent preparations, core + gate 0, 5 lines", n5 + GATE0)
    add("no-RT reactions, 4 lines (one per preparation)", n4 + GATE0)
    add("no-RT reactions, 5 lines (one per preparation)", n5 + GATE0)
    add("floors L formed (one per route round)", l_values,
        f"each from {parent_control_for_L} parent control-condition preparations of its round")
    add("one extension (one clone, one route)", ext_one, " + ".join(EXT_COMPONENTS))
    add("extension cells (clones x routes)", ext_cells)
    add("worst case extensions", ext_worst)
    add("worst case total, 5 lines, with gate 0", n5 + GATE0 + ext_worst)
    add("worst case total, 4 lines, with gate 0", n4 + GATE0 + ext_worst)
    # round 2 (cold read B1): BASELINE-only extension and the control 5 contingencies
    add("BASELINE-only extension (one clone, one route): clone control 3 + parent control 3", 2 * PREP_PER_CONDITION)
    per_added_line_per_route = 2 * PREP_PER_CONDITION + 2 * PREP_PER_CONDITION  # new line 2 conditions x3, parent set 2 x3 in the same round
    add("one added line (third clone or second mock-edited clone), per route", per_added_line_per_route)
    add("one added line, both routes", per_added_line_per_route * len(ROUTES))
    add("upper bound: five lines, gate 0, all extensions, third clone and second mock-edited clone (parent sets not shared)",
        n5 + GATE0 + ext_worst + 2 * per_added_line_per_route * len(ROUTES))
    # the staged order of the first version, enumerated for comparison (E1 test)
    # step 3: route 1 and control on parent, one edited clone, donor line = 3 lines x 2 x 3
    # step 4: route 1 and control on clone B and mock-edited (2 lines x 2 x 3); route 2 and control on all 5 lines (5 x 2 x 3)
    staged_core = 3 * 2 * 3 + 2 * 2 * 3 + 5 * 2 * 3
    add("first-version staged order, core harvest events", staged_core,
        "same total; but the parent control condition of route 2 and of the later route-1 clones sits in other harvests than the step-3 parent")
    parent_ctrl_rounds_first = 2  # step 3 (route 1 control) and step 4 (route 2 control): three each, never six in one round
    add("first-version: parent control-condition preparations available at step 1 / step 3 / after step 4",
        "0 / 3 / 6", "L defined on six of 'the first round' needs all six")
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["quantity", "value", "note"])
    for r in out:
        w.writerow(r)
    # consistency asserts
    assert n4 == 48 and n5 == 60, (n4, n5)
    assert per_round_5["route 1"] == per_round_5["route 2"] == 30


if __name__ == "__main__":
    main()
