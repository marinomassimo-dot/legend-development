"""Evaluate absolute counts and timing in the predetermined feasibility subset."""
import numpy as np
from trace190 import *
from collections import Counter
from iso181 import write_table

def samples(src,cache):
    cells,m,e,a=select(src,cache,'room')
    sig={k.split('.')[0]:h for h,k in (l.split() for l in Path(__file__).with_name('raw190.sha256').read_text().splitlines())}
    assert len(sig)==40
    for j,f,k in cells[:40]:
        with gzip.open(rawpath(cache,'room',k)) as z:r=json.load(z)
        assert r['asset']==a[k]['asset_id'] and sig[r['asset']]==r['sha256']
        yield f,k,m[k],e[k],r['sweeps']

def timing(w,level='main'):
    if level=='main':return np.array([a[0]for a in w['events']],float)
    if level=='zero':return np.array(w['zero'],float)
    if level=='slope':return np.array([a[1] for a in w['events']],float)
    raise ValueError(level)

def maximum(sweeps,level='main',clean=True):
    curr=[u for u in sweeps if u['q']>0]
    idx=np.argmax([len(timing(u,level)) for u in curr])
    while idx>0 and clean and curr[idx]['outside']:idx-=1
    return curr[idx]

def match(a,b,s):
    if a<1 or b<0:return False
    return abs(b/a-s)<1e-6

def partition(x,n):
    return int(np.sum(x<n/2)),int(np.sum(x>=n/2))

def width(u):
    v=u['events'];w=u['n']
    a=np.array([i[4] if i[4]!=None else np.nan for i in v])
    p=np.array([i[3] for i in v])
    amp=np.array([i[3]-i[2] for i in v])
    t=timing(u)
    first=(t<w/6);late=(t>=w*5/6)
    if first.sum()<2 or late.sum()<2:return None
    if not all(np.isfinite(a[d]).sum()>=2 for d in (first,late)):return None
    return [np.nanmedian(z[mask])for z in [a,p,amp] for mask in [first,late]]

def med(values):
    v=[x for x in values if np.isfinite(x)]
    return round(float(np.median(v)),5) if v else 'NA'

def report(src,cache,out):
    inputs=list(samples(src,cache));index=[];amplitudes=[];delay=[]
    for group in ('Pvalb','Sst'):
        sub=[r for r in inputs if r[0]==group]
        assert len(sub)==20
        for level in ('main','zero','slope'):
            for clean in (True,False):
                stats=defaultdict(list)
                for f,k,m,e,w in sub:
                    u=maximum(w,level,clean)
                    s=float(e['Spike frequency adaptation'] or 'nan')
                    n=int(float(e['Max number of APs'])-float(e['Wildness']))
                    x=timing(u,level)
                    a,b=partition(x,u['n'])
                    assert len(x)==a+b
                    if not np.isfinite(s):continue
                    fits=lambda z:abs(z/(1+s)-round(z/(1+s)))<1e-6
                    expected=('ambiguous' if fits(n-1) else 'all') if fits(n) else 'one'
                    tests=[match(a,b,s),match(a-1,b,s),match(a,b-1,s)]
                    tag='different_n' if n!=a+b else (['all','early','late'][tests.index(True)] if sum(tests)==1 else 'other')
                    scale=1000/u['rate'];delta=s-b/a if a else np.nan
                    stats[expected].append((tag,x[0]*scale,x.min()<0,np.any(x==u['n']/2),delta))
                    if level=='main' and clean:
                        delay.append([f,expected,tag,x[0]*scale,u['q'],a,b,b/a,s,delta])
                for e,rs in sorted(stats.items()):
                    count=Counter(x[0]for x in rs)
                    index.append([group,level,int(clean),e,len(rs),*[count[t]for t in ('different_n','all','early','late','other')],
                                  med([x[1]for x in rs]),sum(x[2]for x in rs),sum(x[3]for x in rs),med([x[4] for x in rs])])
        for fixed in ('max','relative','common'):
            rows=[]
            for f,k,m,e,w in sub:
                pos=[u for u in w if u['q']>0]
                rh=min(u['q']for u in pos if u['events'])
                u=maximum(w) if fixed=='max' else min(pos,key=lambda t:abs(t['q']-(2*rh if fixed=='relative' else 400)))
                if fixed=='relative' and u['q']!=2*rh:continue
                if fixed=='common' and u['q']!=400:continue
                t=timing(u);n=u['n']
                a,b=partition(t,n)
                early=int((t<n/6).sum());late=int((t>=n*5/6).sum())
                wf=width(u)
                rows.append([m['Mouse'],rh,u['q'],a,b,b/a if a>0 else np.nan,early,late,late==0,wf])
            wfs=[x[-1] for x in rows if x[-1] is not None]
            amplitudes.append([group,fixed,len(rows),len(set(x[0]for x in rows)),*[med(t)for t in list(zip(*rows))[1:8]],sum(x[8] for x in rows),len(wfs),
                *[med([t[i+1]-t[i]for t in wfs])for i in [0,2,4]],sum(t[1]>t[0] for t in wfs)])
    write_table(out/'crossings190.tsv','family method backstep expected cells different_n fits_all fits_early fits_late otherwise latency_ms pre_onset at_midpoint delta_SFA',index)
    write_table(out/'wave190.tsv','family drive cells mice rheo q first_half last_half SFA first_100 last_100 late_zero width_pairs change_ms change_peak change_amplitude wider',amplitudes)
    table=[]
    for f in ('Pvalb','Sst','combined'):
        for t in ('all','one'):
            sub=[x for x in delay if (x[0]==f or f=='combined') and x[1]==t]
            table.append([f,t,len(sub),*[med(col) for col in list(zip(*sub))[3:]],sum(x[3]<3 for x in sub)])
    write_table(out/'early190.tsv','family expected cells latency_ms current_pA early late direct published difference onset_below_3ms',table)
if __name__=='__main__':report(*map(Path,sys.argv[1:]))
