"""Public cached M1 recordings. Run with cache (M), scratch from fixed361.py, derived output.
The point analysis also prepares stratified assignments for cluster373.py."""
import numpy as np
from pathlib import Path
import os,json,csv,sys
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from collections import Counter
TYPES=['Pvalb','IT','Sst']
GRID=list(range(60,501,40))+[600,800,1000,1060]
def dump(f,h,r):
    with open(f,'w') as stream:
        put=csv.writer(stream,delimiter='\t',lineterminator='\n').writerow
        put(h.split())
        for row in r:
            assert len(h.split())==len(row),(h,row)
            put(['NA' if isinstance(v,(np.floating,float)) and not np.isfinite(v) else round(float(v),6) if isinstance(v,(np.floating,float)) else v for v in row])
def rows(m,q):
    a=sorted([r for r in json.loads((q/'fixed_exon.json').read_text())if r['keep'] and r['pA']==100 and r['group']in TYPES],key=lambda t:t['asset'])
    assert len(set(r['asset']for r in a))==len(a)
    for r in a:
        z=json.loads((m/'post'/(r['asset']+'.json')).read_text())['records']
        n=Counter(s['amp']for s in z)
        r['pulses']={s['amp']:s for s in z if n[s['amp']]==1 and -105<s['v']<-38 and abs(s['drift'])<5 and s['pre_max']<-20}
        assert r['pulses'][100]['base']==r['base']
    return a
def sweep(a,pr,g,lo,det='base'):
    take=[r for r in a if r['group']==g and r['prep']==pr]
    u=[r for r in take if lo in r['pulses']and lo+40 in r['pulses']]
    if not u:return
    def col(p,v):
        return np.array([s['pulses'][p][v]for s in u],dtype=float)
    def step(p):return col(p,det)[:,[0,3,4]].astype(int).T
    l,h=lo,lo+40
    n,b,d=step(l);N,B,D=step(h)
    earlynew=(b==0)&(B>0)
    fullnew=(n==0)&(B>0)
    lose=(d>0)&(D==0)
    pos=(B>b)&(D<d)
    def median(key,mask):return np.median(col(h,key)[mask])if mask.any()else np.nan
    desc=[pr,g,lo,det,len(take),len(u),len(set(k['mouse'] for k in u)),sum(col(l,'i')<col(h,'i')),sum(b>0),sum(B>0),sum(d>0),sum(D>0),sum(d==0),sum((d==0)&(D>0)),sum(lose),sum(earlynew),sum(earlynew&(D>0)),sum(n==0),sum(fullnew),sum(fullnew&(D>0)),sum((n==0)&(N>0)),sum((n==0)&(D>0)),sum((b>0)&(d>0)),sum((b>0)&(d>0)&(B>0)&(D>0)),sum(B>b),sum(pos),sum((B>b)&lose),sum(D<d),sum(D>d),np.mean(B-b),np.mean(D-d),np.median(D-d),median('edge',lose),median('edge',(d>0)&(D>0)),median('edge',pos),median('peak',lose),median('noise',lose),sum(lose&(col(h,'edge')>-40)),sum(lose&(B>0))]
    return desc
def features(a):
    ids=sorted(set(r['mouse']for r in a))
    for j,r in enumerate(a):
        r.update(idx=j,mid=ids.index(r['mouse']))
    return ids,np.array([r['mid']for r in a])
