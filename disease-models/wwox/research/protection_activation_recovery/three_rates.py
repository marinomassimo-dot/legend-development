"""Common-support follow-up of 395/396. Run three_rates.py CACHE OUT from a full checkout.
Only derived mouse aggregates. Requires events280.npz and r2.1 small as in time287.
"""
from pathlib import Path
from collections import defaultdict
import csv
import sys
import numpy as np
from time287 import events
from measurement280 import matrix

RATES = (20, 50, 100)
HERE = Path(__file__).parent


def collect(cache):
    links = {}
    for a, raw in events(cache, True):
        if not (a['pre'] == 'pvalb' and a['cb'] == 'ex' and a['sign'] == 'in'
                and a['qc_pass'] and not (a['has_electrical'] or a['has_polysynapse'])):
            continue
        if not len(raw['k']):
            continue
        m = matrix(raw)
        m["pr"] = matrix(dict(raw, mv=raw["pr"]))["mv"]
        if m['mv'].shape[1] != 13:
            continue
        key = (a['slice_id'], a['driver'], a['pair_id'])
        links[key] = {}
        for rate in RATES:
            spacing = np.full(11, 1000. / rate)
            spacing[7] = 250
            dev = abs(1000 * np.diff(m['onset'][:, :12], axis=1) - spacing)
            ok = ((m['freq'][:, 0] == rate) & (abs(1000 * m['gap'][:, 0] - 250) <= 5.00001)
                  & (dev <= np.where(np.arange(11) == 7, 5., 2.) + 1e-5).all(1))
            links[key][rate] = {k: m[k][ok, :12] for k in ('one','ns','fit','mv','v','time','onset','stim','pr','src')}
    return links


def group(links, mode, rates=RATES):
    panel = {}
    for key, per_rate in links.items():
        row = []
        for h in rates:
            t = per_rate[h]
            filt = np.ones(len(t['one']), bool)
            if mode != 'commands':
                filt &= (t['one'][:, 8:] == 1).all(1)
            if mode == 'all12':
                filt &= (t['one'] == 1).all(1)
            if mode == 'voltage':
                filt &= (t['v'][:,8] > -.060) & (t['v'][:,8] < -.050)
            if mode == 'restartQC':
                filt &= (t['fit'][:,8] == 1)
            if not filt.any():
                break
            row.append({k: v[filt, 8:] for k,v in t.items()})
        if len(row) == len(rates):
            panel[key] = row
    return panel


def aggregate(keys, z):
    # Equal weight to connections within driver, drivers within slice, then slices.
    g = defaultdict(lambda: defaultdict(list))
    for (s,src,_), v in zip(keys,z,strict=True):
        g[s][src].append(v)
    return np.array([np.mean([np.mean(a,0) for a in b.values()],0) for b in g.values()])


def count(t, cut=.25):
    n = t['ns']
    one = t['one'] == 1
    miss = ~np.isfinite(n) | ((n == 1) & ~one)
    qc = (t['fit'] == 1)
    valid = one & qc
    reject = one & ~qc
    assert np.all((n == 0).astype(int) + (n > 1) + miss + reject + valid == 1)
    hit = valid & (t['mv'] >= cut)
    return np.stack([n == 0, n > 1, miss, reject, valid, hit, hit | miss | reject], axis=2)


def stats(p):
    rows = []
    for trials in p.values():
        vals = []
        for t in trials:
            x = count(t)
            q = x[:,:,4]
            vals.append([len(x), *q.mean(0), q[:,1:].mean(), q.all(1).mean(),
                         (t['one'] == 1).all(1).mean(), q[:,1:].sum() == 0])
        rows.append(vals)
    return np.array(rows)


def replay(links):
    with (HERE/'visibility396.tsv').open() as f:
        for ref in csv.DictReader(f, delimiter='\t'):
            rates = tuple(int(ref[k]) for k in ('a','b'))
            p = group(links, 'timed', rates)
            v = stats(p)[:,rates.index(int(ref['hz']))]
            z = aggregate(p, v)
            assert len(p) == int(ref['links']) and len(z) == int(ref['slices'])
            assert v[:,0].sum() == int(ref['trains'])
            assert np.allclose(z.mean(0)[[1,5,6]], [float(ref[k]) for k in ('restart','follow','all4')], atol=6e-7,rtol=0)


def write(out, name, columns, rows):
    with (out/('three_rates_'+name+'.tsv')).open('w') as f:
        w = csv.writer(f, delimiter='\t',lineterminator='\n')
        w.writerow(columns.split())
        for row in rows:
            assert len(row) == len(columns.split())
            w.writerow([f'{v:.6f}' if isinstance(v,float) else v for v in row])


def run(cache, out):
    links = collect(cache)
    replay(links)
    rates, paired, counts, bounds = [], [], [], []
    rng = np.random.default_rng(20270101)
    for mode in ('timed','commands','all12','voltage','restartQC'):
        p = group(links,mode)
        v = stats(p)
        z = aggregate(p, v)
        boot = rng.integers(len(z), size=(10000,len(z)))
        for j,h in enumerate(RATES):
            rates.append([mode,h,len(z),len(set(k[1] for k in p)),len(p),int(v[:,j,0].sum()),
                          *z[:,j,1:8].mean(0),int(v[:,j,8].sum())])
        for a,b in [(1,0),(1,2),(2,0)]:
            for name,col in [('followers',5),('restart',1),('complete',6),('position',5)]:
                d = v[:,a,col]-v[:,b,col]
                if name == 'position':
                    d -= v[:,a,1]-v[:,b,1]
                diff = aggregate(p,d)
                omit = (diff.sum()-diff)/(len(diff)-1)
                lo,hi = np.quantile(diff[boot].mean(1),[.025,.975])
                paired.append([mode,RATES[a],RATES[b],name,diff.mean(),lo,hi,omit.min(),omit.max(),
                               d.mean(),int(sum(d>1e-10)),int(sum(abs(d)<=1e-10)),int(sum(d< -1e-10))])
        if mode not in ('commands','timed'):
            continue
        for seq, sl in [('restart',slice(0,1)),('followers',slice(1,4))]:
            for cut in (.1,.25,.5):
                m = [[count(t,cut)[:,sl] for t in r] for r in p.values()]
                s = aggregate(p,[[x.mean((0,1)) for x in r] for r in m]).mean(0)
                for j,h in enumerate(RATES):
                    sums = np.sum([r[j].sum((0,1)) for r in m],0)
                    counts.append([mode,seq,cut,h,sum(sums[:5]),*sums[:6],*s[j,4:]])
                for a,b in [(1,0),(1,2),(2,0)]:
                    bounds.append([mode,seq,cut,RATES[a],RATES[b],s[a,5]-s[b,6],s[a,6]-s[b,5]])
    write(out,'qc','support Hz slices sources links trains pulse9 pulse10 pulse11 pulse12 followers complete four_spikes zero_follower_links',rates)
    write(out,'paired','support A B outcome delta boot025 boot975 omit_min omit_max equal_link positive tied negative',paired)
    write(out,'counts','support phase threshold Hz events absent multi unknown rejected valid hits usable lower upper',counts)
    write(out,'bounds','support phase threshold A B min_delta max_delta',bounds)


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:]))
