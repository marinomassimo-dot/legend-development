#!/usr/bin/env python3
"""ADV-441 recompute of the joint-plan totals (SCI, 2026-12-04).

Written and run BEFORE reading the ADV-426 / ADV-434 / ADV-435 scripts. Inputs are the briefs' printed
rules only (replacement brief Sections 4 and 8; addendum A1 Sections 2.1 and 6; interference brief
version 1.1 Sections 4 and 8; the v1.2.1 sheet for the pup, slice and myelin rows). No animal, no
dose, no individual datum. Litters use exact fractions and round up once per brief.

Usage: python3 recompute_adv441.py [out.json]
"""
import json
import sys
from fractions import Fraction as F
from math import ceil

PUPS = 7                      # pups per litter (brief planning value)
F14 = F(1, 4)                 # null share at 1/4
FREQ = {"1/4": F14, "19.5 percent": F(195, 1000), "6.5 percent": F(65, 1000), "5.1 percent": F(51, 1000)}


def up(x):
    return int(ceil(x))


def litters_g(nulls, f=F14, loss=F(0)):
    return up(F(nulls) / (PUPS * f * (1 - loss)))


# ---------------------------------------------------------------- replacement row (REP S4, S8; A1 S2, S6)
AGES = [5, 10, 15, 20, 30]


def replacement(late_harvests=0, p20_null=False, vehicle_group=False, offgrid_new_ages=0, sham=False):
    """Return counted, scheduled nulls, wild types, and pool needs from the briefs' rules."""
    counted = 0
    sched_null = 0
    wt = 0
    # T-L and T-H: 4 counted per group, one spare at P20 and P30
    for _cls in ("L", "H"):
        for a in AGES:
            counted += 4
            sched_null += 5 if a in (20, 30) else 4
    t_sched_null = sched_null                 # injected nulls (22 + 22)
    # W: 3 per age
    wt = 3 * len(AGES)
    counted += wt
    # N: 3 at P5, P10, P15 (P20 only if counted by the arm)
    n_nulls = 3 * 3
    counted += n_nulls
    sched_null += n_nulls
    unin_nulls = n_nulls                      # uninjected nulls
    if p20_null:
        counted += 3
        sched_null += 3
        unin_nulls += 3
    # late arm: class H only, 4 counted + 1 spare per harvest, nulls left uninjected at birth
    counted += 4 * late_harvests
    sched_null += 5 * late_harvests
    unin_nulls += 5 * late_harvests
    if vehicle_group:
        counted += 4
        sched_null += 5
        unin_nulls += 5
    # off-grid: each new harvest age adds a wild-type group of 3 and a null group of 3
    wt += 3 * offgrid_new_ages
    counted += 6 * offgrid_new_ages
    sched_null += 3 * offgrid_new_ages
    unin_nulls += 3 * offgrid_new_ages
    if sham:
        counted += 6
    return dict(counted=counted, sched_null=sched_null, wt=wt, t_sched_null=t_sched_null,
                unin_nulls=unin_nulls, sham=sham)


def mode_r_litters(d, f=F14, loss=F(0)):
    # injected pups: every injected null needs 1/f pups; uninjected pool: wild types come at 1/4
    # (heterozygote cross), nulls at f; the pool is the larger of the two needs (brief: 60 pups for 15 W)
    inj = F(d["t_sched_null"]) / (f * (1 - loss))
    pool = max(F(d["wt"]) * 4, F(d["unin_nulls"]) / (f * (1 - loss)))
    total = inj + pool
    return up(total / PUPS), int(up(inj)), int(up(pool))


def build_rep():
    designs = {
        "R0 brief as printed": dict(),
        "R1 + T-H-late, two harvests, P20 null group counted (A on grid)": dict(late_harvests=2, p20_null=True),
        "R2 + T-H-late, one harvest, no P20 null group": dict(late_harvests=1),
        "R3 + T-H-late, one harvest, P20 null group kept": dict(late_harvests=1, p20_null=True),
        "R4 + T-H-late, two harvests off the age grid (two new ages)": dict(late_harvests=2, p20_null=True, offgrid_new_ages=2),
        "R5 = R1 + optional vehicle-injected null group at A (4 + 1 spare)": dict(late_harvests=2, p20_null=True, vehicle_group=True),
    }
    # note on R4: the addendum prices two NEW harvest ages in place of the grid ages; here P20 null group
    # is not separately added for off-grid, so recompute with p20_null False for R4 below
    designs["R4 + T-H-late, two harvests off the age grid (two new ages)"] = dict(late_harvests=2, offgrid_new_ages=2)
    out = {}
    for name, kw in designs.items():
        d = replacement(**kw)
        g = litters_g(d["sched_null"])
        r, inj, pool = mode_r_litters(d)
        out[name] = dict(
            counted=d["counted"], sched_null=d["sched_null"], wild_types=d["wt"],
            scheduled_plan_convention=d["sched_null"] + d["wt"],
            litters_G=g, litters_R=r, R_injected_pups=inj, R_uninjected_pool=pool,
            G_loss10=litters_g(d["sched_null"], loss=F(1, 10)), G_loss20=litters_g(d["sched_null"], loss=F(1, 5)),
            shared_line_G={k: litters_g(d["sched_null"], f) for k, f in FREQ.items()},
        )
        d6 = replacement(**{**kw, "sham": True})
        out[name]["counted_with_sham"] = d6["counted"]
    return out


