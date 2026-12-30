"""Reanalyse Theparambil et al., mouse cortex source workbook, Fig. 7f.
Only animal-averaged trajectories. All scopes reuse the same 21 columns.
Usage: python3 window243.py 41467_2020_18756_MOESM4_ESM.xlsx OUT
"""
import sys

if __name__ == "__main__" and any(arg in ("-h", "--help") for arg in sys.argv[1:]):
    print(__doc__)
    raise SystemExit(0)

import hashlib
from pathlib import Path
import itertools
from math import comb
import numpy as np
from ph242 import SHA, workbook, save

# Source-recording times, not times since last stimulus
BANDS = [(10,30),(20,30),(30,50),(50,70),(70,90),(90,100)]
BASE = [0,5,8,10]


def traces(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SHA
    f = dict(workbook(path))['Fig 7f']
    assert f['B1'].endswith('Tx') and f['P1'].endswith('Oil')
    matrix = np.array([[f[col+str(i)] for i in range(3,204)] for col in 'ABCDEFGHIJKLMNOPQRSTUV'])
    x, y = matrix[0], matrix[1:]
    assert np.array_equal(x, np.arange(201)*0.5)
    assert y.shape == (21,201) and np.isfinite(y).all()
    return x,y


def contrasts(x,y):
    # All starts/ends at the instrument grid. Interval length >= 10 s.
    l,r = np.triu_indices(201,20)
    keep = l>=20
    l,r = l[keep],r[keep]
    cs = np.c_[np.zeros(len(y)), y.cumsum(1)]
    windows = (cs[:,r]-cs[:,l])/(r-l)
    bs = np.stack([y[:,x<b].mean(1) if b else np.zeros(len(y)) for b in BASE])
    indices = [np.flatnonzero((x[l]==a)&(x[r]==b)).item() for a,b in BANDS]
    a = windows[:14].mean(0)-windows[14:].mean(0)
    rows = []
    for bi,b in enumerate(BASE):
        for (start,stop),j in zip(BANDS,indices):
            yc = windows[:,j]-bs[bi]
            u, v = yc[:14],yc[14:]
            # Remove two most acid-shifted traces in each arm. Worst deletion
            # removes the two lowest in Tx but the two highest in control.
            su,sv = np.sort(u),np.sort(v)
            rows.append([b,start,stop,(u<0).sum(),(v<0).sum(),np.median(u),np.median(v),
                         u.mean()-v.mean(),su[2:].mean()-sv[2:].mean(),
                         su[2:].mean()-sv[:-2].mean(),
                         su[2:-2].mean()-sv[2:-2].mean(),(u<v.mean()).sum()])
    # Two-sided, absolute unstudentized difference. Use all possible labels,
    # including observed, and a single maximum across windows and baselines.
    y0 = np.where(np.arange(21)<14,1/14,-1/7)
    observed = abs(a[indices][None,:] - (bs@y0)[:,None])
    all_max = np.zeros_like(observed)
    pointwise = np.zeros_like(observed)
    count = 0
    combos = itertools.combinations(range(21),7)
    low = np.argmin(a)
    for _ in range(0,comb(21,7),256):
        group = np.array(list(itertools.islice(combos,256)))
        weights = np.full((len(group),21),1/14)
        weights[np.arange(len(group))[:,None],group] = -1/7
        differences = weights @ windows
        baseline = weights @ bs.T
        maxabs = np.maximum(differences.max(1)-baseline.min(1),baseline.max(1)-differences.min(1))
        all_max += np.sum(maxabs[:,None,None] >= observed-1e-12,axis=0)
        pointwise += np.sum(np.abs(differences[:,None,indices]-baseline[:,:,None])>=observed-1e-12,axis=0)
        count += len(group)
    assert count==116280 and (all_max>=pointwise).all()
    tests = []
    for i,b in enumerate(BASE):
        for j,(start,stop) in enumerate(BANDS):
            tests.append([b,start,stop,observed[i,j],pointwise[i,j]/count,all_max[i,j]/count,count,len(l),x[l[low]],x[r[low]]])
    return rows, tests


if __name__ == '__main__':
    out = Path(sys.argv[2])
    data, tests = contrasts(*traces(Path(sys.argv[1])))
    save(out/'subset243.tsv','base start stop negative_tx negative_control median_tx median_control delta drop_two drop_opposed trim_both below_control_mean',data)
    save(out/'time243.tsv','base start stop absolute_delta pointwise max_reference allocations intervals strongest_start strongest_stop',tests)
