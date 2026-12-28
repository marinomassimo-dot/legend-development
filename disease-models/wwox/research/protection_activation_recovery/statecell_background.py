"""How unusual are the observed guide contrasts in the same postnatal screen?"""
import sys
import gzip
import json
import zlib
from pathlib import Path
import numpy as np
from statecell import inputs, save


def run(cache, out):
    inputs(cache)
    out.mkdir(exist_ok=True, parents=True)
    fields = {v["name"]: v for v in json.loads((cache/"dataset.json").read_text())["metaFields"]}

    def meta(k):
        return np.frombuffer(gzip.decompress((cache/(k+".gz")).read_bytes()), fields[k]["arrType"].lower())

    def names(k):
        return [s for s,n in fields[k]["valCounts"]]

    targets = names("gene_target")
    assert targets[2:4] == ["Non_target","Safe_target"]
    ww = targets.index("Wwox")
    tag = meta("gene_target")
    def select(k, v):
        return meta(k) == names(k).index(v)

    result = []
    panels = {"TH_Glut":select("region_level2","TH") & select("neuron_type","Glut")}
    genes = "Hcn2 Hcn4 Adrb1 Adra1b Wwox".split()
    for region, sel in panels.items():
        keep = sel & (tag>=2)
        depth = meta("numRNAUMIs")[keep].astype(float)
        columns = []
        for g in genes:
            v = zlib.decompress((cache/(g+".bin")).read_bytes())
            start = 2+int.from_bytes(v[:2],"little")
            assert v[2:start].decode() == g
            cnt = np.expm1(np.frombuffer(v,"<f4",offset=start)[keep].astype(float))*depth/10000
            assert np.max(np.abs(cnt - np.rint(cnt)))<.001
            columns.append(np.rint(cnt)*1e6/depth)
        y = np.column_stack(columns)
        cat = np.column_stack([meta(k)[keep] for k in ("source","batch","predicted_group","predicted_subclass")])
        codes = tag[keep]
        keys = np.unique(cat,axis=0,return_inverse=True)[1].ravel()
        ctrl = np.flatnonzero(codes<=3)
        pools = np.split(np.argsort(codes,kind="stable"),np.cumsum(np.bincount(codes,minlength=len(targets)))[:-1])
        for bins in [5,3,10]:
            # Cases and controls jointly determine depth bands anew for each targeted gene.
            vals = []
            for t in range(4,len(targets)):
                if not len(pools[t]):
                    continue
                ix = np.concatenate((pools[t],ctrl))
                cuts = np.quantile(depth[ix],np.arange(1,bins)/bins)
                # Retain exactly the strata with a targeted profile before counting controls.
                where = np.zeros(keys.max()+1,dtype=bool)
                where[keys[pools[t]]] = True
                ix = ix[where[keys[ix]]]
                a = np.where(codes[ix]==t,0,codes[ix]-1)
                q = np.searchsorted(cuts,depth[ix])
                s = np.unique(keys[ix]*bins+q,return_inverse=True)[1].ravel()
                z = np.bincount(s*3+a,minlength=3*(s.max()+1)).reshape(-1,3)
                w = z.min(1)[s]/z[s,a]
                if w.sum()==0:
                    continue
                v = np.stack([(w[a==j,None]*y[ix[a==j]]).sum(0) for j in range(3)])
                with np.errstate(divide="ignore", invalid="ignore"):
                    r = v[0]/v[1:].mean(0)
                    vals.append([t,w.sum()/3,*r,r[0]/r[1]])
            data = np.array(vals)
            row = data[data[:,0]==ww][0]
            for j, name in enumerate(genes+["Hcn2_over_Hcn4"],2):
                for factor in [1.5,2]:
                    match = (data[:,0]!=ww) & (data[:,1]>=row[1]/factor) & (data[:,1]<=row[1]*factor)
                    comparable = match & np.isfinite(data[:,j])
                    r = data[comparable,j]
                    result.append([region,bins,name,factor,row[1],row[j],len(r),sum(r<=row[j]),sum(r>=row[j]),
                                   *np.quantile(r,[.1,.5,.9])])
                    if name=="Hcn2_over_Hcn4":
                        joint = comparable & np.isfinite(data[:,4])
                        result.append([region,bins,"both_ratio_and_Adrb1",factor,row[1],"NA",int(joint.sum()),
                                       sum(joint & (data[:,j]<=row[j]) & (data[:,4]<=row[4])),
                                       sum(joint & (data[:,j]>=row[j]) & (data[:,4]>=row[4])),"NA","NA","NA"])
    save(out/"statecell_background.tsv","region bins item support_factor weight W_ratio others at_or_below at_or_above q10 median q90",result)


if __name__ == "__main__":
    run(*map(Path,sys.argv[1:]))
