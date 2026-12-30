"""Unperturbed external controls. No genotypes derived from reads. No cells treated as replicates."""
from broad import *
def controls(d):
    a=load(d)
    use=lambda k,name:a['@'+k]==a[k].index(name)
    age=a['@organoid_age_days']
    keep=(age>=75)&(age<=135)&use('disease','healthy')&use('suspension_type','cell')&use('gm','Wildtype')
    ids=np.flatnonzero(keep)
    cols='publication cell_line assay_differentiation assay_type_differentiation assay_sc organoid_age_days bio_sample'.split()
    design=np.column_stack([a['@'+k][ids] for k in cols])
    keys,grp,n=np.unique(design,axis=0,return_inverse=True,return_counts=True)
    order=np.argsort(grp)
    entries=np.split(order,np.flatnonzero(np.diff(grp[order]))+1)
    groups={}
    for i,(key,count) in enumerate(zip(keys,n)):
        if count>=500:groups.setdefault(tuple(key[:-1]),[]).append(ids[entries[i]])
    elig=[(k,v) for k,v in groups.items() if len(v)>=6]
    print('WT group sizes', [len(v) for k,v in elig],flush=True)
    x=np.expm1(np.stack([gene(d,k) for k in symbols[:7]],axis=1).astype(float))
    for j,(k,v) in enumerate(elig):
        study=a['publication'][int(k[0])].replace(' ','_')
        assert study=='Paulsen,_2022'
        states=[set(a['@state_exact'][sl]) for sl in v]
        print('Group',j,'age',k[-1],'protocol labels',len(set.union(*states)),'cells',[len(t) for t in v],flush=True)
        for ii in itertools.combinations(range(len(v)),6):
            sel=[v[i] for i in ii]
            design=np.array([next(iter(s)) if len(s)==1 else -1 for s in [states[i] for i in ii]])
            assert (design>=0).all()
            yield j,k[-1],sel,design,np.stack([x[z].mean(0) for z in sel],axis=1)
def pattern(y):
    for c in itertools.combinations(range(6),2):
        tags=''.join(str(i) for i in c)
        vals=np.exp(np.array([np.mean(y[:,[j for j in range(6) if j not in c and j!=omit]],axis=1)-np.mean(y[:,[j for j in c if j!=omit]],axis=1) for omit in range(-1,6)]))
        yield tags,vals.min(0),vals.max(0)
def main(d,out):
    obtain(d)
    refs=[(i,x) for i,x in means(d) if i[0]!='Paulsen,_2022' and i[4]=='glia']
    samples=[]
    tests=[]
    for j,t,sel,state,x in controls(d):
        codes=np.unique(state,return_inverse=True)[1]
        for k,r in enumerate(sel):
            samples.append([j,int(t),k,len(r),codes[k],*x[:,k]])
        tests.append(('WT'+str(j),x,codes))
    tab(out/'neg_inputs.tsv','set age code cells state '+' '.join(symbols[:7]),samples)
    results=[]
    for k,data,state in tests+[('WWOX',None,None)]:
        for keep in [list(range(7)),[0,1,2,3,5,6]]:
            sel=[i for i in keep if i<=4]
            if data is not None:
                if np.min(data[keep])<=0:
                    print('Incomplete',k,len(keep),flush=True)
                    continue
                y=np.log(data,where=data>0,out=np.full_like(data,np.nan))
                contrasts=pattern(y)
            else:contrasts=labels(out)
            for tag,lo,hi in contrasts:
                for bins in (1,5):
                    sub=[x for i,x in refs if i[5]==bins]
                    for w in [1.,1.25,1.5]:
                        p,q=[np.array([measure(b[:,z],lo[z]/w,hi[z]*w,.05) for b in sub]) for z in [sel,keep]]
                        ok=~np.isnan(q)
                        nstate='NA' if data is None else len(set(state[int(s)] for s in tag))
                        results.append([k,tag,nstate,len(keep),bins,w,len(sub),ok.sum(),(ok&np.isfinite(p)).sum(),np.isfinite(q).sum(),
                           (ok&(p<=.3000001)).sum(),(q<=.3000001).sum(),np.log2(hi[keep]/lo[keep]).mean()])
    tab(out/'neg_labels.tsv','set control control_states genes bins wider n valid markers joint markers30 joint30 width',results)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
