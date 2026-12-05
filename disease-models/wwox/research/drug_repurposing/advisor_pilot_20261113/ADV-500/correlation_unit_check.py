"""ADV-500: how many independent pairs does a printed Pearson r need to reach a printed significance level?

usage: python3 -I correlation_unit_check.py R THRESHOLD
Own computation with the exact null density of r (proportional to (1-r^2)^((n-4)/2)) by numerical integration;
no external library. The printed r and level are inputs, so no source value is written into this file.
"""
import math, sys

r = float(sys.argv[1]); alpha = float(sys.argv[2])

def p_two_sided(r, n, steps=20000):
    # density of r under the null: f(x) ~ (1-x^2)^((n-4)/2), x in (-1, 1); P(|R| >= |r|)
    k = (n - 4) / 2.0
    def integ(a, b):
        h = (b - a) / steps
        s = 0.5 * ((1 - a * a) ** k + (1 - b * b) ** k)
        for i in range(1, steps):
            x = a + i * h
            s += (1 - x * x) ** k
        return s * h
    return integ(abs(r), 1.0) / integ(0.0, 1.0)

print("independent_pairs  two_sided_p")
first = None
for n in list(range(5, 41)):
    p = p_two_sided(r, n)
    if n in (5, 6, 8, 10, 15, 20, 30, 38, 39, 40) or (first is None and p < alpha):
        print(n, round(p, 6))
    if first is None and p < alpha:
        first = n
print("smallest number of independent pairs with p <", alpha, ":", first)
