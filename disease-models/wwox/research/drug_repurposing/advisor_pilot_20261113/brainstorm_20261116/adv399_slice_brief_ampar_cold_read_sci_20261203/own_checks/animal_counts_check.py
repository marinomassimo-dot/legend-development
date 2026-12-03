"""ADV-399 own check: animal and slice counts of the AMPAR addendum (section 6) against the slice brief (sections 5 and 10.3).
Stdlib only. Run: python3 -I animal_counts_check.py
Inputs (printed, Breton 2021, Results 2.1; unit slice; mouse): 36 of 42 knockout slices burst; 24 mice, so 1.75 slices per animal.

Result of the check, including the correction of my own first reading:
  First reading (wrong): the addendum's "11 knockout slices per arm to cut" was 11 bursting slices not converted to slices to cut.
  Corrected: the addendum's reference is 9 bursting slices per arm (its own rule to end E1 at 70 percent silent; receipts/ampa_arm_numbers.py,
  reference cell), which need 11 slices to cut; its clustered case is 9 x 1.375 = 13 bursting, 16 to cut. Its counts are internally right.
  The brief's four-arm range (30 to 44 animals) uses 11 to 16 bursting slices (13 to 19 to cut), the references of its own rules.
  So the two documents disagree only because the addendum does not say which reference it uses (a text repair), not because of an arithmetic error.
"""
import math

burst_share = 36 / 42
yield_per_animal = 42 / 24


def cut(bursting):
    return math.ceil(bursting / burst_share)


def animals(arms, slices_per_arm):
    return math.ceil(arms * slices_per_arm / yield_per_animal)


print("burst share %.4f, yield per animal %.2f" % (burst_share, yield_per_animal))
for b in (9, 11, 13, 16, 22):
    print("bursting slices needed %2d -> knockout slices to cut per arm %2d" % (b, cut(b)))
print("clustered case of the addendum: 9 x (1 + 0.75 x 0.5) = %.3f -> %d bursting -> %d to cut" % (9 * 1.375, math.ceil(9 * 1.375), cut(math.ceil(9 * 1.375))))

printed = {3: "19 (28)", 4: "26 (37)", 5: "32 (46)", 7: "44 (64)", 9: "57 (83)"}
print()
print("%-8s %-22s %-28s %-28s" % ("arms", "printed in addendum", "recomputed from 9 / 13 bursting", "from the brief's 11 / 16 bursting"))
for arms in (3, 4, 5, 7, 9):
    a = "%d (%d)" % (animals(arms, cut(9)), animals(arms, cut(13)))
    b = "%d (%d)" % (animals(arms, cut(11)), animals(arms, cut(16)))
    print("%-8d %-22s %-28s %-28s" % (arms, printed[arms], a, b))
print()
print("Brief section 5, four arms, 13 to 19 slices cut:", animals(4, 13), "to", animals(4, 19), "animals (the brief prints 30 to 44).")
