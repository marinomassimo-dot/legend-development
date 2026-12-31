"""Audit support before using any response amplitudes. Keep slice and probe pathway."""
from neighbor import *
from slots import dump
from statistics import median, mean
from math import isfinite
def finite(x):return x is not None and isfinite(x)
def protocol(t):
    if len(t)!=12 or [x[7] for x in t]!=list(range(12)):return 0,0
    dt=[1000*(t[i][9]-t[i-1][9])for i in range(1,12)]
    isi=dt[:7]+dt[8:]
    if min(isi)<=0 or (max(isi)-min(isi))>.25:return 0,0
    return round(1000/median(isi)),dt[7]
def scan(g,data):
    r={a[12]:a for a in g}
    resp={a[2]:a for a in data['response']}
    assert len(resp)==len(data['response'])
    sr=defaultdict(list)
    for p in data['pulses']:sr[p[0]].append(p)
    for k in sorted(sr):
        z=sorted(sr[k],key=lambda p:p[9])
        tracks=defaultdict(list)
        for t in z:tracks[t[3]].append(t)
        for j,t in enumerate(z):
            b=t[3]
            if b not in r or t[7]!=0:continue
            u0=tracks[b]
            hz,gap=protocol(u0)
            a=z[j-1][3] if j else None
            first=r[b]
            m=dict(cls=first[5],slice=first[1],target=first[6],B=first[2],pulse=t[6],rec=k,protocol=hz,prior=int(a in r and a!=b))
            if not m['prior']:
                yield m,None
                continue
            u=tracks[a];f,delay=protocol(u)
            complete=f==hz and f>0 and z[j-len(u):j]==u and u0[0]==t
            if not complete:
                yield m,None
                continue
            pulses=u+[t]
            rr=[resp.get(v[6])for v in pulses]
            x=rr[-1]
            difference=1000*(t[9]-u[-1][9])
            one=all(v[12]==1 and finite(v[13])for v in pulses)
            assert all(y is None or y[0]==r[v[3]][2] for v,y in zip(pulses,rr))
            qc=all(y and y[10] and finite(y[6]) and abs(y[6]+.055)<=.005 and y[5] in ('vc','ic') for y in rr)
            good=bool(qc and one)
            fit=all(y and finite(y[11]) for y in rr)
            if qc:
                assert all(y[5:7]==x[5:7] for y in rr)
            age=1000*(t[13]-u[-1][13]) if one else None
            block='S' if 120<=delay<=260 else 'L' if 990<=delay<=4010 else '-'
            m.update(A=r[a][2],bothPV=int(first[3]==r[a][3]=='pvalb'),ms=round(difference,4),spike_ms=round(age,4) if one else '',delay=round(delay,4),gapB=round(gap,4),block=block,mode=x[5] if x else 'na',single=int(one),qc=int(qc),good=int(good),fit=int(fit),complete=int(good and fit),all13=int(all(rr)))
            yield m,rr
def records(test=False):
    for k,g in inventory().items():
        if g[0][5] not in ('ex','in'):continue
        if test and not (dirn/(str(k)+'.json.gz')).exists():continue
        d=read(k);assert [list(r)for r in g]==d['routes']
        yield from scan(g,d)
def route(z):return tuple(z[k] for k in ('cls','slice','target','A','B','mode'))
def gates(data):
    for cls in ('ex','in'):
        z=[r for r in data if r['cls']==cls]
        if not z:continue
        def select(a,s):
            return dict(cls=cls,gate=s,slices=len(set(r['slice']for r in a)),targets=len(set(r['target']for r in a)),probes=len(set(r['B']for r in a)),opportunities=len(a))
        yield select(z,'all')
        yield select([r for r in z if r['prior']],'after_other')
        z=[r for r in z if 'ms' in r]
        yield select(z,'regular_both')
        for k in ['all13','qc','single','good','complete']:
            yield select([r for r in z if r[k]],k)
        for mode in ['ic','vc']:
            b=[r for r in z if r['protocol']==50 and r['mode']==mode and r['block']!='-']
            for filt in ['all13','qc','good','complete']:
                a=[r for r in b if r[filt]]
                yield select(a,mode+'50_'+filt)
                c=Counter((route(r),r['block'])for r in a)
                for n in [1,3]:
                    yield select([r for r in a if min(c[route(r),k]for k in 'SL')>=n],mode+'50_'+filt+'_both'+str(n))
def quantile(z,q):
    a=sorted(z)
    return a[round(q*(len(a)-1))] if a else ''
def clocks(data):
    for cls in ('ex','in'):
        for mode in ('ic','vc'):
            for filt in ('good','complete'):
                g=[r for r in data if r.get(filt) and r['cls']==cls and r['mode']==mode]
                if not g:continue
                for field in ('ms','spike_ms'):
                    for scope in (0,50):
                        sub=[r for r in g if not scope or r['protocol']==scope]
                        if not sub:continue
                        times=defaultdict(list)
                        for r in sub:
                            times[route(r),r['protocol']].append(r[field])
                        a=[r[field]for r in sub]
                        yield dict(cls=cls,mode=mode,gate=filt,hz=scope,field=field,n=len(a),minimum=min(a),p05=quantile(a,.05),med=median(a),p95=quantile(a,.95),maximum=max(a),near100=sum(75<=u<=125 for u in a),near250=sum(225<=u<=275 for u in a),routes_hz=len(times),range25=sum(max(t)-min(t)>=25 for t in times.values()),range100=sum(max(t)-min(t)>=100 for t in times.values()))
if __name__=='__main__':
    out=Path(sys.argv[1])
    data=[r for r,_ in records(len(sys.argv)>2)]
    dump(out/'adjacent_flow.tsv',list(gates(data)))
    dump(out/'adjacent_time.tsv',list(clocks(data)))
    dump(out/'adjacent.tsv',[z for z in data if 'ms'in z])
