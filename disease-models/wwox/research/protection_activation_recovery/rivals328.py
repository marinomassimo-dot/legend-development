"""Public aggregate only. Run rivals328.py CACHE OUT with the cycle 327 mosaic inputs."""
from source327 import mosaic,probe,EXTRA,weighted,HERE,np,Path,csv,sys,dump,baseline,coverage
def screen(cache,out):
    x,d,mice,lit,tg,gg,pv,col=mosaic(cache,'source327.sha256')
    tags=probe+['Slc32a1','Gphn']
    y=np.column_stack([x[g]for g in tags])*1e6/d[:,None]
    refs={(u['rule'],u['control'],u['gene']):u for u in csv.DictReader(open(HERE/'paired327.tsv'),delimiter='\t') if u['gene']in probe}
    controls=[gg.index(n) for n in ('Non_target','Safe_target')]
    records=[];seen=[];results=[]
    flag=sum((x[g]>0).astype(int)for g in EXTRA);add=flag+(x['Mlc1']>0)+(x['Hepacam']>0)
    batch=col('batch');guides=col('guideUMIs')
    animal_litter=np.array([lit[np.flatnonzero(mice==a)[0]] if np.any(mice==a) else -1 for a in range(int(mice.max())+1)])
    assert np.array_equal(animal_litter[mice],lit)
    for rule in ['guide','depth','clean','cleaner','glial']:
        by=[]
        for cls in [pv,~pv]:
            k=cls.copy()
            if rule=='clean':k &= flag<2
            if rule=='cleaner':k &= flag==0
            if rule=='glial':k &= add==0
            keys=[mice[k],batch[k],np.searchsorted(np.quantile(d[cls],np.arange(1,5)/5),d[k])]
            if rule!='depth':keys.append(np.searchsorted(np.quantile(guides[cls],[1/3,2/3]),guides[k]))
            s=np.unique(np.column_stack(keys),axis=0,return_inverse=True)[1].ravel()
            ids,w,v=weighted(y[k],np.ones(k.sum(),bool),tg[k],controls,s)
            i=np.flatnonzero(k)[ids]
            accum=np.zeros((len(gg),len(animal_litter),3,len(tags)))
            mass=np.zeros(accum.shape[:2])
            np.add.at(accum,(tg[i],mice[i]),v*w[:,None,None])
            np.add.at(mass,(tg[i],mice[i]),w)
            by.append((mass,accum/np.where(mass>0,mass,1)[:,:,None,None]))
        joint=(by[0][0]>0)&(by[1][0]>0)
        jj=gg.index('Wwox');wn=int(sum(joint[jj]));wl=len(np.unique(animal_litter[joint[jj]]))
        cases=[]
        for t,geno in enumerate(gg):
            use=joint[t]
            n,l=int(use.sum()),len(np.unique(animal_litter[use]))
            if n<min(12,wn) or l<min(6,wl):continue
            av=np.stack([z[t,use].mean(0) for _,z in by])
            with np.errstate(divide='ignore',invalid='ignore'):
                folds=av[:,0,None,:]/av[:,[1,2],:]
                f=folds[0]/folds[1]
                adj=f/np.exp(np.log(f[:,[3,-2,-1]]).mean(1,keepdims=True))
            if geno=='Wwox':
                for jj,q in enumerate('NS'):
                    for j,g in enumerate(probe):
                        k=(rule,q,g);r=refs[k]
                        for name,val in zip(('pv','sst','pv_over_sst'),[*folds[:,jj,j],f[jj,j]]):
                            baseline(name,val,float(r[name]),axes=[('mice',n),('litters',l)],reference_axes=[('mice',int(r['mice'])),('litters',int(r['litters']))],settings=k,reference_settings=(r['rule'],r['control'],r['gene']),atol=1.1e-6)
                        seen.append(k)
                base=np.stack([f[:,:3],adj[:,:3]])
            else:cases.append((n,l,np.stack([f[:,:3],adj[:,:3]])))
        for pick in ['at_least','similar','broad']:
            temp=[a for n,l,a in cases if (pick=='at_least'and n>=wn and l>=wl)or (pick=='similar'and wn-3<=n<=wn+3 and l>=wl-1)or pick=='broad']
            for j,name in enumerate(['raw','ref']):
                a=np.stack(temp)[:,j]
                q=base[j];v=np.all(np.isfinite(a)&(a>0),axis=(1,2));a=a[v]
                assert np.all(np.isfinite(q)&(q>0))
                for label,b in [('N',[0]),('S',[1]),('both',[0,1])]:
                    lowcl=(a[:,b,0]<=q[b,0]).all(1)
                    highk=(a[:,b,1]>=q[b,1]).all(1)
                    lownk=(a[:,b,2]<=q[b,2]).all(1)
                    ratio=(a[:,b,2]/a[:,b,1]<=q[b,2]/q[b,1]).all(1)
                    results.append([rule,pick,name,label,wn,wl,len(temp),len(a),*q.ravel(),
                         sum(lowcl),sum(highk),sum(lownk),sum(highk&lownk),sum(ratio),sum(lowcl&highk&lownk)])
    assert coverage('paired327',refs,seen,required=refs,available=seen)['status']=='complete'
    dump(out/'rivals328.tsv','rule support scale control mice litters other valid cl_n kcc_n nkcc_n cl_s kcc_s nkcc_s low_cl high_kcc low_nkcc two ratio three',results)
if __name__=='__main__':screen(*map(Path,sys.argv[1:]))
