"""Public mosaic contrasts on three-arm common support.
From project root, python3 balance239.py PUBLIC_CACHE OUT
"""
import core207 as ix
import json
from junction215 import *
from collections import defaultdict
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def load(cache,out):
    old=ix.statecell.inputs
    def select(folder):
        old(folder)
        ix.check(folder,'transport239.sha256')
        return [r.split()[1].split('.')[0]for r in (out/'transport239.sha256').read_text().splitlines()]
    try:
        ix.statecell.inputs=select
        gg,_,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=ix.statecell.load_arms(cache)
    finally:ix.statecell.inputs=old
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    subclass=np.array([z for z,n in fields['predicted_subclass']['valCounts']])[cat[:,3]]
    masks={'ctxI':ctx&inh,'ctxE':ctx&exc,'ctxN':ctx&nn,'ctxPV':ctx&pv,'ctxOtherI':ctx&inh&~pv,
           'HIP_I':hip&inh,'HIP_E':hip&exc,'Thal':th,'ctxSST':ctx&(subclass=='053 Sst Gaba'),
           'ctxLamp5':ctx&np.isin(subclass,['049 Lamp5 Gaba','050 Lamp5 Lhx6 Gaba']),
           'hipAstro':hip&(subclass=='319 Astro-TE NN'),'ctxAstro':ctx&(subclass=='319 Astro-TE NN'),'ctxMG':ctx&(subclass=='334 Microglia NN')}
    return [g.upper()for g in gg],a,d,x,lit,cat,masks
def support(mask,cat,a,d,bins):
    idx=np.flatnonzero(mask)
    if not len(idx):return []
    depth=np.searchsorted(np.quantile(d[mask],np.arange(1,bins)/bins),d[mask])
    _,group=np.unique(np.column_stack([cat[idx][:,[0,1,3]],depth]),axis=0,return_inverse=True)
    by=defaultdict(lambda:[[],[],[]])
    for i,j in zip(group.ravel(),idx):by[i][a[j]].append(j)
    return [[np.array(p)for p in h]for h in by.values()if all(len(g)>0 for g in h)]
def run(cache,out):
    ix.genes,a,d,x,lit,cat,masks=load(cache,out)
    ix.pairs='GSR/SLC1A2 SLC1A2/ATP1A2 SLC1A3/ATP1A2 SLC1A2/GLUL GSR/GSS'.split()
    info=[];res=[];cells=[]
    for label,mask in masks.items():
        if label not in ('ctxAstro','hipAstro','ctxE','HIP_E','ctxMG'):continue
        for arm in [0,1,2]:
            c=mask&(a==arm)
            if c.any():
                for j,g in enumerate(ix.genes):
                    cells.append([label,arm,g,c.sum(),(x[c,j]>0).sum(),x[c,j].sum(),1e6*x[c,j].sum()/d[c].sum()])
        for bins in [5,1,10]:
            groups=support(mask,cat,a,d,bins)
            lt=set(lit[p[0][0]]for p in groups)
            info.append([label,bins,sum(mask&(a==0)),len(groups),len(lt),*[sum(len(p[i])for p in groups)for i in [0,1,2]],sum(min(map(len,r))for r in groups)])
            if len(lt)<2:continue
            for i,j in [(0,1),(0,2),(2,1)]:
                rows=[(r[i],r[j],min(map(len,r)))for r in groups]
                v,b,h,raw,w,l,n=ix.summarize(rows,x,d,lit)
                for k,g in enumerate(ix.genes+ix.pairs):
                    u=h[:,k];u=u[np.isfinite(u)]
                    res.append([label,bins,str(i)+'v'+str(j),g,l,n,w,*[z[k]for z in raw],v[k],b[k],len(u),min(u,default=np.nan),max(u,default=np.nan)])
    save(out,'mask','label bins targets groups litters Wwox non_target safe_target weight',info)
    save(out,'matched','label bins arms feature litters first_n weight umi_a umi_b fold pooled n_omit low high',res)
    save(out,'unmatched','label arm gene n positive umi pooled_CPM',cells)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