# ---------------------------------------------------------------- programme Stage 1 sums
PUP_STAGE1 = 76
SLICE = [19, 33, 43, 58]
MYE_C, MYE_S = 24, 32
REP_BASE_C, REP_BASE_S = 64, 68


def sums(rep_c, rep_s, sham=False):
    rows = []
    for s in SLICE:
        c = PUP_STAGE1 + s + MYE_C + rep_c
        sc = PUP_STAGE1 + s + MYE_S + rep_s
        rows.append(dict(slice_animals=s, counted_only=c, scheduled=sc))
    return rows


# ---------------------------------------------------------------- shared null line (pup null Stage 2 = 24 knockouts)
def shared_line(rep_sched_null):
    out = {}
    for k, f in FREQ.items():
        pup = litters_g(24, f)
        rep = litters_g(rep_sched_null, f)
        out[k] = dict(pup=pup, replacement=rep, together=pup + rep)
    return out


# ---------------------------------------------------------------- sixth brief (interference test, brief v1.1)
def interference(k, kq=4):
    shared, per_allele = 11, 8
    qual = 12 * kq
    s1 = (shared + per_allele) * k
    s2 = (shared + 2 * per_allele) * k
    return dict(k=k, qualification_runs=kq, qualification_conditions=qual, stage1_P47T=s1, stage2_G372R_Q230P=s2,
                after_qualification=s1 + s2, total_conditions=qual + s1 + s2,
                independent_runs=kq + 2 * k, wells_at_two_per_condition=2 * (qual + s1 + s2),
                titration_conditions="5 levels x 3 harvest times, once before qualification (not in the sum)")


def interference_placement_note_basis(k=3):
    # the placement note (written on brief version 1): 3 qualification runs of 7, 13 and 18 per run
    return dict(k=k, qualification=3 * 7, stage1=13 * k, stage2=18 * k, total=3 * 7 + 13 * k + 18 * k)


# ---------------------------------------------------------------- RNA addendum row (structure as reproduced by ADV-438)
def rna_addendum(lines):
    per_route = lines * 2 * 3
    core = 2 * per_route
    gate0 = 3
    base = core + gate0
    ext_max_no_share, ext_shared = 48, 36
    third_clone, mock_clone = 24, 24
    return dict(lines=lines, core_two_routes=core, with_gate0=base,
                with_extension_up_to=base + ext_max_no_share, with_extension_shared_sets=base + ext_shared,
                plus_third_and_second_mock_clone=base + ext_max_no_share + third_clone + mock_clone,
                plus_third_clone_also_extended=base + ext_max_no_share + third_clone + mock_clone + 24)


def main():
    rep = build_rep()
    r0 = rep["R0 brief as printed"]
    r1 = rep["R1 + T-H-late, two harvests, P20 null group counted (A on grid)"]
    out = dict(
        replacement=rep,
        gate_outcomes={
            "POST-ONSET or LATE (arm run, ICV feasible at A)": "R1 row (or R2 to R5 by the funder's choice)",
            "GATE FAILED (PO-A) or ICV not feasible at A (PO-A2)": "R0 row (brief without the arm)",
            "observation step if no untreated-null record (outside the counted animals)": dict(
                nulls=6, litters_G=litters_g(6), litters_G_loss10=litters_g(6, loss=F(1, 10)),
                litters_G_loss20=litters_g(6, loss=F(1, 5)))},
        programme_sums={
            "v1.2.1 baseline (R0)": sums(r0["counted"], r0["scheduled_plan_convention"]),
            "v1.3 with the arm (R1)": sums(r1["counted"], r1["scheduled_plan_convention"]),
        },
        shared_null_line_modeG={"replacement without arm (53 nulls)": shared_line(r0["sched_null"]),
                                "replacement with arm R1 (66 nulls)": shared_line(r1["sched_null"])},
        pup_stage1_litters_quarter=litters_g(40),
        slice_litters_quarter={s: litters_g(s) for s in SLICE},
        slice_litters_eighth={s: litters_g(s, F(1, 8)) for s in SLICE},
        shared_colony_pup_slice_quarter=[litters_g(40) + litters_g(s) for s in (19, 58)],
        shared_colony_pup_slice_eighth=[litters_g(40, F(1, 8)) + litters_g(s, F(1, 8)) for s in (19, 58)],
        interference={f"k={k}": interference(k) for k in (3, 4, 5, 6, 8)},
        interference_placement_note_basis_k3=interference_placement_note_basis(3),
        rna_addendum={f"{n} lines": rna_addendum(n) for n in (4, 5)},
    )
    # the sum difference per slice column
    b = out["programme_sums"]["v1.2.1 baseline (R0)"]
    n = out["programme_sums"]["v1.3 with the arm (R1)"]
    out["programme_sum_deltas"] = [dict(slice_animals=x["slice_animals"], counted=y["counted_only"] - x["counted_only"],
                                        scheduled=y["scheduled"] - x["scheduled"]) for x, y in zip(b, n)]
    text = json.dumps(out, indent=1, default=str)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
