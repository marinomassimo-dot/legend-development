"""Re-call astrocyte-enriched nuclei in external mouse studies. No across-animal replication by redraw."""
from pathlib import Path
import numpy as np
from collections import defaultdict
import csv,sys,time
from extract import probes,line,flags
P=Path(__file__).parent
measured='Atp1a2 Atp1a1 Atp1a3 Atp1b1 Atp1b2 Fxyd1 Ckb Slc6a8 Slc1a2 Slc1a3 Slc9a1 Kcnj10 Gjb6 Gja1 Gfap Vim Pygb Gys1 Pgm1 Hk1 Pgk1 Mpc1 Mpc2'.split()
targets=measured+'Atp1a2/Atp1b2 Atp1a2/Atp1b1 Atp1a2/Slc1a2 Atp1a2/Slc1a3 Ckb/Atp1a2 Fxyd1/Atp1a2 Atp1b2/Atp1b1 Atp1a2/Ckb Atp1a1/Atp1a2 Ckb/Slc1a2 Slc6a8/Ckb Pygb/Gys1'.split()
panels=[line]+[s.split() for s in flags]+['Aqp1 Foxj1 Kl'.split(),'Gfap Vim Serpina3n C3 Lcn2'.split()]
panel=sorted(set(measured+sum(panels,[])))
lookup={g:i for i,g in enumerate(panel)}
indexes=[[lookup[g] for g in p] for p in panels]
def prepare(data):
    genes=data['genes'].tolist()
    a=data['z'];d=data['depth']-a[:,genes.index('Ttr')]
    mat=np.stack([a[:,genes.index(g)] if g in genes else np.zeros(len(a),int) for g in panel],axis=1)
    return mat,d,a[:,genes.index('Ttr')]
def gates(x):
    v=[(x[:,I]>0).sum(axis=1) for I in indexes]
    core=(sum(v[1:6])<=1)&(v[6]<=1)
    base=core&(v[0]>=3)
    return {'base':base,'strict':(sum(v[1:6])==0)&(v[6]==0)&(v[0]>=4),'quiet':base&(v[7]==0),'react':base&(v[7]>0)}
def table(mask,x,d):
    y=mask.astype(float)
    return np.r_[y.sum(),y@d,y@x[:,[lookup[g] for g in measured]]]
def checkone(row,folder,depth,draws,rep):
    rec=np.load(folder/(row['geo']+'_'+row['sample']+'.npz'))
    x,d,ttr=prepare(rec)
    raw=gates(x)
    if depth==0:
        q={k:table(m,x,d) for k,m in raw.items()}
        for lab,sel in [('lowTtr',ttr==0),('hiDepth',d>=3000),('middle',(d>=1500)&(d<3000)),('loDepth',d<1500)]:
            q[lab]=table(raw['base']&sel,x,d)
        return {k:v[None,:] for k,v in q.items()}
    # A nucleus with fewer than three original lineage tags can never re-enter.
    ok=(d>=depth)&((x[:,indexes[0]]>0).sum(axis=1)>=3)
    terms=x[ok];D=d[ok];ttr=ttr[ok]
    pack=[np.repeat(np.arange(len(panel)+1,dtype=np.uint8),np.r_[a,n-a.sum()]) for a,n in zip(terms,D)]
    assert len(panel)<255 and all(len(p)==n for p,n in zip(pack,D))
    rng=np.random.default_rng([221201,depth,rep])
    fixed=(D>=3000);nat=raw['base'][ok]
    bare=np.full(len(D),depth,dtype=float)
    q=defaultdict(list)
    for it in range(draws):
        red=np.empty_like(terms)
        for k,m in enumerate(pack):
            red[k]=np.bincount(m[rng.choice(len(m),depth,replace=False)],minlength=len(panel)+1)[:-1]
        a=gates(red)
        corr={'base':a['base'],'strict':a['strict'],'quiet':a['quiet'],'react':a['react'],'eligible3k':a['base']&fixed,'fixed3k':nat&fixed,'lowTtr':a['base']&(ttr==0)}
        for name,mask in corr.items():q[name].append(table(mask,red,bare))
    return {k:np.stack(v) for k,v in q.items()}
def reduce(records,mat):
    # Equal weight within arm, then equal weight across paired batches where available.
    blocks=sorted(set(r['block'] for r in records))
    ix={(b,j):[i for i,r in enumerate(records) if r['block']==b and int(r['loss'])==j] for b in blocks for j in (0,1)}
    blocks=[b for b in blocks if all(ix[b,j] for j in (0,1))]
    assert blocks and sum(len(ix[b,j]) for b in blocks for j in (0,1))==len(records)
    means=np.stack([[mat[ix[b,j]].mean(axis=0) for j in (0,1)] for b in blocks])
    def fold(m):
        with np.errstate(divide='ignore',invalid='ignore'):return m[1]/m[0]
    value=fold(means.mean(axis=0))
    alt=[fold(np.delete(means,k,axis=0).mean(axis=0)) for k in range(len(blocks))] if len(blocks)>1 else []
    if len(blocks)==1 and min(len(ix[blocks[0],j]) for j in (0,1))>1:
        alt=[fold(np.stack([mat[[i for i in ix[blocks[0],j] if i!=k]].mean(axis=0) for j in (0,1)])) for k in range(len(records))]
    return value,alt
def vec(arr,t):
    g,_,ref=t.partition('/')
    a=arr[:,:,2+measured.index(g)]
    b=arr[:,:,2+measured.index(ref)] if ref else arr[:,:,1]*1e-6
    return np.divide(a,b,out=np.full_like(a,np.nan),where=b>0)
def main():
    folder=Path(sys.argv[1])
    draws=int(sys.argv[2]) if len(sys.argv)>2 else 512
    samples=list(csv.DictReader(open(P/'models.tsv'),delimiter='\t'))
    groups=defaultdict(list)
    for i,r in enumerate(samples):groups[r['geo'],r['condition']].append((i,r))
    with (P/'external.tsv').open('w') as stream,(P/'original.tsv').open('w') as original:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        m=csv.writer(original,delimiter='\t',lineterminator='\n')
        w.writerow('geo stratum depth gate control loss nmin target finite draws median q05 q95 omitted_low omitted_high'.split())
        m.writerow(['geo','sample','gate','n','depth']+measured)
        for depth in (0,1500,3000):
            for (acc,s),grp in groups.items():
                group=[r for i,r in grp]
                start=time.time()
                raw=[checkone(r,folder,depth,draws,i) for i,r in grp]
                for gate in raw[0]:
                    paneldata=np.stack([x[gate] for x in raw])
                    if not depth:
                        for r,a in zip(group,paneldata):m.writerow([acc,r['sample'],gate,*map(int,a[0])])
                    nmin=np.min(np.median(paneldata[:,:,0],axis=1))
                    if nmin<3:continue
                    n=sum(int(r['loss']) for r in group)
                    for t in targets:
                        v,omit=reduce(group,vec(paneldata,t))
                        good=v[np.isfinite(v)]
                        alt=[np.median(x[np.isfinite(x)]) for x in omit if np.isfinite(x).any()]
                        qs=np.round(np.quantile(good,[.5,.05,.95]),5) if len(good) else ['NA']*3
                        w.writerow([acc,s,depth,gate,len(grp)-n,n,nmin,t,len(good),len(v),*qs,round(min(alt,default=np.nan),5),round(max(alt,default=np.nan),5)])
                stream.flush();original.flush()
                print(acc,s,depth,round(time.time()-start,1),flush=True)
if __name__=='__main__':main()
