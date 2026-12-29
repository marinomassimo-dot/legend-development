"""What moved when increasing the number of depth bins?
Uses the same guide study and support as guide180. Compare identical Wwox-labelled
nuclei matched to alternative controls, without selecting on target expression.
"""
from branch175 import Path, sys, np, load_arms, expand, save, match, fold
from sst import guide_meta
import gzip


def run(cache,out):
    _,_,u,d,_,src,lit,cat,ctx,hip,exc,inh,pv,th,nn = load_arms(cache)
    a = dict(expand(cache,"pool180.sha256",d))
    fields,gu,div = guide_meta(cache)
    def field(name):
        return np.frombuffer(gzip.decompress((cache/(name+".gz")).read_bytes()),fields[name]["arrType"].lower())
    tag = field("gene_target")
    keep = np.isin(tag,[i for i,(l,n) in enumerate(fields["gene_target"]["valCounts"]) if l in ("Wwox","Non_target","Safe_target")])
    meta = np.c_[cat,field("region_level2")[keep]]
    state = np.c_[meta,a["Dcx"]+a["Sox11"]>0,a["Calb1"]>0]
    genes = "Srr Grin1 Wwox Slc38a2 Slc7a5".split()
    v = np.stack([a[g]*1e6/d for g in genes],axis=1)
    rows = []
    for key,mask in {"HipExc":hip&exc,"CtxExc":ctx&exc}.items():
        strategies = {}
        for label,bins,metadata in [("base",5,meta),("low",3,meta),("high",10,meta),("state",5,state),("guide",5,np.c_[meta,gu>10]),("complexity",5,np.c_[meta,div>np.median(div[mask])])]:
            ix,w,st = match(mask,bins,u,d,metadata)
            targets = ix[u[ix]==0]
            strategies[label] = {}
            for row,s in zip(targets,st[u[ix]==0]):
                e = ix[st==s]
                strategies[label][row] = np.stack([v[row],v[e[u[e]==1]].mean(0),v[e[u[e]==2]].mean(0)])
        def report(which,q):
            if not q:
                return
            mice = np.unique(src[q])
            cube = np.stack([np.mean([strategies[label][i] for i in q if src[i]==m],axis=0) for m in mice])
            fc,n,s = fold(cube)
            for i,g in enumerate(genes):
                rows.append([key,which,label,g,len(q),len(mice),len(np.unique(lit[q])),*cube.mean(0)[:,i],fc[i],n[i],s[i]])
        sets = {t:set(v) for t,v in strategies.items()}
        for label in strategies:
            report("available",sorted(sets[label]))
            report("all_common",sorted(set.intersection(*sets.values())))
            report("base_high",sorted(sets[label]&sets["base"]&sets["high"]))
            report("dropped_by_high",sorted(sets[label]-sets["high"]))
            report("added_by_high",sorted(sets[label]-sets["base"]))
    save(out/"support180.tsv","region support match gene nuclei mice litters target non safe ratio vsN vsS",
         [["NA" if isinstance(x,float) and not np.isfinite(x) else x for x in row] for row in rows])


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
