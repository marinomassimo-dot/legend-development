"""ADV-349 part 2: MDT_06 Finding 3 (frequency-amplitude slope as a discriminator) against the printed sIPSC means of
Breton 2021 (PMID 34634460) held in LEGEND (inhibitory_defect_sci47_20261112/README.md, answer 2: amplitude 57.3 -> 27.5 pA,
frequency 10.3 -> 8.4 Hz; printed means; sIPSC cells 7+7 from 4+4 animals). Prints only.
Run: python3 -I recompute_adv349_part2.py"""
import math

amp0, amp1, f0, f1 = 57.3, 27.5, 10.3, 8.4
slope = math.log(amp1 / amp0) / math.log(f1 / f0)
print("amplitude ratio", round(amp1 / amp0, 3), "frequency ratio", round(f1 / f0, 3))
print("observed slope d ln(amp)/d ln(freq) from the printed means =", round(slope, 2))
for lab, s in [("branch-point failure", 0.629), ("release-site loss", 0.642), ("release probability", 0.650),
               ("quantal size (postsynaptic)", 2.950), ("driving force (chloride)", 3.219)]:
    print(lab, "| report slope", s, "| amplitude ratio the report's model predicts at the observed frequency ratio:",
          round((f1 / f0) ** s, 3), "(observed", round(amp1 / amp0, 3), ")")
print("sensitivity of the observed slope to the frequency ratio (the frequency change is not significant at the cell level in SCI47):",
      {r: round(math.log(amp1 / amp0) / math.log(r), 2) for r in (0.6, 0.7, 0.8155, 0.9, 0.95)})
# rounding bounds of the printed means (+-0.05 in the last digit)
lo = min(math.log((a) / (b)) / math.log((c) / (d)) for a in (27.45, 27.55) for b in (57.25, 57.35) for c in (8.35, 8.45) for d in (10.25, 10.35))
hi = max(math.log((a) / (b)) / math.log((c) / (d)) for a in (27.45, 27.55) for b in (57.25, 57.35) for c in (8.35, 8.45) for d in (10.25, 10.35))
print("rounding bounds of the observed slope:", round(lo, 2), "to", round(hi, 2))
