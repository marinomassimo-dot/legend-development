"""Public aggregate only. Run conditional329.py CACHE OUT with source329.sha256.
Independent reimplementation of the exact profile weights. Conditional reallocation is descriptive.
"""
from source327 import mosaic,probe,EXTRA,HERE,np,Path,csv,sys,dump,baseline,coverage
from collections import defaultdict
tags=['Slc12a2','Slc12a5','Clcn2','Wwox']
def setup(cache):
    x,d,mice,lit,tg,gg,pv,col=mosaic(cache,'source329.sha256')
    y=np.column_stack([x[g]for g in tags])
    ctrl=[gg.index(n)for n in ('Wwox','Non_target','Safe_target')]
    keep=np.isin(tg,ctrl)
    gl=sum((x[g]>0).astype(int)for g in EXTRA+['Mlc1','Hepacam'])
    for rule in ('guide','qc','glial','dual','neighborhood'):
        sides=[]
        for subset in (pv,~pv):
            k=keep&subset
            if rule=='glial':k&=gl==0
            keys=[mice,col('batch')]
            axes=[(d,5),(col('guideUMIs'),3)]
            if rule in ('qc','dual'):axes.append((col('num_genes'),3))
            if rule=='dual':axes.append((col('pct_mt'),2))
            if rule=='neighborhood':keys.extend([col('predicted_group'),col('neighborhood')])
            for v,n in axes:keys.append(np.searchsorted(np.quantile(v[subset],np.arange(1,n)/n),v))
            groups=defaultdict(list)
            for i in np.flatnonzero(k):
                groups[tuple(v[i]for v in keys)].append(i)
            series=defaultdict(list)
            for key,ids in groups.items():
                iv=[np.array([j for j in ids if tg[j]==c],int)for c in ctrl]
                count=np.array([len(z)for z in iv])
                if min(count)==0:continue
                idx=np.concatenate(iv)
                series[key[0]].append((int(min(count)),count,idx))
            sides.append(series)
        a=sorted(sides[0].keys()&sides[1].keys())
        lm=[lit[sides[0][j][0][2][0]]for j in a]
        yield rule,a,lm,sides,y,d
def observed(a,sides,y,d):
    mat=np.zeros((len(a),2,3,len(tags)));u=np.zeros((2,3,len(tags)));n=np.zeros((2,3))
    for j,key in enumerate(a):
        for s,db in enumerate(sides):
            total=sum(z[0]for z in db[key])
            for w,c,idx in db[key]:
                for t,k in enumerate(np.split(idx,c.cumsum()[:-1])):
                    mat[j,s,t]+=(w/total)*(y[k]*1e6/d[k,None]).mean(0)
                    u[s,t]+=y[k].sum(0);n[s,t]+=len(k)
    return mat,u,n
def compute(z):
    with np.errstate(divide='ignore',invalid='ignore'):
        f=z[...,0:1,:]/z[...,1:3,:]
        ext=np.concatenate([f,(f[...,0]/f[...,1])[...,None]],axis=-1)
        return np.concatenate([ext,(ext[...,0,:,:]/ext[...,1,:,:])[...,None,:,:]],axis=-3)
def reallocate(a,sides,y,d,rng,N):
    total=np.zeros((N,2,3,len(tags)))
    for j in a:
        for s,db in enumerate(sides):
            mass=sum(z[0]for z in db[j])
            for w,c,ix in db[j]:
                v=y[ix]*1e6/d[ix,None]
                order=rng.permuted(np.broadcast_to(np.arange(len(ix)),(N,len(ix))),axis=1)
                for t,idx in enumerate(np.split(order,np.cumsum(c)[:-1],axis=1)):
                    total[:,s,t,:]+=v[idx].mean(1)*w/mass/len(a)
    return compute(total)
def run(cache,out):
    refs={(u['rule'],u['control'],u['gene']):u for u in csv.DictReader(open(HERE/'paired327.tsv'),delimiter='\t')
          if u['gene']in tags[:3]and u['rule']in ['guide','glial']}
    seen=[];rows=[];tests=[]
    rng=np.random.default_rng(20261230)
    for rule,a,lm,sides,y,d in setup(cache):
        mat,u,n=observed(a,sides,y,d)
        f=compute(mat.mean(0))
        jk=np.stack([compute(mat[np.arange(len(a))!=t].mean(0))for t in range(len(a))])
        for i,k in enumerate(['PV','SST','relative']):
            for j,c in enumerate('NS'):
                for z,g in enumerate(tags+['NKCC_over_KCC']):
                    m=f[i,j,z];v=jk[:,i,j,z];v=v[np.isfinite(v)]
                    if (rule,c,g)in refs:
                        sig=rule,c,g;r=refs[sig]
                        col=['pv','sst','pv_over_sst'][i]
                        baseline(col,m,float(r[col]),axes=[('mice',len(a)),('litters',len(set(lm)))],reference_axes=[('mice',int(r['mice'])),('litters',int(r['litters']))],settings=sig,reference_settings=sig,atol=1.1e-6)
                        if i==0:seen.append(sig)
                    cells=[int(n[i,0]),int(n[i,j+1])]if i<2 else ['NA','NA']
                    umi=[int(u[i,0,z]),int(u[i,j+1,z])]if i<2 and z<len(tags)else ['NA','NA']
                    support=['NA','NA']
                    if i<2 and z==len(tags):
                        q=compute(mat)[:,i,j,z];ok=np.isfinite(q)&(q>0)
                        support=[sum(ok),sum(q[ok]<1)]
                    rows.append([rule,k,c,len(a),len(set(lm)),g,*cells,*umi,m,len(v),min(v,default=np.nan),max(v,default=np.nan),*support])
        if rule in ('guide','glial','qc'):
            draws=np.concatenate([reallocate(a,sides,y,d,rng,250) for _ in range(40)])
            for i,k in enumerate(['PV','SST','relative']):
                for z,g in enumerate(tags+['NKCC_over_KCC']):
                    b=draws[:,i,:,z];obs=f[i,:,z];ok=np.all(np.isfinite(b)&(b>0),1)
                    x=b[ok];D=abs(np.log(x));boundary=abs(np.log(obs))
                    tests.append([rule,k,g,len(b),len(x),*obs,*np.sum(D>=boundary,axis=0),sum((D>=boundary).all(1)),
                                 sum(((D>=boundary)&(np.sign(np.log(x))==np.sign(np.log(obs)))).all(1))])
    assert coverage('paired327',refs,seen,required=refs,available=seen)['status']=='complete'
    dump(out/'conditional329.tsv','rule target control mice litters gene guide_profiles ctrl_profiles guide_umi ctrl_umi fold drop_valid drop_low drop_high individual_positive individual_below_one',rows)
    dump(out/'reassign329.tsv','rule target gene draws both_positive fold_N fold_S absolute_N absolute_S both_absolute both_same_direction',tests)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
