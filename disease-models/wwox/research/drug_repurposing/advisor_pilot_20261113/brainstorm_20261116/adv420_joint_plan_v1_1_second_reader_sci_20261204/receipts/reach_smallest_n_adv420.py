#!/usr/bin/env python3
"""ADV-420: smallest n per arm at which the realised equivalence chance reaches 0.80.
Model = the ADV-398 model: pilot SD independent of the final sample (9 df), true difference 0,
margin = 1.0 x pilot SD, two one-sided t tests at 0.05. Hypothesis level; animals only."""
import math
import numpy as np

rng = np.random.default_rng(4201)
T95 = {40: 1.6839, 42: 1.6820, 44: 1.6802, 46: 1.6787, 48: 1.6772}   # t(0.95, df)
for n in (21, 22, 23, 24, 25):
    t = T95[2 * n - 2]
    reps = 400000
    x = rng.standard_normal((reps, n))
    y = rng.standard_normal((reps, n))
    margin = np.sqrt(rng.chisquare(9, reps) / 9)
    d = x.mean(axis=1) - y.mean(axis=1)
    sp = np.sqrt((x.var(axis=1, ddof=1) + y.var(axis=1, ddof=1)) / 2)
    ok = np.abs(d) + t * sp * math.sqrt(2 / n) < margin
    print(n, round(float(ok.mean()), 3))
