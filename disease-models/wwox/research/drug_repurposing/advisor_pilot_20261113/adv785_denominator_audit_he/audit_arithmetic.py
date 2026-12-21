"""ADV-785 (HE): arithmetic that can be re-derived from printed numbers alone.

Scope rule, written AFTER I had seen the candidate sentences (so not blind): a figure is
audited if the row uses it as a floor, ceiling, stop line, comparison baseline, sizing
premise or reason a row waits. Candidate list = live rows (status waiting or active, 42),
sentences with an n-of-N, decimal or percent figure AND a decision word. The final subset is
judgement, said so in RESULT.md. No source is read here; this script only recomputes.
Run: python3 -I audit_arithmetic.py
"""
from math import comb, sqrt
def tail(n,k,p): return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
print("A1 exact binomial n=13 k=12:", {p: round(tail(13,12,p),4) for p in (.5,.6,.7,.8,.9)})
print("A2 12/13 =", round(12/13,3), " 60/62 =", round(60/62,3), "(Oliver Table 3 prints 92% and 97%)")
print("A3 STXBP1 7/28 =", round(7/28,3), " 7/24 =", round(7/24,3))
print("A4 AFG2A 82.35% fits:", [(a,b) for b in range(2,60) for a in range(1,b+1) if round(100*a/b,2)==82.35])
print("A5 ALG13 57.1% fits n<=56:", [(a,b) for b in range(2,57) for a in range(1,b+1) if round(100*a/b,1)==57.1][:8], "...")
print("A6 SYNGAP1 adults 10/14 =", round(10/14,3), " caregivers 7/9 =", round(7/9,3), "(77.8%)")
# two-proportion sample size, alpha .05 two-sided, power .80, p 0.40 vs 0.15
z=1.959964+0.841621; p1,p2=.40,.15
n=z*z*(p1*(1-p1)+p2*(1-p2))/(p1-p2)**2
print("A7 per-arm n at 0.40 vs 0.15:", round(n,1))
# Oliver Table 3 genotype percentages against n=13 and n=12
for n_ in (12,13):
    print(f"A8 n={n_}: 50%,33%,17% as counts:", [round(n_*x/100,2) for x in (50,33,17)])
print("A9 Piard S4 / ADV-620:", "6/18=%.3f"%(6/18), "13/46=%.3f"%(13/46), "ratio=%.2f"%((13/46)/(6/18)),
      "| unknown 38/102=%.3f"%(38/102), "| known 18+9+37=",18+9+37)
print("A10 RP-059 51 events / 2.29 =", round(51/2.29,1), "min; /0.84 =", round(51/0.84,1), "min; 60/26.2 =", round(60/26.2,2))
# Hanley-McNeil SE of AUC at A=0.7, 15 positives, many negatives
A=.7; Q1=A/(2-A); Q2=2*A*A/(1+A)
for n1,n2 in ((15,150),(15,1500)):
    v=(A*(1-A)+(n1-1)*(Q1-A*A)+(n2-1)*(Q2-A*A))/(n1*n2); print("A11 AUC SE", n1,n2, round(sqrt(v),3))
print("A12 RP-048 26/35 =", round(26/35,3))
