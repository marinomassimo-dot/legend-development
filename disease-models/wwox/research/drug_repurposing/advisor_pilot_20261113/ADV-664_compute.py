#!/usr/bin/env python3
"""ADV-664: verify every figure quoted in the R3 limit statement against the held level-5 summary JSON.
Held input only (gse156243/derived/lincs_it3_local_level5_summary.json); no network; stdlib only.
Run: python3 -I ADV-664_compute.py   (prints the checked values; an assertion failure means a quoted value is wrong)"""
import json, os, hashlib, math
H = os.path.dirname(os.path.abspath(__file__))
P = os.path.normpath(os.path.join(H, '../gse156243/derived/lincs_it3_local_level5_summary.json'))
raw = open(P, 'rb').read(); d = json.loads(raw)
print('summary sha256 prefix:', hashlib.sha256(raw).hexdigest()[:12])
N = d['n_trt_cp']; assert N == 205034
hc = d['hit_counts_compound_signatures']; q = hc['random_matched_reverse_quantiles_50_95_99_max']; qm = hc['random_matched_mimic_quantiles_50_95_99_max']
print(f'(denominator) compound signatures {N}; CGS signatures {d["n_trt_sh_cgs"]}; matched random sets {d["nrand"]}')
for k in ('S1', 'S3', 'K1', 'K2', 'N1', 'N2', 'N3'):
    s = hc['sets'][k]; r, m = s['reverse_zM_le_-3'], s['mimic_zM_ge_3']
    print(f'  {k}: reverse {r} ({100*r/N:.2f}% of {N}), mimic {m} ({100*m/N:.2f}%); x random 99th pct {r/q[2]:.1f} / {m/qm[2]:.1f}; above random max {r>q[3]} / {m>qm[3]}; share of random sets below {s["pct_of_random_sets_below_rev"]} / {s["pct_of_random_sets_below_mim"]}')
c = d['raw_score_correlation_with_S1_over_compound_signatures']; med, p5, p95 = d['raw_score_correlation_with_S1_random_matched_median_p5_p95']
print('(a) S3 vs S1', round(c['S3'], 4)); assert round(c['S3'], 4) == 0.9992
print('(b) K1', round(c['K1'], 4), 'K2', round(c['K2'], 4), '| random matched p5', round(p5, 4), 'median', round(med, 4), 'p95', round(p95, 4))
assert round(c['K1'], 4) == -0.1014 and round(c['K2'], 4) == -0.1081 and round(p5, 4) == 0.0134 and round(med, 4) == 0.4815 and round(p95, 4) == 0.6762
for k in ('N1', 'N2', 'N3'): print(f'    {k} {c[k]:.4f}: ' + ('above p95' if c[k] > p95 else 'below p5' if c[k] < p5 else 'inside p5-p95'))
assert c['N1'] < p95 < c['N3']           # N3 is ABOVE the 95th percentile (0.6899 > 0.6762); the brief says "inside the band"
r2 = d['covariate_R2_of_zM_over_compound_signatures']; print('(c) R2 S1', round(r2['S1'], 4), 'K1', round(r2['K1'], 4), 'K2', round(r2['K2'], 4), '; PC1 coef', d['S1_zM_regression_coefficients_standardised_covariates']['PC1'], '; n with covariates', d['n_compound_signatures_with_all_covariates'])
assert round(r2['S1'], 4) == 0.4658 and d['S1_zM_regression_coefficients_standardised_covariates']['PC1'] == -1.981
rows = d['WWOX_CGS_signatures']['rows']; bg = d['WWOX_CGS_signatures']['background_over_all_cgs']['S1']
pos = [r for r in rows if r['S1_zM'] > 0]; neg = [r for r in rows if r['S1_zM'] < 0]
print('(d) ten WWOX CGS rows: positive', len(pos), 'negative', len(neg), '->', [(r['cell'], r['time_h'], r['S1_zM']) for r in neg])
assert (len(pos), len(neg)) == (8, 2) and {r['cell'] for r in neg} == {'PC3'}
pc3 = {r['time_h']: r for r in rows if r['cell'] == 'PC3'}; assert pc3['96']['S1_zM'] == -1.3 and pc3['144']['S1_zM'] == -5.21
print('    PC3 S1_zM 96h', pc3['96']['S1_zM'], '144h', pc3['144']['S1_zM'], '(same sign); K1_zM 96h', pc3['96']['K1_zM'], '144h', pc3['144']['K1_zM'], '(K1 changes sign)')
assert bg['n_cgs'] == 36720 and bg['pct_zM_ge_3'] == 0.2492
k3 = sum(r['S1_zM'] >= 3 for r in rows); k2 = sum(r['S1_zM'] >= 2 for r in rows)
def tail(n, k, p): return sum(math.comb(n, i) * p**i * (1-p)**(n-i) for i in range(k, n+1))
print(f'    S1_zM>=3: {k3}/10 against background {bg["pct_zM_ge_3"]} of 36720 -> P(X>={k3} of 10 | p=0.2492) = {tail(10,k3,0.2492):.2f} (descriptive: the ten are not independent draws)')
print(f'    S1_zM>=2: {k2}/10 against background {bg["pct_zM_ge_2"]} -> P(X>={k2}) = {tail(10,k2,bg["pct_zM_ge_2"]):.2f}')
f = d['funnel_compounds_surviving_each_stage']['reverse']
print('funnel reverse survivors (C5):', {k: f[k]['C5_not_frequent_hitter_ge5pct'] for k in ('S1', 'S3', 'K1', 'K2')}, '; random matched median/max', f['random_matched_30_draws_median_and_max']['C5_not_frequent_hitter_ge5pct'])