def plan(a,pr,lo,t):
    l,h=lo,lo+40
    u=[r for r in a if r['prep']==pr and r['group']in ('Pvalb',t) and l in r['pulses'] and h in r['pulses']]
    if not u: return
    idx=np.array([r['idx'] for r in u])
    def f(p,key):return np.array([r['pulses'][p][key]for r in u],float)
    b,d=f(l,'base')[:,3:5].astype(int).T
    B,D=f(h,'base')[:,3:5].astype(int).T
    # Fixed independent scaling, equal contribution for the chosen unit changes.
    x=np.array([[r['age']/30,r['pulses'][l]['v']/5,np.log2(r['r'])]for r in u])
    y=np.column_stack([D-d,B-b,d,D,(D>0).astype(float)-(d>0),x])
    assert np.isfinite(x).all() and np.isfinite(y).all()
    g=np.array([r['group']=='Pvalb'for r in u])
    layer=np.array([int(r['layer']=='5')for r in u])
    assert all(r['layer']in ('5','2/3')for r in u)
    for label in ('layer','initial','both'):
        strata={}
        for i in range(len(u)):
            key=(layer[i],) if label=='layer'else (layer[i],b[i]) if label=='initial' else (layer[i],b[i],B[i])
            strata.setdefault(key,([],[]))[int(not g[i])].append(i)
        for tag in (('all',)if label=='layer'else('quiet','active')):
            eligible=np.ones(len(u),bool)if tag=='all'else ((b==0)if tag=='quiet'else(b>0))
            blocks=[]
            for key,(s,j)in strata.items():
                if not s or not j or not eligible[s[0]]:continue
                cost=cdist(x[s],x[j],metric='cityblock')
                blocks.append((np.array(s),np.array(j),cost))
            yield (pr,t,lo,label,tag),[sum(g&eligible),sum(~g&eligible)],(idx,y,blocks)
def match(block,weights=None):
    idx,y,blocks=block
    rows=[];cols=[];simple=0
    if weights is not None:
        w=weights[idx]
    for s,j,cost in blocks:
        if weights is None:
            rows0,cols0=linear_sum_assignment(cost)
        else:
            ss=np.repeat(np.arange(len(s)),w[s]);tt=np.repeat(np.arange(len(j)),w[j])
            if not len(ss) or not len(tt):continue
            si,ti=linear_sum_assignment(cost[np.ix_(ss,tt)])
            rows0,cols0=ss[si],tt[ti]
        rows.extend(s[rows0]);cols.extend(j[cols0])
        if weights is None:simple+=len(rows0)*(y[s,0].mean()-y[j,0].mean())
    if not rows:return None
    diff=y[rows]-y[cols]
    if weights is not None:return [len(rows),diff[:,0].mean(),diff[:,1].mean(),diff[:,4].mean()]
    return [len(rows),y[rows,0].mean(),y[cols,0].mean(),diff[:,0].mean(),simple/len(rows),diff[:,1].mean(),diff[:,2].mean(),diff[:,3].mean(),diff[:,4].mean(),*np.abs(diff[:,5:]).mean(axis=0)*[30,5,1]]
def jobs(a,pr):
    return [x for t in ('IT','Sst')for lo in GRID for x in plan(a,pr,lo,t)]
def point(m,q,o):
    a=rows(m,q)
    z=[s for pr in ('room','warm')for g in TYPES for det in ('base','low','high')for lo in GRID if (s:=sweep(a,pr,g,lo,det))]
    dump(o/'drive373.tsv','prep group pA detector anchor n mice ascending early0 early1 late0 late1 absent0 gained lost new_early new_to_late silent0 silent_to_early silent_to_both silent_to_any silent_to_late both0 both_retained more_early more_early_less_late more_early_lost less_late more_late d_early d_late median_d_late lost_edge retained_edge paradox_edge lost_peak lost_noise lost_depolarized lost_early1',z)
    ids,mid=features(a)
    w=[]
    for pr in ('room','warm'):
        for key,den,block in jobs(a,pr):
            c=match(block)
            w.append([*key,*den,*(c if c is not None else [0]+[np.nan]*11)])
    dump(o/'matched373.tsv','prep comparator pA conditioning initial pvalb other pairs gain_pv gain_other d_late d_weighted d_early diff_late0 diff_late1 d_probability mad_age mad_voltage mad_log2r',w)
if __name__=='__main__':point(*map(Path,sys.argv[1:]))
