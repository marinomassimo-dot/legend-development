"""CHB-MIT public EDF. Run python3 transition.py EEG_CACHE OUT. Aggregate results only."""
import csv
import math
import re
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

import numpy as np
from offset import CENTRAL, LATERAL, OUT, get, header

names = CENTRAL + LATERAL
bands = [(1, 4), (30, 45), (70, 90)]
labels = ['gamma_minus_delta', 'delta', 'gamma', 'high', 'gamma_minus_high']


@lru_cache(None)
def montage(path):
    n, length, ids, nc = header(path)
    buf = get(path, 256, 256*(1+n))
    deriv = [buf[i*16:(i+1)*16].decode().strip().upper() for i in ids]
    return n, length, dict(zip(deriv, ids))


def calc(path, endpoint, common):
    n, length, mapping = montage(path)
    assert 16 <= endpoint <= length
    start = 256*(1+n)+(endpoint-16)*512*n
    buf = get(path, start, start+15*512*n)
    raw = np.frombuffer(buf, '<i2').reshape(15, n, 256)
    x = raw[:, [mapping[k] for k in common]].transpose(1, 0, 2)
    x = np.stack([x[:, i:i+3].reshape(len(common), -1) for i in [0, 6, 12]])
    win = (x - x.mean(-1, keepdims=True))*np.hanning(768)
    power = abs(np.fft.rfft(win))**2
    z = np.stack([power[..., a*3:b*3].sum(-1) for a,b in bands])
    # Within-channel changes cancel calibration. No cross-offset filtering.
    z[z <= 0] = np.nan
    d, g, h = np.diff(10*np.log10(z), axis=1)
    arr = np.stack([g-d, d, g, h, g-h])
    mid = [j for j,k in enumerate(common) if k in CENTRAL]
    result = np.stack([np.nanmedian(arr, -1), np.nanmedian(arr[..., mid], -1)])
    assert np.isfinite(result).all()
    return result


def events(i):
    folder = f'chb{i:02d}'
    ann = get(f'{folder}/{folder}-summary.txt').decode('latin1')
    ev = []
    for section in re.split(r'File Name:\s*', ann)[1:]:
        path = folder+'/'+section.splitlines()[0].strip()
        times = [int(x) for x in re.findall(r'Seizure\s*(?:\d+\s*)?(?:Start|End) Time:\s*(\d+)', section)]
        assert len(times)%2 == 0
        for a,b in zip(times[::2], times[1::2]):
            if b-a >= 20:
                ev.append((path,a,b))
    return ev


def pair(i, reverse=False, exclude=None):
    ev = events(i)
    if reverse:
        ev.reverse()
    if exclude:
        ev = [x for x in ev if x not in exclude]
    for path,a,b in ev:
        dur = b-a
        opts = [z for z in ev if z[2]-z[1] >= dur+10]
        for q,u,v in sorted(opts,key=lambda z:(path!=z[0],z[2]-z[1])):
            _,l,m = montage(path)
            _,l2,m2 = montage(q)
            if a<0 or b>l or u<0 or v>l2:
                continue
            common = [k for k in names if k in m and k in m2]
            if len(common)<12 or sum(k in CENTRAL for k in common)<4:
                continue
            return (np.stack([calc(path,b,common),calc(q,u+dur,common)]),
                    path==q, [(path,a,b),(q,u,v)])
    return None


def emit(pairs, filename):
    keep = [r for r in pairs if r is not None]
    x = np.stack([r[0] for r in keep])
    with (OUT/filename).open('w') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow('subset montage period measure n end_median ongoing_median median_net_dB q25 q75 positive negative p_sign loo_min loo_max'.split())
        for sub,subset in [('all',x), ('same_file',x[[r[1] for r in keep]])]:
            if len(subset)<2:
                continue
            for m,mo in enumerate(('full','central')):
                for period,lab in enumerate(('earlier','last')):
                    for j,metric in enumerate(labels):
                        a,b = subset[:,:,m,j,period].T
                        net = a-b
                        pos,neg = int(sum(net>0)),int(sum(net<0))
                        n = pos+neg
                        p = min(1.,sum(math.comb(n,k) for k in range(min(pos,neg)+1))*2/2**n)
                        loo = [np.median(np.delete(net,t)) for t in range(len(net))]
                        writer.writerow([sub,mo,lab,metric,len(net),*np.round([
                            np.median(a),np.median(b),np.median(net),*np.quantile(net,[.25,.75])],5),
                            pos,neg,round(p,6),round(min(loo),5),round(max(loo),5)])


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=3) as pool:
        emit(list(pool.map(pair,[i for i in range(1,24) if i!=21])), 'transition.tsv')

