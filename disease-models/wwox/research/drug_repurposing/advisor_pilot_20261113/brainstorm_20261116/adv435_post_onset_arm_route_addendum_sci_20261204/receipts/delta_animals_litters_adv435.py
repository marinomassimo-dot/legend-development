#!/usr/bin/env python3
"""ADV-435 delta of animals and litters for the post-onset arm, from the ADV-414 brief's printed sizes only.

Inputs, all printed in the brief v1.1 (sha-256 5ff62b83...f1de), Section 4 (arms table) and Section 8 point 1-2:
  T-L 4 counted per group at 5 ages, one spare at P20 and P30 -> scheduled 22
  T-H the same -> 22
  N   3 per group at P5, P10, P15 -> 9 (P20 optional, not counted)
  W   3 per group at 5 ages -> 15
  planning values: 7 pups per litter, one quarter null -> 1.75 nulls per litter
  mode G litters = scheduled nulls / 1.75 rounded up (brief: 53 / 1.75 -> 31)
  mode R: injected L 88 pups, H 88 pups, uninjected 60 pups, total 236, 236 / 7 rounded up -> 34
Addendum arm (no number below is a measurement): T-H-late = class H nulls injected at one age A,
harvested 5 and 10 days after injection, 4 counted + 1 spare per group (the brief's spare rule).
Assumption stated: A on the brief's age grid (A = P10 gives harvests P15 and P20), so the W groups
already exist; N at P15 exists; N at P20 is the brief's optional group and becomes counted.
Late-arm nulls and the extra N must be left UNINJECTED at birth (mode R accounting).
"""
import math, json

def ceil(x): return int(math.ceil(x - 1e-12))

PUPS, NULL = 7, 0.25
NULLS_PER_LITTER = PUPS * NULL            # 1.75

# ---- the brief as printed (reproduction check) ----
TL, TH, N, W = 22, 22, 9, 15              # scheduled nulls TL, TH, N; wild types counted
counted_brief = 20 + 20 + 15 + 9          # 64
sched_nulls_brief = TL + TH + N           # 53
litters_G_brief = ceil(sched_nulls_brief / NULLS_PER_LITTER)
L_pups, H_pups, U_pups = TL / NULL, TH / NULL, W / NULL   # uninjected pool is set by the 15 wild types
mode_R_brief = ceil((L_pups + H_pups + U_pups) / PUPS)
assert counted_brief == 64 and sched_nulls_brief == 53
assert litters_G_brief == 31, litters_G_brief
assert (L_pups, H_pups, U_pups) == (88, 88, 60) and mode_R_brief == 34

def arm(groups, per_group_counted=4, spare=1, n_p20_extra=3, extra_w=0):
    late_counted = groups * per_group_counted
    late_sched = groups * (per_group_counted + spare)
    n_sched = N + n_p20_extra                 # N at P20 becomes counted
    counted = counted_brief + late_counted + n_p20_extra + extra_w
    sched_nulls = TL + TH + n_sched + late_sched
    litters_G = ceil(sched_nulls / NULLS_PER_LITTER)
    # mode R: uninjected pups must supply wild types (15) and all uninjected nulls (N + late)
    uninj_nulls = n_sched + late_sched
    uninj_pups = max(W / NULL, uninj_nulls / NULL)
    total_pups = L_pups + H_pups + uninj_pups
    litters_R = ceil(total_pups / PUPS)
    return dict(groups=groups, counted=counted, delta_counted=counted - counted_brief,
                scheduled_nulls=sched_nulls, delta_scheduled_nulls=sched_nulls - sched_nulls_brief,
                litters_G=litters_G, delta_litters_G=litters_G - litters_G_brief,
                total_pups_R=int(total_pups), litters_R=litters_R, delta_litters_R=litters_R - mode_R_brief)

def with_loss(sched_nulls, loss):
    return ceil(sched_nulls / (NULLS_PER_LITTER * (1 - loss)))

def two_counted_plus_spares():
    a = arm(2)
    return a["counted"] + 4 + 2    # brief's 4 spares + one spare per late-arm group

out = {"brief_reproduced": dict(counted=counted_brief, scheduled_nulls=sched_nulls_brief,
                                litters_G=litters_G_brief, litters_R=mode_R_brief),
       "post_onset_arm_two_harvests": arm(2),
       "post_onset_arm_one_harvest_no_P20_null": arm(1, n_p20_extra=0),
       "post_onset_arm_one_harvest_with_P20_null": arm(1),
       "post_onset_arm_two_harvests_off_grid_two_new_ages": arm(2, n_p20_extra=6, extra_w=6),
       "per_extra_group_scheduled_nulls": 5,
       "per_extra_group_litters_alone": round(5 / NULLS_PER_LITTER, 2),
       "late_arm_alone_two_harvests": dict(scheduled_nulls=10, litters_no_loss=ceil(10 / NULLS_PER_LITTER),
                                           litters_loss10=with_loss(10, .10), litters_loss20=with_loss(10, .20)),
       "gate_observation_step_6_untreated_nulls": dict(nulls=6, litters_no_loss=ceil(6 / NULLS_PER_LITTER),
                                                      litters_loss10=with_loss(6, .10), litters_loss20=with_loss(6, .20)),
       "plan_convention_scheduled": dict(brief=64 + 4, with_arm_two_harvests=two_counted_plus_spares()),
       "full_design_with_loss": {}}
two = out["post_onset_arm_two_harvests"]
for loss in (0.0, 0.10, 0.20):
    out["full_design_with_loss"][f"loss_{int(loss*100)}pct"] = dict(
        brief_alone=with_loss(sched_nulls_brief, loss), with_arm=with_loss(two["scheduled_nulls"], loss))
print(json.dumps(out, indent=2))
