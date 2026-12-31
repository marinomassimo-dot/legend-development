"""Descriptive conditional reference for selected mouse mosaic RNA. See labels383.md.
Usage CACHE BLOCKS LO HI (indices 0 through 50, step 1), then CACHE BLOCKS OUT. LO inclusive HI exclusive."""
from shared383 import *
GS='Mpc2 Mpc1 Slc2a3 Slc16a7 Syt2 Gad2 Gad1 Slc32a1 Kcnb1 Kcnc1'.split()
def design(c):
    gs,lab,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=fetch(c)
    fields={v["name"]:v for v in json.loads((c/'dataset.json').read_text())["metaFields"]}
    labels=np.array([v[0]for v in fields['predicted_subclass']['valCounts']])[cat[:,3]]
    data=np.column_stack([x[:,[gs.index(g)for g in GS]],d])
    groups=[];metadata=[]
    for flag in [ctx&pv,ctx&inh&~pv,ctx&exc]:
        b=support(flag,cat,a,d,5)
        ids=[]
        for t in b:
            k=t[0][0]
            m=np.concatenate(t)
            assert len(np.unique(src[m]))==len(np.unique(labels[m]))==1
            ids.append(len(groups))
            counts=list(map(len,t))
            groups.append((data[m],np.cumsum(counts),min(counts)/np.array(counts,dtype=float)))
            metadata.append((src[k],lit[k],labels[k].split()[1]))
        if len(groups)==len(ids):pp=ids
        elif np.array_equal(flag,ctx&exc):ee=ids
        else:ii=ids
    sets={};flow=[]
    for label,subset in [('otherI',ii),('Lamp5',[j for j in ii if metadata[j][2]=='Lamp5']),('Sst',[j for j in ii if metadata[j][2]=='Sst']),('two',[j for j in ii if metadata[j][2]in ('Lamp5','Sst')]),('E',ee)]:
        common=set(metadata[j][0]for j in pp)&set(metadata[j][0]for j in subset)
        ls=set(metadata[j][1]for j in pp if metadata[j][0]in common)
        sets[label]=[[j for j in g if metadata[j][0]in common] for g in (pp,subset)]
        flow.append([label,len(common),len(ls),*[sum(groups[j][1][0]for j in group)for group in sets[label]]])
    weights=np.zeros((len(groups),2*len(sets)))
    for k,jx in enumerate(sets.values()):
        for side in [0,1]:weights[jx[side],2*k+side]=1
    return groups,weights,flow
def draw(ds,seed):
    groups,wt,flow=ds
    rnd=np.random.default_rng(seed)
    n=1000 if seed else 1
    r=np.zeros((wt.shape[1],n,3,len(GS)+1))
    for k,(g,q,w) in enumerate(groups):
        kx=np.flatnonzero(wt[k])
        if not len(kx):continue
        order=np.broadcast_to(np.arange(len(g)),(n,len(g)))
        if seed:order=rnd.permuted(order,axis=1)
        # Sum the two smallest arms, derive the third by conservation.
        z=np.empty((n,3,g.shape[1]))
        major=np.argmax(np.diff(np.r_[0,q]))
        z[:,major]=g.sum(0)
        for t in range(3):
            if t==major:continue
            u=order[:,(q[t-1]if t else 0):q[t]]
            z[:,t]=g[u].sum(1)
            z[:,major]-=z[:,t]
        assert np.all(z>=0)
        r[kx]+=z*w[None,:,None]
    return r.reshape(len(flow),2,n,3,len(GS)+1)
def batch(ds,b,lo,hi):
    for i in range(lo,hi):
        p=b/f'micro_{i}.npy'
        if p.exists():continue
        v=draw(ds,0 if i==0 else 383216+i)
        t=p.with_suffix('.partial')
        with t.open('wb')as f:np.save(f,v)
        t.replace(p)
        if i%5==0:print(i,v.shape,flush=True)
def summary(ds,b,o):
    _,_,flow=ds
    data=np.concatenate([np.load(b/f'micro_{j}.npy')for j in range(51)],axis=2)
    assert data.shape==(5,2,50001,3,len(GS)+1)
    rows=[]
    for info,z in zip(flow,data):
        t=z[:,:,:,:-1]/z[:,:,:,[-1]]
        for k,ref in enumerate(('N','S'),1):
            u,v=t[0,:,0],t[0,:,k];w,y=t[1,:,0],t[1,:,k]
            first=u*y;second=v*w
            with np.errstate(divide='ignore',invalid='ignore'):
                x=(first-second)/(first+second)
                r=(u/v)[0];s=(w/y)[0];ratio=first[0]/second[0]
            keep=np.isfinite(x[1:]);usable=keep.all(1)
            assert usable.sum()>0
            center=np.nanmean(x[1:],axis=0);sd=np.nanstd(x[1:],axis=0)
            stat=np.abs((x-center)/sd)
            limit=stat[1:][usable].max(1)
            for i,g in enumerate(GS):
                good=stat[1:,i][keep[:,i]]
                v0=stat[0,i]
                if not np.isfinite(v0):continue
                vals=[r[i],s[i],ratio[i],x[0,i],v0,np.mean(good>=v0),np.mean(limit>=v0)]
                rows.append([*info,ref,g,*[round(t,6)if np.isfinite(t)else 'NA'for t in vals],len(good),len(limit)])
    with (o/'labels383.tsv').open('w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n')
        wr.writerow('vs mice litters taggedPV taggedOther ref gene ratioPV ratioOther relative stat scaled tail max_tail draws panel_draws'.split())
        wr.writerows(rows)
if __name__=='__main__':
    cache,blocks=map(Path,sys.argv[1:3])
    d=design(cache)
    if len(sys.argv)==5:batch(d,blocks,*map(int,sys.argv[3:]))
    else:summary(d,blocks,Path(sys.argv[3]))
