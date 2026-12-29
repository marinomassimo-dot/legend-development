"""Public cortical Pvalb perturbation-label comparison. Aggregate outputs only.
python3 specific250.py CACHE OUT
Same deposited cells as 248/249. No identification of individuals. Conditional resampling
is for sensitivity to composition and sampling noise only. No causal inference or significance.
"""
from pathlib import Path
import numpy as np
from density250 import meta_reader
from interaction249 import dump
from collections import defaultdict, Counter
import statecell,sys,zlib,hashlib
ARM=['Wwox','Non_target','Safe_target']
N=4096
def fetch(cache,symbols,sub='052 Pvalb Gaba'):
    # Use already validated public objects. See oxidant248 for the download paths.
    for row in Path(__file__).with_name('oxidant248.sha256').read_text().splitlines():
        h,f=row.split()
        assert hashlib.sha256((cache/f).read_bytes()).hexdigest()==h,f
    meta,name=meta_reader(cache)
    table=name('gene_target')
    cat=meta('gene_target')
    inc=~np.isin(cat,[table.index(u) for u in ['Unassigned','Multiple']])
    ctx=(meta('region_level2')==name('region_level2').index('Isocortex'))
    tag=meta('predicted_subclass')
    for cell in ['046 Vip Gaba','052 Pvalb Gaba','051 Pvalb chandelier Gaba','053 Sst Gaba']:
        print(cell,np.bincount(cat[inc&ctx&(tag==name('predicted_subclass').index(cell))],minlength=len(table))[[table.index(v)for v in ARM]])
    take=inc&ctx&(tag==name('predicted_subclass').index(sub))
    src=meta('source')[take]
    batch=meta('batch')[take]
    info=statecell.animals(cache/'media-3.xlsx')
    lit=np.array([info[key][0]for key in name('source')])[src]
    d=meta('numRNAUMIs')[take].astype(float)
    cols=[]
    for symbol in symbols:
        buf=zlib.decompress((cache/(symbol+'.bin')).read_bytes())
        pos=2+int.from_bytes(buf[:2],'little')
        assert buf[2:pos].decode()==symbol
        raw=np.expm1(np.frombuffer(buf,dtype='<f4',offset=pos)[take].astype(float))*d/1e4
        assert np.min(raw)>=0 and np.abs(np.rint(raw)-raw).max()<.001
        cols.append(np.rint(raw))
    raw=np.array(cols).T
    return table,cat[take],src,batch,lit,d,raw
def subsample(v,m,rng,n):
    # Independent row-wise draws without replacement within a fixed control stratum.
    if m==len(v):return v.mean(0)
    if m==1:return v[rng.integers(len(v),size=n)]
    if 2*m>len(v):return (v.sum(0)-(len(v)-m)*subsample(v,len(v)-m,rng,n))/m
    idx=rng.integers(len(v),size=(n,m))
    for j in range(1,m):
        bad=np.flatnonzero(np.any(idx[:,:j]==idx[:,j,None],axis=1))
        while len(bad):
            idx[bad,j]=rng.integers(len(v),size=len(bad))
            bad=bad[np.any(idx[bad,:j]==idx[bad,j,None],axis=1)]
    return v[idx].mean(1)
def evaluate(block,controls,src,lit,q,rng):
    shared=[k for k in block if k in controls[0] and k in controls[1]]
    if not shared:return
    per=Counter()
    for k in shared:per[src[block[k][0]]]+=min(len(h[k]) for h in [block]+controls)
    sizes=0
    z=np.zeros((lit.max()+1,3,q.shape[1]))
    den=np.zeros(len(z))
    sim=np.zeros((2,N,2))if rng else None
    for k in shared:
        cells=[h[k]for h in [block]+controls]
        m=min(map(len,cells))
        sizes+=len(cells[0])
        j=cells[0][0]
        w=m/per[src[j]]
        den[lit[j]]+=w
        for arm,idx in enumerate(cells):
            v=q[idx]
            z[lit[j],arm]+=w*v.mean(0)
            if rng and arm:sim[arm-1]+=w*subsample(v[:,:2],m,rng,N)
    ok=den>0
    z=z[ok];den=den[ok]
    assert np.isclose(den.sum(),len(per))
    full=z.sum(0)/len(per)
    with np.errstate(divide='ignore',invalid='ignore'):
        loo=(z.sum(0)[None]-z)/(len(per)-den[:,None,None])
        u=full[0]/full[1:]
        absdiff=full[0]-full[1:]
        nl=np.concatenate([full[None],loo])
        dif=nl[:,0,None]-nl[:,1:]
        # guaranteed minimum effect in the post-selected direction over omitted litters
        worst=np.min(dif*np.array([1,-1,1,-1]),axis=0)
        metric=np.stack([u,absdiff,worst],axis=0)
        if rng:
            sim/=len(per)
            dev=sim-full[1:,None,:2]
            area=(dev>=absdiff[:,None,:2])*np.array([1,0])+(dev<=absdiff[:,None,:2])*np.array([0,1])
            surv=(area.sum(1)+1)/(N+1)
        else:surv=np.full((2,2),np.nan)
    return np.array([sizes,len(per),len(z),sum(per.values())]),full,metric,surv
