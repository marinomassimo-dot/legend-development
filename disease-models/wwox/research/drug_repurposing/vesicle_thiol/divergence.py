"""Common-support difference of perturbation profiles. Cluster sign and exact label reassignment diagnostics."""
from perturb import *
from relabel import permute
from itertools import product
def main(cache,n,seed):
 z=np.load(cache/'all_inh.npz')
 p=(z['sub'][z['cat'][:,3]]=='052 Pvalb Gaba')&z['inh']&z['cx']
 names=z['names'][z['tag'][p]]
 cat=z['cat'][p];lit=z['lit'][p];dep=z['dep'][p]
 genes='Wwox Gclc Gclm Atp6v0a1 Atp6v1a Gss Gpx1 Gsr Glrx Srxn1 Prdx2 Slc25a39 Syp Syt2 Gad1 Gad2 Slc32a1 Slc6a1 Pvalb Kcnc1 Kcnc2'.split()
 norm=np.column_stack([z[g][p] for g in genes]).astype(float)*1e6/dep[:,None]
 rng=np.random.default_rng(seed)
 res=[]
 for other in ['Gclm','Gclc','Atp6v0a1','Atp6v1a']:
    for which in (['pair','triple'] if other.startswith('G')else ['pair']):
        labels=['Wwox',other,'Non_target','Safe_target']
        if which=='triple':labels+=['Gclm' if other=='Gclc'else 'Gclc']
        for k in (1,3,5):
            band=np.searchsorted(np.quantile(dep,np.arange(1,k)/k),dep)
            strata=defaultdict(lambda:[[]for _ in labels])
            for i in np.flatnonzero(np.isin(names,labels)):
                strata[(*cat[i,:3],band[i])][labels.index(names[i])].append(i)
            diff=[];weights=[];groups=[]
            draws=np.zeros((n,len(genes)));var=np.zeros(len(genes))
            for ix in strata.values():
                if any(not a for a in ix):continue
                h,j=ix[:2];w=min(map(len,ix))
                pair=norm[h+j];m=len(h);t=len(j)
                diff.append(w*(norm[h].mean(0)-norm[j].mean(0)))
                groups.append(lit[h[0]]);weights.append(w)
                var+=w**2*(1/m+1/t)*pair.var(0,ddof=1)
                draws+=w*(permute(pair,m,n,rng)-pair.mean(0))*(m+t)/t
            D=np.vstack([np.sum(np.array(diff)[np.array(groups)==a],axis=0) for a in sorted(set(groups))])
            signs=np.array(list(product([-1,1],repeat=len(D))))@D
            denom=np.sqrt(var)
            observed=np.sum(D,0)
            q=abs(observed)
            top=np.array([g not in labels for g in genes])
            standard=np.divide(abs(draws),denom,where=denom>0,out=np.zeros_like(draws))
            largest=standard[:,top].max(1)
            for i,g in enumerate(genes):
                if denom[i]==0:continue
                a=q[i]/denom[i]
                res.append([other,which,k,g,len(diff),sum(weights),len(D),int(top[i]),observed[i]/sum(weights),
                            (D[:,i]>0).sum(),(D[:,i]<0).sum(),int(sum(abs(signs[:,i])>=q[i]-1e-8)),len(signs),
                            (1+np.sum(standard[:,i]>=a-1e-9))/(1+n),(1+np.sum(largest>=a-1e-9))/(1+n)if top[i] else None,n,seed])
            print(other,which,k,flush=True)
 write('label_differences','comparator eligibility bins gene strata mass litters downstream diff_cpm positive negative signs total_signs tail tail_max draws seed',res)
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
