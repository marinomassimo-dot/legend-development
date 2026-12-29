"""One-subclass comparisons with and without requiring the other subclass in that mouse.
Usage: python3 stand187.py CACHE OUT SCRATCH. Public mouse screen. Fixed full depth strata.
Only aggregate outputs. In particular no labels or residuals for individual animals.
"""
from match185 import *
from statecell import animals
from sst import guide_meta
def population(t,use,tag,d,meta,mask,bins):
    a=np.where(tag[use]==t,0,tag[use]-1)
    ix,w,s=match(mask[use],bins,a,d[use],meta[use])
    return use[ix],w,s,a[ix],meta[use[ix],0]
def subset(pop,which):
    ix,w,s,a,src=[x[which] for x in pop]
    mice,inv=np.unique(src,return_inverse=True)
    if not len(mice):return None
    ids=inv.ravel()*3+a
    w=w/np.bincount(ids,weights=w)[ids]/len(mice)
    assert np.allclose(np.bincount(a,weights=w),1)
    return ix,w,s,a,src
def observed(pop,v):
    ix,w,s,a,src=pop
    vals=np.stack([w*(a==j) for j in range(3)])@v[ix]
    with np.errstate(divide='ignore',invalid='ignore'):
        f=vals[0]*2/(vals[1]+vals[2])
    return vals,f
def calc(y):
    f=np.array(y)
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.r_[f[:5],f[1]/f[2],min(f[3],f[4])]
cols=['Wwox','Ckb','Ckmt1','Kcnj11','Abcc8','CKratio','KATPmin']
def study(cache):
    names,tag,d,meta,gu,cat,v=read(cache)
    field=next(x for x in json.load(open(cache/'dataset.json'))['metaFields'] if x['name']=='source')
    data=animals(cache/'media-3.xlsx')
    lit=np.array([data[l][0] for l,n in field['valCounts']])
    return names,tag,d,meta,gu,cat,v,lit
def run(cache,out,tmp):
    names,tag,d,meta,gu,cat,v,lit=study(cache)
    t=names.index('Wwox')
    use=np.flatnonzero((tag==t)|(tag<4))
    rows=[];loo=[];summaries=[]
    for mode,bins,m in [('main',5,meta),('thirds',3,meta),('tenths',10,meta),('guide',5,np.c_[meta,gu>10])]:
        pvs=[population(t,use,tag,d,m,mask,bins) for mask in [cat,~cat]]
        shared=np.intersect1d(pvs[0][-1],pvs[1][-1])
        for group,p in zip(['PV','SST'],pvs):
            common=np.isin(p[-1],shared)
            for label,restrict in [('shared',common),('additional',~common),('all',common|~common)]:
                q=subset(p,restrict)
                if q is None:continue
                ix,w,s,a,src=q
                vals,rat=observed(q,v)
                line=[mode,group,label,len(set(src)),len(set(lit[src])),*np.bincount(a)]
                missing=np.stack([calc(observed(subset(q,lit[src]!=l),v)[1]) for l in np.unique(lit[src])]) if line[4]>1 else None
                for j,g in enumerate(cols):
                    r=calc(rat)[j]
                    y=missing[:,j] if missing is not None else []
                    interval=(min(y),max(y)) if len(y) and np.isfinite(y).all() else ('NA','NA')
                    counts=[int(np.rint(v[ix[a==h],j]*d[ix[a==h]]/1e6).sum()) for h in range(3)] if j<5 else ['NA']*3
                    rows.append([*line,g,*counts,r,*interval])
                if mode=='main':
                    raw=v[ix]*d[ix,None]/1e6
                    for typ,f in [('cpm',v[ix]),('detection',(raw>0).astype(float)),('capped',1e6*np.minimum(2,raw)/d[ix,None])]:
                        y=np.stack([w*(a==j) for j in range(3)])@f
                        for h,den in [('non',y[1]),('safe',y[2]),('equal',(y[1]+y[2])/2)]:
                            with np.errstate(divide='ignore',invalid='ignore'):
                                z=calc(y[0]/den)
                            summaries.append([group,label,typ,h,*[x if np.isfinite(x) else 'NA' for x in z]])
    save(out/'stand187.tsv','match class sample mice litters nT nN nS gene umiT umiN umiS fold min max',rows)
    save(out/'split187.tsv','class sample metric denominator '+' '.join(cols),summaries)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
