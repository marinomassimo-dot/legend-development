"""Hold Wwox, Gclc and control cells fixed. Change only which third label is required in the stratum."""
from perturb import *
def main(cache):
 a=np.load(cache/'all_inh.npz')
 p=(a['sub'][a['cat'][:,3]]=='052 Pvalb Gaba')&a['cx']&a['inh']
 cat=a['cat'][p,:3];lit=a['lit'][p];dep=a['dep'][p]
 names=list(a['names']);tag=a['tag'][p]
 obs='Slc25a39 Gss Gpx1 Gsr Pvalb Kcnc1 Kcnc2 Syt2 Syp Sdha Ndufs1 Prdx3 Wwox Gclc'.split()
 z=np.column_stack([a[g][p]for g in obs]).astype(float)
 for label,components in [('marker','Pvalb Kcnc1 Kcnc2 Syt2'),('resp','Sdha Ndufs1'),('terminal','Syp Syt2')]:
    z=np.column_stack([z,z[:,[obs.index(j) for j in components.split()]].sum(1)])
    obs.append(label)
 focus=names.index('Gclm');pair=[names.index(j)for j in ('Wwox','Gclc','Non_target','Safe_target')]
 rows=[];peers=[];balance=[]
 for b in (1,3,5):
    q=np.searchsorted(np.quantile(dep,np.arange(1,b)/b),dep)
    _,key=np.unique(np.column_stack([cat,q]),axis=0,return_inverse=True)
    key=key.ravel();nkey=key.max()+1
    counts=np.bincount(tag*nkey+key,minlength=len(names)*nkey).reshape(len(names),nkey)
    w=counts[pair].min(0)
    active=np.flatnonzero(w);w=w[active]
    cells={(j,k):np.flatnonzero((tag==j)&(key==k))for j in pair for k in active}
    LL=np.array([lit[cells[pair[0],k][0]] for k in active]);MM=np.array([cat[cells[pair[0],k][0],0] for k in active])
    means=[];tissue=[]
    for j in pair:
        means.append(np.array([1e6*(z[ix]/dep[ix,None]).mean(0) for k in active for ix in [cells[j,k]]]))
        tissue.append(np.array([np.r_[z[ix].mean(0),dep[ix].mean()]for k in active for ix in [cells[j,k]]]))
    delta=means[0]-means[1];t=counts[:,active]
    req=np.minimum(t,w);f=req[focus]
    W=np.array([w,f,w*(f==0),w-f,w*(f>0)])
    for name,y in zip(('all','third','omitted_strata','removed_mass','retained_pair_weights'),W):
        if not y.sum():continue
        X=np.array([np.average(u,axis=0,weights=y) for u in tissue])
        for h,g in enumerate(obs):
            mean=np.average(delta[:,h],weights=y)
            A=1e6*X[:,h]/X[:,-1]
            rows.append([b,name,g,y.sum(),len(set(MM[y>0])),len(set(LL[y>0])),mean,*A,*clear(ratio(A[:2],A[2:].mean()))])
        for gene in ('marker','resp','terminal','Syp','Prdx3','Sdha'):
            rel=ratio(X[:,0],X[:,obs.index(gene)])
            balance.append([b,name,gene,*clear(rel),*clear(ratio(rel[:2],np.mean(rel[2:]))),*clear([ratio(rel[0],rel[1])])])
    val=ratio(req@delta,req.sum(1)[:,None])
    mice=np.array([len(set(MM[r>0])) for r in req]);nL=np.array([len(set(LL[r>0])) for r in req])
    for m in ['positive','similar','exact']:
        ok=req.sum(1)>0
        if m=='similar':ok&=(abs(req.sum(1)-f.sum())<=.25*f.sum())&(abs(mice-mice[focus])<=4)&(abs(nL-nL[focus])<=1)
        if m=='exact':ok&=(req.sum(1)==f.sum())&(mice==mice[focus])&(nL==nL[focus])
        ok[focus]=False;ok[pair]=False;ok[:4]=False
        for h,g in enumerate(obs[:4]):
            cur=val[focus,h];v=val[ok,h]
            peers.append([b,m,g,mice[focus],nL[focus],f.sum(),cur,len(v),sum(v>=cur-1e-10),sum(v<=cur+1e-10),*(np.quantile(v,[.05,.5,.95])if len(v) else [None]*3)])
    if b==1:assert abs(val[focus,0]-57.19335055)<1e-6
 write('third_support','bands selection gene mass mice litters gap Wwox Gclc NT ST W_over_ref G_over_ref',rows)
 write('third_reference','bands criterion gene mice litters mass gap alternate_labels at_least at_most p05 median p95',peers)
 write('third_balance','bands selection denominator Wwox Gclc NT ST W_over_ref G_over_ref W_over_G',balance)
if __name__=='__main__':main(Path(sys.argv[1]))
