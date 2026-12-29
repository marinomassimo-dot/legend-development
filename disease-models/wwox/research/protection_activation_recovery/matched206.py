"""Audit three ratios in two GSE158684 pools and a separate postnatal mosaic.
From repository root: python3 path/to/matched206.py MOSAIC_CACHE OUTPUT
"""
from subunit204 import *
import glial201 as nuclei, statecell
from pools206 import genes
import json
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def div(a,b):
    return np.divide(a,b,out=np.full_like(a,np.nan,dtype=float),where=np.array(b)>0)
def ratios(p,q):
    r=div(p,q)
    return np.r_[r,*[div(np.array(r[genes.index(i)]),r[genes.index(j)])for i,j in pairs]]
pairs=[('PCCA','PCCB'),('MCCC1','MCCC2'),('SLC5A6','HLCS')]
names=genes+['/'.join(x)for x in pairs]
def select(arms,depth,features,bins):
    q=np.searchsorted(np.quantile(depth,np.arange(1,bins)/bins),depth)
    _,idx=np.unique(np.column_stack([features,q]),axis=0,return_inverse=True)
    idx=idx.ravel()
    den=arms.max()+1
    n=np.bincount(idx*den+arms,minlength=den*(max(idx)+1)).reshape(-1,den)
    return n.min(1)[idx]/n[idx,arms]
def compare(x,d,w,a,b):
    def stats(mark):
        val=x[mark];dp=d[mark];wt=w[mark]
        if not len(wt)or sum(wt)==0:return np.full((2,x.shape[1]),np.nan)
        return np.stack([np.average(val/dp[:,None],weights=wt,axis=0),wt@val/(wt@dp)])*1e6
    m,n=stats(a),stats(b)
    return np.array([ratios(t,u)for t,u in zip(m,n)]),m,n
def raw(x):
    return np.r_[x.sum(0),*[np.nan]*len(pairs)]
def pools(out):
    nuclei.targets=genes
    d,g,z=nuclei.extract()
    data=[]
    for rule,c,s in nuclei.classify(z):
        for cell in ['All','Exc','Inh','Astro','Endo','Oligo','Mixed','Other']:
            use=np.ones(len(c),bool)if cell=='All'else c==cell
            if len(set(g[use]))<2:continue
            for bins in (1,5,10):
                for level in ('depth','state'):
                    if level=='depth':f=d[use,None]*0
                    else:f=np.column_stack([a[use]>0 for a in s.values()])
                    h=g[use];x=z[use,:len(genes)]
                    w=select(h.astype(int),d[use],f,bins)
                    if sum(w)==0:continue
                    p,q=raw(x[h&(w>0)]),raw(x[(~h)&(w>0)])
                    v,_,_=compare(x,d[use],w,h,~h)
                    for i,k in enumerate(names):
                        data.append([rule,cell,bins,level,w[h].sum(),k,p[i],q[i],*v[:,i]])
    save(out,'nuclear','panel group bins strat weight item KO_UMI ctrl_UMI mean_fold pooled_fold',data)
def mosaic(cache,out):
    old=statecell.inputs
    def select_input(folder):
        ck=Path(__file__).parent/'cofactor206.sha256'
        old(folder)
        check(folder,ck.name)
        gg={n.stem.upper():n.stem for n in map(Path,[l.split()[1]for l in ck.read_text().splitlines()])}
        return [gg[g]for g in genes]
    try:
        statecell.inputs=select_input
        gs,labels,a,d,x,source,litter,cat,ctx,hip,exc,inh,pv,th,nn=statecell.load_arms(cache)
        assert [s.upper()for s in gs]==genes
    finally:statecell.inputs=old
    cols=next(r for r in json.loads((cache/'dataset.json').read_text())['metaFields']if r['name']=='predicted_subclass')
    sub=np.array([k.split(' ')[0]for k,n in cols['valCounts']])[cat[:,3]]
    regions={'Cortex_Exc':ctx&exc,'Cortex_Inh':ctx&inh,'Hip_Exc':hip&exc,'Hip_Inh':hip&inh,
        'Cortex_PV':ctx&pv,'Thal_Inh':th&inh,'NN':nn,'Astro':np.isin(sub,['319','318','317','320']),
        'Oligo':sub=='327','OPC':sub=='326','Endo':sub=='333'}
    coverage=[];rows=[];letters=[]
    for reg,take in regions.items():
        for i,k in enumerate(labels):
            h=take&(a==i)
            for j,g in enumerate(genes):
                coverage.append([reg,k,g,h.sum(),len(set(source[h])),len(set(litter[h])),x[h,j].sum(),(x[h,j]>0).sum(),np.mean(x[h,j]/d[h])*1e6 if h.any()else np.nan])
        for res in ('sub','group'):
            fields=[0,1,3]if res=='sub'else[0,1,2,3]
            for bins in [5,1,10]:
                for comp in [1,2]:
                    use=take&np.isin(a,[0,comp])
                    if len(set(a[use]))<2:continue
                    k=(a[use]==0)
                    wt=select(k.astype(int),d[use],cat[use][:,fields],bins)
                    ii=np.flatnonzero(use)[wt>0]
                    if not len(ii):continue
                    wt=wt[wt>0]
                    v,z,depth,lit=x[ii],a[ii]==0,d[ii],litter[ii]
                    value,loss,ctl=compare(v,depth,wt,z,~z)
                    counts=np.stack([raw(v[z]),raw(v[~z])])
                    omitted=np.stack([compare(v,depth,wt,z&(lit!=l),(~z)&(lit!=l))[0][0]for l in sorted(set(lit))])
                    for j,g in enumerate(names):
                        lo=omitted[:,j]
                        scores=lo[np.isfinite(lo)]
                        rows.append([reg,res,bins,labels[comp],g,len(set(source[ii])),len(lo),wt[z].sum(),*counts[:,j],*value[:,j],
                            len(scores),min(scores)if len(scores)else np.nan,max(scores)if len(scores)else np.nan])
                    if bins==5 and res=='sub':
                        for j,g in enumerate(genes):
                            letters.append([reg,labels[comp],g,loss[0,j],ctl[0,j],loss[1,j],ctl[1,j]])
    save(out,'mosaic','region scope bins comparator gene mice litters overlap W_UMI C_UMI CPM_fold pooled_fold defined_loo min_loo max_loo',rows)
    save(out,'selected','region comparator gene target_cpm control_cpm target_pooled control_pooled',letters)
    save(out,'coverage','region arm gene size mice litters UMI detected mean_CPM',coverage)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:]);pools(out)
    if cache.name!='pools':mosaic(cache,out)
