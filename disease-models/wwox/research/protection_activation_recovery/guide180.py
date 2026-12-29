"""Descriptive public Wwox guide contrasts. No animal-specific data exported.
Run python3 guide180.py CACHE OUT with the public UCSC files pinned in this folder.
"""
from branch175 import Path, sys, np, load_arms, expand, sources, fold, save
from sst import guide_meta


def run(cache,out):
    _,_,u,d,_,src,lit,cat,ctx,hip,exc,inh,pv,th,nn = load_arms(cache)
    a = dict(expand(cache,"pool180.sha256",d))
    fields,gu,div = guide_meta(cache)
    # Restrict the full-brain analysis to a common region label within each stratum.
    import gzip
    def field(name):
        return np.frombuffer(gzip.decompress((cache/(name+".gz")).read_bytes()),fields[name]["arrType"].lower())
    tag = field("gene_target")
    keep = np.isin(tag,[i for i,(l,n) in enumerate(fields["gene_target"]["valCounts"]) if l in ("Wwox","Non_target","Safe_target")])
    meta = np.c_[cat,field("region_level2")[keep]]
    status = np.c_[meta,a["Dcx"]+a["Sox11"]>0,a["Calb1"]>0]
    masks = {"HipExc":hip&exc,"CtxExc":ctx&exc,"CtxInh":ctx&inh,"AllExc":exc,"AllInh":inh,"AllPV":pv,
             "CtxGlutMarkers":ctx&(a["Slc17a7"]>0)&(a["Camk2a"]>0)&(a["Gad1"]+a["Gad2"]==0)}
    genes = sorted(a)
    cpm = np.column_stack([1e6*a[g]/d for g in genes])
    v = np.c_[cpm,cpm>0]
    rows = []
    rng = np.random.default_rng(180)
    for name,mask in masks.items():
        for label,bins,metadata in [("base",5,meta),("low",3,meta),("high",10,meta),("state",5,status),
                                    ("guide",5,np.c_[meta,gu>10]),("complexity",5,np.c_[meta,div>np.median(div[mask])])]:
            ix,by_src = sources(mask,bins,u,d,metadata,src,v)
            if len(by_src)<3:
                continue
            cube = np.stack(list(by_src.values()))
            litters = np.array([lit[np.flatnonzero(src==s)[0]] for s in by_src])
            family,ids = np.unique(litters,return_inverse=True)
            outfold,non,safe = fold(cube)
            # Litter omitted, others equally weighted by represented mouse.
            leave = np.stack([fold(cube[litters!=l])[0] for l in family])
            # Resample litters with replacement. Keep mice inside sampled litters.
            draws = rng.multinomial(len(family),np.full(len(family),1/len(family)),size=10000)
            m = (draws[:,ids]@cube.reshape(len(cube),-1)).reshape(-1,3,v.shape[1])
            with np.errstate(divide="ignore",invalid="ignore"):
                vals = m[:,0]*2/(m[:,1]+m[:,2])
            for i,g in enumerate(genes):
                den = vals[np.isfinite(vals[:,i]),i]
                valid = leave[np.isfinite(leave[:,i]),i]
                bounds = np.quantile(den,[.025,.975]) if len(den)>0 else ("NA","NA")
                limits = (valid.min(),valid.max()) if len(valid)>0 else ("NA","NA")
                rows.append([name,label,g,len(cube),len(family),*np.bincount(u[ix],minlength=3),
                            *[int(a[g][ix[u[ix]==s]].sum()) for s in range(3)],*cube.mean(0)[:,i],
                            outfold[i],non[i],safe[i],outfold[i+len(genes)],*limits,len(den),*bounds])
    save(out/"guide180.tsv","region match gene mice litters nW nN nS umiW umiN umiS meanW meanN meanS ratio vsNon vsSafe detection omitMin omitMax finite q025 q975",
         [[("NA" if isinstance(x,float) and not np.isfinite(x) else x) for x in r] for r in rows])


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
