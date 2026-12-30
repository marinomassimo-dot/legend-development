"""Public aggregate only. Run history318.py UCSC_CACHE OUT with cycle 316 inputs plus group318.sha256."""
from carrier316 import load,weighted,dump,baseline,coverage,HERE,TARGETS,np,Path,csv,sys
def hcn(out):
    # PMID 43105255 supplemental tables 1, 5, 6, 9. Paired inference not reconstructed.
    # input resistance (Mohm), RMP, threshold, rebound (mV)
    grid=[(1,'ZD7288',1.,(98.8,-66.7,-45.8,3.9),(166.9,-71.1,-46.3,.1)),
          (5,'Org-2D',1.5,(102.5,-64.3,-46.2,5.9),(165.8,-68.8,-46.4,5.8)),
          (6,'J&J12e',1.5,(88.8,-64.4,-44.8,5.1),(148.9,-69.6,-45.3,6.8)),
          (9,'NB6',1.,(98.,-66.5,-49.7,5.3),(102.4,-63.9,-48.6,4.6))]
    rows=[]
    for table,name,duration,c,d in grid:
        def gaps(a):return a[2]+70-a[3],a[2]-a[1]
        rows.append([table,name,duration,d[0]/c[0],d[1]-c[1],d[3]-c[3],*gaps(c),*gaps(d),gaps(d)[0]-gaps(c)[0],gaps(d)[1]-gaps(c)[1]])
    dump(out/'hcn318.tsv','table agent seconds R_ratio rest_delta rebound_delta gap_step_control gap_rest_control gap_step_agent gap_rest_agent step_delta restgap_delta',rows)

def evaluate(cache,out):
    x,d,mice,lit,tg,gg,pv,col=load(cache,'group318.sha256')
    tags=TARGETS+['Atf4','Slc6a6','Ddit3','Ppp1r15a','Gad2','Kcnc1','Pvalb','Sst']
    y=np.column_stack([x[g]for g in tags])*1e6/d[:,None]
    refs={(u['control'],u['gene']):u for u in csv.DictReader(open(HERE/'paired316.tsv'),delimiter='\t') if u['rule']=='guide'}
    controls=[gg.index(n) for n in ('Non_target','Safe_target')]
    loss=gg.index('Wwox')
    records=[];seen=[];results=[]
    batch=col('batch');guides=col('guideUMIs')
    animal_litter=np.array([lit[np.flatnonzero(mice==a)[0]] if np.any(mice==a) else -1 for a in range(int(mice.max())+1)])
    assert np.array_equal(animal_litter[mice],lit)
    # Exploratory detection states. Labels refer only to the RNA markers, not anatomically verified subtypes.
    for rule,pairs in [('guide',[]),('name',[('Pvalb','Sst')]),('A',[('Tac1','Npy')]),('B',[('Pthlh','Calb2')]),
                       ('C',[('Igfbp7','Chodl')]),('AB',[('Tac1','Npy'),('Pthlh','Calb2')]),
                       ('ABC',[('Tac1','Npy'),('Pthlh','Calb2'),('Igfbp7','Chodl')])]:
        by=[]
        for j,cls in enumerate([pv,~pv]):
            k=cls & np.isin(tg,[loss,*controls])
            keys=[mice[k],batch[k],np.searchsorted(np.quantile(d[cls],np.arange(1,5)/5),d[k]),np.searchsorted(np.quantile(guides[cls],[1/3,2/3]),guides[k])]
            keys.extend((x[p[j]][k]>0) for p in pairs)
            s=np.unique(np.column_stack(keys),axis=0,return_inverse=True)[1].ravel()
            ids,w,v=weighted(y[k],np.ones(k.sum(),bool),tg[k],controls,s)
            i=np.flatnonzero(k)[ids]
            assert np.all(tg[i]==loss)
            accum=np.zeros((len(animal_litter),3,len(tags)))
            mass=np.zeros(accum.shape[:1])
            np.add.at(accum,mice[i],v*w[:,None,None])
            np.add.at(mass,mice[i],w)
            by.append((mass,accum/np.where(mass>0,mass,1)[:,None,None]))
        same=(by[0][0]>0)&(by[1][0]>0)
        n,l=int(same.sum()),len(np.unique(animal_litter[same]))
        if n<2:continue
        def folds(ix):
            av=np.stack([z[ix].mean(0) for _,z in by])
            with np.errstate(divide='ignore',invalid='ignore'):
                ratios=av[:,0,None,:]/av[:,[1,2],:]
                return np.stack([ratios[0],ratios[1],ratios[0]/ratios[1]])
        f=folds(same)
        sub=np.array([folds(same&(animal_litter!=a))[-1] for a in np.unique(animal_litter[same])])
        for jj,q in enumerate('NS'):
            for j,g in enumerate(tags):
                if rule=='guide' and g in TARGETS:
                    k=(q,g);r=refs[k]
                    for name,val in zip(('pv','sst','relative'),f[:,jj,j]):
                        baseline(name,val,float(r[name]),axes=[('mice',n),('litters',l)],reference_axes=[('mice',int(r['mice'])),('litters',int(r['litters']))],settings=k,reference_settings=(r['control'],r['gene']),atol=6e-8)
                    seen.append(k)
                u=sub[:,jj,j];ok=u[np.isfinite(u)]
                records.append([rule,q,g,n,l,*f[:,jj,j],len(ok),min(ok,default=np.nan),max(ok,default=np.nan)])
            # no pseudocount. Compare cross products within the same mouse and count zero denominators separately.
            a,b=[z[same]for _,z in by]
            den=a[:,1+jj]*b[:,0]
            valid=(den>0)&(b[:,1+jj]>0)
            num=a[:,0]*b[:,1+jj]
            i=tags.index('Slc38a2');j=tags.index('Slc6a1')
            elig=valid[:,i]&valid[:,j]
            lo=num[:,i]<den[:,i];hi=num[:,j]>den[:,j]
            # Contrast in absolute CPM differences with no dropped animals
            delta=(a[:,0]-a[:,1+jj])-(b[:,0]-b[:,1+jj])
            results.append([rule,q,n,l,int(elig.sum()),int((lo&elig).sum()),int((hi&elig).sum()),int((lo&hi&elig).sum()),
                            int((delta[:,i]<0).sum()),int((delta[:,j]>0).sum()),int(((delta[:,i]<0)&(delta[:,j]>0)).sum())])
    assert coverage('paired316-guide',refs,seen,required=['pv','sst','relative'],available=next(iter(refs.values())))['status']=='complete'
    dump(out/'controls318.tsv','rule ref gene mice litters pv sst relative valid_litter_drops min_drop max_drop',records)
    dump(out/'same318.tsv','rule ref mice litters defined lower38 higher6 both lower38_diff higher6_diff both_diff',results)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    evaluate(cache,out);hcn(out)
