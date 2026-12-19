#!/usr/bin/env python3
"""ADV-691: arithmetic behind the specification. Two things only, stdlib, no data from any person.
(1) How surprising is 12 of 13 reported drug-resistant if the baseline fraction among ascertainment-matched comparators were p0?  (exact binomial upper tail, n = 13, k = 12)
(2) How many children with a documented trial and a stated outcome per arm would a two-group comparison of response proportions need?  (normal approximation, two-sided alpha 0.05, power 0.80)
ILLUSTRATIVE: the proportions in (2) are assumptions chosen to show the order of magnitude; no source supplies them. Usage: python3 -I ADV-691_power.py"""
from math import comb, ceil
from statistics import NormalDist
n, k = 13, 12
print('(1) P(X >= %d of %d) if the baseline fraction drug-resistant is p0' % (k, n))
for p0 in (0.5, 0.6, 0.7, 0.8, 0.9):
    tail = sum(comb(n, j) * p0 ** j * (1 - p0) ** (n - j) for j in range(k, n + 1))
    print('  p0 = %.1f  ->  %.4f' % (p0, tail))
z = NormalDist().inv_cdf
za, zb = z(1 - 0.05 / 2), z(0.80)
print('\n(2) children per arm, two-sided alpha 0.05, power 0.80 (assumed response proportions in the two arms; per-arm n includes no allowance for strata or loss)')
for p1, p2 in ((0.40, 0.15), (0.50, 0.25), (0.30, 0.15), (0.25, 0.15)):
    nn = (za + zb) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p1 - p2) ** 2
    print('  %.2f vs %.2f -> %d per arm' % (p1, p2, ceil(nn)))
print('\nnot computed: if each of three seizure-type strata were analysed on its own, each would need its own n; a pooled adjusted analysis needs fewer and depends on how the strata differ; a difference-in-differences against a comparator gene adds the variance of the comparator contrast')
