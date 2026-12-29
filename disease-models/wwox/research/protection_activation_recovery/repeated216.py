"""Cross-region tag sensitivity in public P47T, compared to GSE52564.
Run from repository root with python3 repeated216.py OUT
"""
from junction215 import *
from profiles177 import reference,profile
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def tagsets(names):
    tags=[s.split('_',1)[1]for s in names if s.startswith('CTX_')]
    cb=[s for s in tags if 'CB_'+s in names]
    assert len(set(tags))==10 and len(cb)==7
    return tags,cb
def design(names,tags,rs):
    return np.array([[names.index(r+'_'+t)for t in tags]for r in rs])
def test(v,tags):
    m,s,w,k=labels(['CTX_'+t for t in tags])
    vals=w@v
    dif=lambda p:v[p&m].mean()-v[p&~m].mean()
    y=dif(np.ones(len(v),bool))
    z=np.array([dif(np.arange(len(v))!=i)for i in range(len(v))])
    return [2**y,2**min(z),2**max(z),2**dif(s),2**dif(~s),2**vals[k],sum(abs(vals)>=abs(vals[k])-1e-12),len(vals)]
def run(out):
    names,data=counts();front=REGIONS[:3]
    alltag,shared=tagsets(names)
    a=[];b=[];c=[];d=[]
    targets=['GJA1','GJB6','GJC2','GJB1','KCNJ10','SLC1A2','SLC38A3','SLC7A11']
    for tags,mode in [(alltag,'three'),(shared,'complete')]:
        cols=design(names,tags,front if mode=='three'else REGIONS)
        genes=[g for g in data if np.all(data[g][cols]>0)]
        L=np.log2(np.array([data[g][cols]for g in genes]))
        ix={g:i for i,g in enumerate(genes)}
        globalcenter=np.median(L-L.mean(2,keepdims=True),axis=0)
        t={h:L[ix[h]]-globalcenter for h in targets}
        for z,r in panels.items():
            ref=np.mean([L[ix[g]]for g in r.split()],axis=0)
            for h in (['GJC2','GJB1']if z.startswith('OL')else ['GJA1','GJB6',*targets[4:]]):
                t[h+'/'+z]=L[ix[h]]-ref
        for g,h in [('GJA1','GJB6'),('GJC2','GJB1'),('GJA1','GJC2')]:
            t[g+'/'+h]=L[ix[g]]-L[ix[h]]
        for k,r in t.items():
            three=r[:3].mean(0)
            a.append([mode,k,'front',*test(three,tags)])
            if mode=='complete':
                a.extend([[mode,k,end,*test(arr,tags)]for end,arr in [('CB',r[3]),('CB_vs_front',r[3]-three),('four',r.mean(0))]])
        if mode!='three':continue
        sy,raw=reference();f=raw.mean(2)
        choices=[j for j,g in enumerate(sy)if g in ix and f[j].sum()>=1]
        A=profile(f[choices]);sy=[sy[j]for j in choices]
        Y=np.array([L[ix[g]]for g in sy])
        avg=Y.mean((1,2))
        u,v,w,k=labels(['CTX_'+t for t in tags]);score=w[k]
        logs=(Y-globalcenter).mean(1)@score
        arms=[]
        for h in ['GJA1','GJB6']:
            t0=sy.index(h)
            dist=np.linalg.norm(A-A[t0],axis=1)/np.sqrt(2)
            compact=np.array([(g not in ['GJA1','GJB6'])for g in sy])&(abs(avg-avg[t0])<=1)
            near=np.argsort(np.where(compact,dist,np.inf))[:50]
            assert compact[near].all()
            b.extend([[h,sy[j],dist[j],avg[j]-avg[t0],2**logs[j]]for j in near])
            arms.append(near)
            d.append([h,2**logs[t0],2**np.median(logs[near]),np.sum(logs[near]<=logs[t0]),len(near),dist[near[-1]]])
        truth=logs[sy.index('GJA1')]-logs[sy.index('GJB6')]
        for count in (10,25,50):
            vals=[logs[i]-logs[j]for i in arms[0][:count]for j in arms[1][:count]if i!=j]
            c.append([count,2**truth,len(vals),sum(x<=truth for x in vals),sum(abs(x)>=abs(truth)for x in vals),2**np.median(vals)])
    save(out,'tags','support gene contrast fold min_drop max_drop male female sexfold extreme assignments',a)
    save(out,'peers','gene neighbor distance log_abundance_gap adjusted',b)
    save(out,'pairs','top observed n at_or_lower abs_at_least median',c)
    save(out,'margin','gene adjusted median_peers at_or_lower n max_distance',d)
if __name__=='__main__':run(Path(sys.argv[1]))
