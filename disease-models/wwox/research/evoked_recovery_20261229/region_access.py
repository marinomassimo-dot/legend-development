"""Descriptive P17 recovery checks. Rarefaction is conditional on the published UMIs."""
from region import np,sys,nu,Path,tab,classes,csv,labels,weight
def detect(count,u,target):
    # Pr(at least one retained) = 1 - C(N - t, c) / C(N, c).
    # In a cell containing c marked molecules, pick the c positions at random.
    p=np.ones_like(u,dtype=float)
    for k in range(int(count.max())):
        use=(count>k)&(u>=target)
        p[use]*=np.maximum(0,(u[use]-target-k)/(u[use]-k))
    return 1-p
def main(z,out):
    d=np.load(z)
    a,ko=d['counts'],d['ko']
    idx={s:j for j,s in enumerate(d['genes'].tolist())}
    u=a.sum(0)
    hits=lambda names:(a[[idx[x] for x in names]]>0).astype(int)
    i,e=hits(nu.I),hits(nu.E)
    init=(e.sum(0)>=2)&(i.sum(0)<2)
    exact=np.array([1,2,4,8])@e
    early=hits(['DCX','SOX11']).sum(0)>0
    q=np.floor(2*np.log2(u)).astype(int)
    M=list(csv.DictReader((out/'markers.tsv').open(),delimiter='\t'))
    marks={g:[r['symbol'] for r in M if r['class']==g] for g in classes}
    names=['SLC38A2','SLC38A1','SYN1','SNAP25','SYT1','RBFOX3','SLC17A7','WWOX']
    assert not set(names)&{r['symbol'] for r in M}
    x=a[[idx[g] for g in names]].astype(float)
    rows=[]
    def divide(y):return y[0]/y[1] if y[1]>0 else np.nan
    for target in [0,2000,5000]:
        p=np.stack([detect(g,u,target) for g in x]) if target else (x>0).astype(float)
        for size in [10,20,40]:
            score=labels(a,idx,marks,size)
            peak=score.max(0)
            win=(peak>=2)&(peak>np.sort(score,axis=0)[-2])
            for mode in ['broad','strict','exact','single']:
                use=init&(u>=target)
                key=q*2+early
                if mode=='strict':use&=(e.sum(0)>=3)&(i.sum(0)==0)
                if mode in ('exact','single'):key=key*16+exact
                if mode=='single':use&=(i.sum(0)==0)
                for region,subset in [('all',use),('unresolved',use&~win)]+[(tag,use&win&(score[j]==peak)) for j,tag in enumerate(classes)]:
                    w=weight(ko,subset,key)
                    if w.sum()<1:continue
                    weights=np.stack([w*ko,w*(~ko)])
                    n=weights.sum(1)
                    assert np.isclose(*n)
                    positive=p@weights.T/n
                    raw=x@(weights>0).T
                    counts=x@weights.T
                    lib=1e6*counts/(weights@u)
                    per=(1e6*x/u)@weights.T/n
                    syn=np.prod(per[2:5],axis=0)**(1/3)
                    for j in [0,1]:
                        f=divide(per[j]);g=divide(positive[j])
                        ref=lambda r:divide(per[j]/r) if min(r)>0 else np.nan
                        rows.append([size,mode,target,region,names[j],round(n[0]),*(weights>0).sum(1),*raw[j],*lib[j],divide(lib[j]),f,*positive[j],g,f/g if g>0 else np.nan,ref(syn),ref(per[5]),ref(per[6]),divide(per[7])])
    tab(out/'region_access.tsv','panel mode rarefy class gene weight K C rawK rawC cpmK cpmC pooled mean posK posC detection perpos syn RBFOX3 SLC17A7 WWOX',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