def run(cache,out):
    tbl,g,s,b,lit,d,x=fetch(cache,['Kcnq5','Gpx1'])
    controls=[tbl.index(c)for c in ARM[1:]]
    ctrl=np.isin(g,controls)
    q=np.c_[1e6*x/d[:,None],(x>0).astype(float)]
    results=[];info=[]
    for bins in [5,1,10]:
        depth=np.searchsorted(np.quantile(d[ctrl],np.arange(1,bins)/bins),d)
        _,k=np.unique(np.c_[s,b,depth],axis=0,return_inverse=True)
        groups=defaultdict(lambda:defaultdict(list))
        for i,(tag,h)in enumerate(zip(g,k.ravel())):groups[tag][h].append(i)
        c=[groups[h]for h in controls]
        others=sorted(set(groups)-set(controls)-{tbl.index('Wwox')})
        labels=[tbl.index('Wwox')]+others
        res=[]
        for tag in labels:
            rng=np.random.default_rng([20261229250,int(tag)])if bins==5 else None
            row=evaluate(groups[tag],c,s,lit,q,rng)
            if row is not None:res.append(row)
        print('depth bins',bins,'on support',len(res),'labels',len(labels),flush=True)
        for typ in ['all','size','tight']:
            base=res[0][0]
            filt=[r for r in res[1:]if (typ=='all' or
                  (typ=='size' and .75*base[0]<=r[0][0]<=1.25*base[0] and r[0][1]>=.75*base[1]) or
                  (typ=='tight' and .9*base[0]<=r[0][0]<=1.1*base[0] and .9*base[1]<=r[0][1]<=1.1*base[1]))]
            if not filt:continue
            cnt,full,eff,surv=map(np.array,zip(*([res[0]]+filt)))
            for j in range(2):
                info.append([bins,typ,j+1,len(labels)-1,len(res)-1,len(filt),*base,*full[0,0],*full[0,j+1],*surv[0,j]])
            for mode,w in [('fold',eff[:,0]),('add',eff[:,1]),('worst',eff[:,2])]+([('resample',surv)] if bins==5 else []):
                t=w.shape[2]
                sign=np.ones(t) if mode=='worst' else (-np.ones(t) if mode=='resample' else np.array([1,-1,1,-1]))
                reach=(w[1:]*sign>=w[0]*sign)
                valid=np.isfinite(w[1:])&np.isfinite(w[0])
                for name,ids in [('Kcnq5',[0]),('Gpx1',[1]),('joint',[0,1])]+([('Kcnq5_detect',[2]),('Gpx1_detect',[3]),('joint_detect',[2,3])] if t==4 else []):
                    for comp,js in [('NT',[0]),('safe',[1]),('both',[0,1])]:
                        ok=valid[:,js][:,:,ids].all((1,2))
                        high=reach[:,js][:,:,ids].all((1,2))
                        ct=(ok&high).sum()
                        results.append([bins,typ,comp,mode,name,len(filt),ok.sum(),ct,ct/ok.sum()if ok.any()else np.nan])
    dump(out/'benchmark250.tsv','depth reference control measure target labels valid as_far fraction',results)
    dump(out/'ref250.tsv','depth reference control available overlap labels profiles mice litters weight K_W G_W dK_W dG_W K_C G_C dK_C dG_C tail_K tail_G',info)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
