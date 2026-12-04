#!/usr/bin/env python3
"""ADV-443 check of the Monte Carlo used for the NESTED pilot variant (hypothesis level, research use only).
Same code path as reach_series_adv443.power_pilot_nested, three pilot types, same seed family:
  independent  : 10 extra animals (must reproduce the numerical-integration value 0.247 at n=8, 0.466 at 12)
  nested_blind : first 5 pairs of the n per arm, SD of the 10 values with genotype ignored (the brief's rule)
  nested_within: first 5 pairs, pooled within-group SD of the 10 pilot animals (8 df)
Run:  python3 -I nested_mc_check_adv443.py [output_file]
"""
import math, sys
import numpy as np
from reach_series_adv443 import t_ppf


def run(n, kind, reps=2_000_000, seed=777):
    rng = np.random.default_rng(seed + n)
    df = 2 * n - 2
    tc = t_ppf(0.95, df)
    c = math.sqrt(2.0 / n)
    hits = 0
    done = 0
    chunk = 200_000
    while done < reps:
        k = min(chunk, reps - done)
        x = rng.standard_normal((k, n))
        y = rng.standard_normal((k, n))
        d = x.mean(1) - y.mean(1)
        s = np.sqrt((((x - x.mean(1, keepdims=True)) ** 2).sum(1) + ((y - y.mean(1, keepdims=True)) ** 2).sum(1)) / df)
        if kind == "independent":
            s_p = rng.standard_normal((k, 10)).std(axis=1, ddof=1)
        elif kind == "nested_blind":
            s_p = np.concatenate([x[:, :5], y[:, :5]], axis=1).std(axis=1, ddof=1)
        else:
            px, py = x[:, :5], y[:, :5]
            s_p = np.sqrt((((px - px.mean(1, keepdims=True)) ** 2).sum(1) + ((py - py.mean(1, keepdims=True)) ** 2).sum(1)) / 8)
        hits += int((np.abs(d) + tc * s * c < 1.0 * s_p).sum())
        done += k
    return hits / reps


if __name__ == "__main__":
    lines = ["n_per_arm\tindependent_MC\tnested_blind_MC\tnested_within_MC  (margin 1.0 SD, true difference zero)"]
    for n in (8, 12, 16, 24):
        lines.append(f"{n}\t" + "\t".join(f"{run(n, k):.3f}" for k in ("independent", "nested_blind", "nested_within")))
    txt = "\n".join(lines)
    print(txt)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as fh:
            fh.write(txt + "\n")
