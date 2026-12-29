"""Paired source controls, public Wwox mosaic. No single cell identifiers in outputs.
Run python3 paired184.py CACHE OUT after statecell.py and fill pinned pool184 files.
"""
from branch175 import Path,sys,np,load_arms,expand,sources,fold,save
from sst import guide_meta
def run(cache,out):
    _,_,u,d,_,src,lit,cat,ctx,_,_,inh,pv,_,_=load_arms(cache)
    a=dict(expand(cache,"pool184.sha256",d))
    fields,gu,div=guide_meta(cache)
    labels=fields['predicted_subclass']['valCounts']
    sub=lambda code:np.isin(cat[:,3],[i for i,(l,_) in enumerate(labels) if l.startswith(code+' ')])
    rows=[]
    genes=sorted(a)
    values=np.column_stack([1e6*a[g]/d for g in genes])
    for label,bins,meta,ss in [('main',5,cat,sub('053')),('broad',5,cat,sub('053')|sub('056')),
          ('low',3,cat,sub('053')),('high',10,cat,sub('053')),('guide',5,np.c_[cat,gu>10],sub('053'))]:
        data=[sources(ctx&inh&mask,bins,u,d,meta,src,values) for mask in (pv,ss)]
        common=sorted(set(data[0][1])&set(data[1][1]))
        assert len(common)>2
        cube=np.stack([np.stack([m[k] for k in common]) for _,m in data])
        l=np.array([lit[np.flatnonzero(src==i)[0]] for i in common])
        def stats(keep):
            x,y=cube[:,keep]
            with np.errstate(divide='ignore',invalid='ignore'):
                # Wwox / matched controls for both cell types and their ratio.
                z,v=np.stack(fold(x)),np.stack(fold(y))
                b,t=x.mean(0),y.mean(0)
                c=np.stack([b[1:].mean(0)/t[1:].mean(0),b[1]/t[1],b[2]/t[2]])
                return np.stack([z,v,z/v,c])
        f=stats(l==l)
        omit=np.stack([stats(l!=j) for j in np.unique(l)])
        counts=[]
        for ix,_ in data:
            z=ix[np.isin(src[ix],common)]
            counts.append(np.stack([np.array([np.sum(a[g][z[u[z]==k]]) for g in genes]) for k in range(3)]))
        ns=[np.bincount(u[ix[np.isin(src[ix],common)]],minlength=3) for ix,_ in data]
        for j,g in enumerate(genes):
            for i,contrast in enumerate(['PV','SST','interaction','control_PV_over_SST']):
                e=omit[:,i,0,j]
                valid=np.isfinite(e)&(e>0)
                limits=(min(e),max(e)) if valid.all() else ('NA','NA')
                rows.append([label,contrast,g,len(common),len(set(l)),*ns[0],*ns[1],*counts[0][:,j],*counts[1][:,j],
                             *[x if np.isfinite(x) else 'NA' for x in f[i,:,j]],*limits])
    save(out/'paired184.tsv','setting contrast gene mice litters nWP nNP nSP nWS nNS nSS umiWP umiNP umiSP umiWS umiNS umiSS ratio vsNon vsSafe omitLow omitHigh',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
