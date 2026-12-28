"""CHB-MIT 1.0.0. Public remote EDF ranges only. Outputs aggregate medians and counts."""
import re, csv, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import requests

URL = "https://physionet.org/files/chbmit/1.0.0/"
CENTRAL = "F3-C3 C3-P3 F4-C4 C4-P4 FZ-CZ CZ-PZ".split()
LATERAL = "FP1-F7 F7-T7 T7-P7 P7-O1 FP1-F3 P3-O1 FP2-F4 P4-O2 FP2-F8 F8-T8 T8-P8 P8-O2".split()
BANDS = [(1,4), (30,45), (8,12), (15,25)]
CACHE, OUT = map(Path, sys.argv[1:3])
CACHE.mkdir(exist_ok=True, parents=True)
OUT.mkdir(exist_ok=True, parents=True)


def get(name, a=None, b=None):
    f = CACHE / (name.split('/')[-1] + ('' if a is None else f'.{a}-{b}'))
    if not f.exists():
        kw = {} if a is None else {'Range':f'bytes={a}-{b-1}'}
        r = requests.get(URL + name, headers=kw, timeout=60)
        r.raise_for_status()
        if a is not None:
            assert r.status_code == 206 and r.headers['Content-Range'].startswith(f'bytes {a}-{b-1}/')
            assert len(r.content) == b-a
        f.write_bytes(r.content)
    return f.read_bytes()


def header(name):
    h = get(name,0,256)
    n = int(h[252:256])
    assert float(h[244:252]) == 1 and int(h[184:192]) == 256*(1+n)
    labels = get(name,256,256*(1+n))
    def field(start, size, cast):
        return [cast(labels[n*start+i*size:n*start+(i+1)*size].strip()) for i in range(n)]
    names = field(0,16,lambda s:s.decode().upper())
    assert set(field(216,8,int)) == {256}
    ids = [names.index(x) for x in CENTRAL+LATERAL if x in names]
    nc = sum(x in names for x in CENTRAL)
    return n, int(h[236:244]), ids, nc


def power(name, n, ids, t):
    start = 256*(1+n)+t*512*n
    raw = get(name, start, start+14*512*n)
    x = np.frombuffer(raw, '<i2').reshape(14,n,256)[:,ids,:]
    x = x.transpose(1,0,2).reshape(len(ids),7,512)
    # Linear EDF calibration cancels in each within-channel power ratio.
    y = (x - x.mean(-1,keepdims=True))*np.hanning(512)
    p = abs(np.fft.rfft(y))**2
    return np.median([p[:,:,2*a:2*b].sum(-1) for a,b in BANDS],axis=2)


def case(i):
    folder = f'chb{i:02d}'
    ann = get(f'{folder}/{folder}-summary.txt').decode('latin1')
    for section in re.split(r'File Name:\s*',ann)[1:]:
        path = folder+'/'+section.splitlines()[0].strip()
        times = [int(x) for x in re.findall(r'Seizure\s*(?:\d+\s*)?(?:Start|End) Time:\s*(\d+)',section)]
        assert len(times)%2 == 0
        events = list(zip(times[::2], times[1::2]))
        for j,(a,b) in enumerate(events):
            shift = b-a+120
            if a-shift-15 < (events[j-1][1] if j else 0): continue
            n,length,ids,nc = header(path)
            if b+45 > (events[j+1][0] if j+1<len(events) else length): continue
            if nc<4 or len(ids)<12:continue
            grids=[]
            for off in [0,shift]:
                pre = power(path,n,ids,a-15-off)
                post = np.array([power(path,n,ids,b+w-off) for w in [1,16,31]])
                with np.errstate(divide='ignore',invalid='ignore'):
                    z=10*np.log10(post/pre)
                z[~np.isfinite(z)]=np.nan
                grids.append([np.nanmedian(z,axis=-1),np.nanmedian(z[:,:,:nc],axis=-1)])
            assert np.isfinite(grids).all()
            return np.array(grids)
    raise ValueError(f'No eligible event in folder {i}')


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=4) as pool:
        x = np.stack(list(pool.map(case, [i for i in range(1,24) if i!=21])))
    with (OUT/'offset_summary.tsv').open('w') as f:
        w=csv.writer(f, delimiter='\t',lineterminator='\n')
        w.writerow('grid montage start_s n delta_median_dB gamma_median_dB alpha_median_dB beta_median_dB delta_up gamma_up both_up both_down event_only control_only'.split())
        for m,label in enumerate(['full','central']):
            for k,t in enumerate([1,16,31]):
                y=x[:,:,m,k]
                joint=(y[:,:,:2]>0).all(axis=2)
                for grid,z in zip(['event','control','paired_difference'],[y[:,0],y[:,1],y[:,0]-y[:,1]]):
                    w.writerow([grid,label,t,len(z),*np.median(z,axis=0).round(4),*(z[:,:2]>0).sum(axis=0),
                                (z[:,:2]>0).all(axis=1).sum(),(z[:,:2]<0).all(axis=1).sum(),
                                (joint[:,0]&~joint[:,1]).sum(),(~joint[:,0]&joint[:,1]).sum()])

