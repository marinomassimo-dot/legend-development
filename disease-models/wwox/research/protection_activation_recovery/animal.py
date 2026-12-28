"""Equal-mouse and equal-litter sensitivity in matched postnatal thalamic nuclei."""
from cosk import panel,match,save,np,Path,sys


def run(cache,out):
    a,arms,depth,litter,cat,sel,gu=panel(cache)
    rows=[]
    for name,adj in [('standard',cat),('guide',np.column_stack([cat,gu>10]))]:
        ix,w,_=match(sel,5,arms,depth,adj)
        mouse=cat[ix,0]
        arm=arms[ix]
        lit=litter[ix]
        for mode in ['overlap','mouse','litter']:
            v=w.copy()
            for group in [mouse,lit][:['overlap','mouse','litter'].index(mode)]:
                for u in np.unique(group):
                    jj=group==u
                    v[jj]/=v[jj&(arm==0)].sum()
                    assert np.allclose(np.bincount(arm[jj],weights=v[jj]),1)
            def est(keep):
                def avg(x):
                    return np.array([np.average(x[q],weights=v[q])
                                     for j in range(3) for q in [keep&(arm==j)]])
                def mean(x):
                    y=avg(x)
                    return np.array([y[0],y[1:].mean()])
                genes='Wwox Pvalb Kcnn2 Cacna1i Gss Gad1 Gad2 Slc32a1 Syt2'.split()
                d={k:mean(a[k][ix]*1e6/depth[ix]) for k in genes}
                d['Pvalb_detected']=mean(a['Pvalb'][ix]>0)
                d['Pvalb_positive_mean']=d['Pvalb']/d['Pvalb_detected']
                d['Kcnn2/Cacna1i']=d['Kcnn2']/d['Cacna1i']
                d['Pvalb/Gad']=d['Pvalb']/(d['Gad1']+d['Gad2'])
                return d
            m=est(arm>=0)
            loo=[est(lit!=u) for u in np.unique(lit)]
            for k,(g,c) in m.items():
                om=[x[k][0]/x[k][1] for x in loo if x[k][1]>0]
                rows.append([name,mode,k,len(set(mouse)),len(set(lit)),g,c,g/c,min(om),max(om)])
    save(out/'animal.tsv','set weight gene mice litters guide control ratio low high',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
