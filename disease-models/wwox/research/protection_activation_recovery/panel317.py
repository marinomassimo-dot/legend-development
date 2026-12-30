"""Public mosaic. Run panel317.py UCSC_CACHE OUT with the cycle 316 inputs. No single-animal output."""
from carrier316 import load,weighted,dump,baseline,coverage,HERE,EXTRA,TARGETS,np,Path,csv,sys
def evaluate(cache,out):
    x,d,mice,lit,tg,gg,pv,col=load(cache,'uptake316.sha256')
    tags=TARGETS+['Gad2','Slc32a1','Gphn']
    y=np.column_stack([x[g]for g in tags])*1e6/d[:,None]
    refs={(u['rule'],u['control'],u['gene']):u for u in csv.DictReader(open(HERE/'paired316.tsv'),delimiter='\t')}
    controls=[gg.index(n) for n in ('Non_target','Safe_target')]
    records=[];seen=[];results=[]
    flag=sum((x[g]>0).astype(int)for g in EXTRA)
    batch=col('batch');guides=col('guideUMIs')
    animal_litter=np.array([lit[np.flatnonzero(mice==a)[0]] if np.any(mice==a) else -1 for a in range(int(mice.max())+1)])
    assert np.array_equal(animal_litter[mice],lit)
    for rule in ['guide','depth','clean','cleaner']:
        by=[]
        for cls in [pv,~pv]:
            k=cls.copy()
            if rule=='clean':k &= flag<2
            if rule=='cleaner':k &= flag==0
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
        for t,geno in enumerate(gg):
            use=joint[t]
            n,l=int(use.sum()),len(np.unique(animal_litter[use]))
            if n==0:continue
            av=np.stack([z[t,use].mean(0) for _,z in by])
            with np.errstate(divide='ignore',invalid='ignore'):
                folds=av[:,0,None,:]/av[:,[1,2],:]
                f=folds[0]/folds[1]
                adj=f/np.exp(np.log(f[:,-3:]).mean(1,keepdims=True))
            if geno=='Wwox':
                for jj,q in enumerate('NS'):
                    for j,g in enumerate(TARGETS):
                        k=(rule,q,g);r=refs[k]
                        for name,val in zip(('pv','sst','relative'),[*folds[:,jj,j],f[jj,j]]):
                            baseline(name,val,float(r[name]),axes=[('mice',n),('litters',l)],reference_axes=[('mice',int(r['mice'])),('litters',int(r['litters']))],settings=k,reference_settings=(r['rule'],r['control'],r['gene']),atol=6e-8)
                        seen.append(k)
            if n>=12 and l>=6:
                for j,name in enumerate(('raw','ref')):
                    a=[f,adj][j][:,[tags.index('Slc38a2'),tags.index('Slc6a1')]]
                    if np.all(np.isfinite(a)) and np.all(a>0):
                        records.append([rule,name,geno,n,l,*a.flatten()])
    assert coverage('paired316',refs,seen,required=['pv','sst','relative'],available=next(iter(refs.values())))['status']=='complete'
    for rule in ['guide','depth','clean','cleaner']:
        for name in ['raw','ref']:
            for n,l in [(12,6),(15,7),(20,8)]:
                support=[r for r in records if r[:2]==[rule,name] and r[3]>=n and r[4]>=l]
                base=[r for r in support if r[2]=='Wwox']
                if not base:continue
                q=np.array(base[0][5:]); a=np.array([r[5:] for r in support if r[2]!='Wwox'])
                passes=(a<=q)[:,[0,2]].all(1);ups=(a>=q)[:,[1,3]].all(1)
                contrast=(a[:,[1,3]]/a[:,[0,2]]>=q[[1,3]]/q[[0,2]]).all(1)
                results.append([rule,name,n,l,len(a),*q,int(passes.sum()),int(ups.sum()),int((passes&ups).sum()),int(contrast.sum())])
    dump(out/'panel317.tsv','rule method target mice litters a2_N a1_N a2_S a1_S',records)
    dump(out/'peers317.tsv','rule method min_mice min_litters others a2_N a1_N a2_S a1_S low38a2 high6a1 both ratio',results)
if __name__=='__main__':evaluate(*map(Path,sys.argv[1:]))
