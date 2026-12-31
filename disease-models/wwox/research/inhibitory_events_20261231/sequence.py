"""Actual commands during recovery and immediately before a probe.
All endpoints retain opportunities, no fitting by sign here. r2.1, mouse only.
"""
from interval import *
from datetime import datetime
import csv
gaps=(62.5,125,250,500,1000,2000,4000)
def nominal(dt):
    c=min(gaps,key=lambda v:abs(v-dt))
    return c if abs(dt-c)<=10 else 0
def cleanflag(p):return p[12]==1 and finite(p[13])
def getscore(pulses,resp):
    yy=[resp.get(x[6]) for x in pulses]
    single=int(all(cleanflag(x)for x in pulses))
    allrr=int(all(yy))
    qc=int(all(v and v[10] and finite(v[6]) and abs(v[6]+.055)<=.005 and v[5] in ('vc','ic') for v in yy))
    good=qc*single
    if qc:assert all(y[5:7]==yy[-1][5:7] for y in yy)
    fit=int(all(y and all(finite(y[j])for j in (11,14,16,17))for y in yy))
    return dict(single=single,allrr=allrr,qc=qc,good=good,fit=fit,strict=fit*good)
def one(g,z,who,d):
    # one train in a synchronous acquisition. All available intervening commands count.
    a=who[3];t=d[a];hz,gap=protocol(t)
    if hz!=50:return None
    own=g[a];post=own[13];n=nominal(gap)
    i=z.index(t[0]);j=z.index(t[7]);l=z.index(t[8])
    assert i<j<l
    prev=z[:i]
    mid=z[j+1:l]
    body=[p for p in z[i:j] if p[3]!=a]
    before=[p for p in prev if p[9]>=t[0][9]-.5]
    return dict(cls=own[5],slice=own[1],target=own[6],pair=own[2],rec=who[0],
        pulse=who[6],pv=int(own[3]=='pvalb'),gap=n,actual=round(gap,4),other=len(mid),body=len(body),
        own=sum(1 for p in mid if p[3]==post),own_one=sum(1 for p in mid if p[3]==post and cleanflag(p)),
        converging=sum(1 for p in mid if p[3]in g and p[3]!=a),pre_own=sum(p[3]==post for p in before),
        pre_other=sum(p[3]in g and p[3]!=a for p in before),last_gap=round((t[8][9]-z[l-1][9])*1000,3),
        previous=prev[-1][3] if prev else None,previous_ms=round((t[0][9]-prev[-1][9])*1000,3)if prev else None)
def runs(group,data):
    r={a[12]:a for a in group}
    assert len(r)==len(group)
    resp={a[2]:a for a in data['response']}
    sr=defaultdict(list)
    for p in data['pulses']:sr[p[0]].append(p)
    times={k:min(p[4] for p in z if p[4])for k,z in sr.items()}
    for rank,k in enumerate(sorted(sr,key=lambda k:times[k])):
        z=sorted(sr[k],key=lambda p:p[9])
        tracks=defaultdict(list)
        for t in z:tracks[t[3]].append(t)
        for a in r:
            if a not in tracks:continue
            t=tracks[a]
            m=one(r,z,t[0],tracks)
            if not m:continue
            m['elapsed']=round((datetime.fromisoformat(times[k])-datetime.fromisoformat(min(times.values()))).total_seconds(),3)
            m['rank']=rank
            m['mode']=resp[t[0][6]][5]if t[0][6]in resp else 'na'
            m.update(getscore(t[:9],resp))
            # preceding adjacent eight or four. No crossing any intervening pulse.
            p=m['previous']
            u=tracks.get(p,[])
            neighbor=None
            if p in r and p!=a and protocol(u)[0]==50:
                q=z.index(t[0])
                for name,block in [('four',u[8:]),('eight',u[:8])]:
                    if z[q-len(block):q]!=block:continue
                    delta=m['previous_ms']
                    neighbor=dict(neighbor=r[p][2],preceding=name,last=delta,hz=50,
                                  last_bin=250 if 225<=delta<=275 else 150 if 125<=delta<=175 else 0,
                                  bothPV=int(r[p][3]==r[a][3]=='pvalb'),neighbor_gap=nominal(protocol(u)[1]))
                    neighbor.update({'prev_'+kk:vv for kk,vv in getscore(block+[t[0]],resp).items()})
                    neighbor['early_ok']=getscore([u[0]],resp)['strict']
                    neighbor['block']=[resp.get(x[6])for x in block]
                    neighbor['initial']=resp.get(u[0][6])
            yield m,[resp.get(x[6])for x in t],neighbor
def allruns(partial=False):
    for k,g in inventory().items():
        if g[0][5] not in ('ex','in'):continue
        if partial and not (dirn/(str(k)+'.json.gz')).exists():continue
        yield from runs(g,read(k))
def select(g,**match):return [r for r in g if all(r[x]==v for x,v in match.items())]
def size(g,key):return len({r[key]for r in g})
def flow(g):
    for cls in ('ex','in'):
        c=select(g,cls=cls)
        for gap in ['all',*sorted(set(r['gap']for r in c))]:
            f=c if gap=='all' else select(c,gap=gap)
            for mode,gate in [('any','any'),('ic','good'),('ic','strict'),('vc','strict')]:
                a=f if mode=='any' else [u for u in f if u['mode']==mode and u[gate]]
                if not a:continue
                yield dict(cls=cls,gap=gap,mode=mode,gate=gate,slices=size(a,'slice'),targets=size(a,'target'),routes=size(a,'pair'),trains=len(a),
                        **{k:sum(r[k]>0 for r in a)for k in 'other body own own_one converging pre_own pre_other'.split()},
                        med_last=median(r['last_gap']for r in a),mixed_own=sum(len({u['own']>0 for u in a if u['pair']==i})>1 for i in {v['pair']for v in a}))
def neighbors(g):
    for cls in ('ex','in'):
        for mode in ('ic','vc'):
            for gate in ('prev_allrr','prev_qc','prev_good','prev_strict'):
                a=[r for r in g if r['cls']==cls and r['mode']==mode and r[gate]]
                for interval in [0,150,250]:
                    b=a if not interval else select(a,last_bin=interval)
                    if not b:continue
                    q=Counter((r['neighbor'],r['pair'],r['preceding'])for r in b)
                    for n in [0,1,3]:
                        d=[r for r in b if min(q[r['neighbor'],r['pair'],z]for z in ('four','eight'))>=n]
                        yield dict(cls=cls,mode=mode,gate=gate,lag=interval,min_each=n,slices=size(d,'slice'),targets=size(d,'target'),probes=size(d,'pair'),routes=len({(r['neighbor'],r['pair'])for r in d}),four=len(select(d,preceding='four')),eight=len(select(d,preceding='eight')),bothPV=sum(r['bothPV']for r in d))
if __name__=='__main__':
    out=Path(sys.argv[1])
    a=[];b=[]
    for r,_,n in allruns(len(sys.argv)>2):
        a.append(r)
        if n:b.append(dict(**r,**{j:y for j,y in n.items() if j not in ('block','initial')}))
    dump(out/'interleaved.tsv',a);dump(out/'interleaved_flow.tsv',list(flow(a)))
    dump(out/'neighbors.tsv',b);dump(out/'neighbors_flow.tsv',list(neighbors(b)))
