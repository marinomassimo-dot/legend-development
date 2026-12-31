"""Post-selection background, adapted from opposed_screen.py. CACHE OUT. Reuses all 3 references and control pools. Only within-screen percentiles."""
import sys
import gzip
import json
import zlib
from pathlib import Path
import numpy as np
from opposed import save, get
import hashlib


def run(cache, out):
    manifest=Path(__file__).with_name("opposed.sha256")
    for line in manifest.read_text().splitlines():
        h,name=line.split()
        if name.endswith('.bin') and name not in ['Abcc8.bin','Kcnj11.bin']:continue
        if name.endswith('.xlsx'):continue
        assert hashlib.sha256((cache/name).read_bytes()).hexdigest()==h
    idx=json.load(open(cache/'index.json'))
    if not (cache/'Trpm4.bin').is_file():get(cache,'Trpm4.bin','exprMatrix.bin',idx['Trpm4'])
    assert hashlib.sha256((cache/'Trpm4.bin').read_bytes()).hexdigest()=='6d4c5fc6cacab39e1eeec0a706f97569c3d47d39e294356cf3947843f22875b5'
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
    audit = []
    panels = {"HIP_Glut":select("region_level2","HIP") & select("neuron_type","Glut"),
              "CTX_PV":select("region_level2","Isocortex") & select("neuron_type","GABA") &
                       select("predicted_subclass","052 Pvalb Gaba")}
    genes = "Abcc8 Trpm4 Kcnj11".split()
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
                    vals.append([t,w.sum()/3,*r,r[0]/r[2],r[1]/r[2],r[0]/r[1]])
            a=np.array(vals)
            w=a[a[:,0]==ww][0]
            for factor in [1.5,2]:
                test=(a[:,0]!=ww)&(a[:,1]>=w[1]/factor)&(a[:,1]<=w[1]*factor)&np.isfinite(a).all(1)
                b=a[test]
                pos=(b[:,2:5]>0).all(1)
                vals=np.log2(b[pos,2:5])
                obs=np.log2(w[2:5])
                assert np.isfinite(obs).all()
                # Signed and orientation-agnostic contrasts, empirical spread among peers only.
                u=1.5*(vals.mean(1)[:,None]-vals)
                v=1.5*(obs.mean()-obs)
                ctr=np.median(u,axis=0)
                spread=np.median(np.abs(u-ctr),axis=0)
                assert np.all(spread>0)
                all_dims=np.abs((u-ctr)/spread).max(1)
                for j,label in enumerate(genes):
                    boundary=abs((v[j]-ctr[j])/spread[j])
                    audit.append([region,bins,factor,label,len(u),len(b)-len(u),2**v[j],
                                  int(sum(u[:,j]<=v[j])),int(sum(u[:,j]>=v[j])),
                                  int(sum(abs(u[:,j]-ctr[j])>=abs(v[j]-ctr[j]))),
                                  int(sum(all_dims>=boundary)),int(sum(all_dims>=np.abs((v-ctr)/spread).max()))])
                assert np.isfinite(w).all()
                # Orthants are fixed to the observed directions in the original five-band hippocampal comparison.
                for which,sign in [([2],[1]),([3],[1]),([4],[-1]),([5],[1]),([6],[1]),([7],[1]),
                                  ([2,3],[1,1]),([2,3,4],[1,1,-1]),([5,6],[1,1])]:
                    keep=(np.array(sign)*(b[:,which]-w[which])<=1.e-10).all(1)
                    tags=genes+['Abcc8/Kcnj11','Trpm4/Kcnj11','Abcc8/Trpm4']
                    result.append([region,bins,factor,w[1],'+'.join(tags[j-2]for j in which),len(b),sum(keep),
                                   *w[2:],*np.median(b[:,2:5],0)])
    save(out/'orient365.tsv','group bins support_factor divisor peers nonpositive ratio lower higher absolute any_divisor both_choose',audit)
    save(out/'context365.tsv','group bins support_factor weight item complete references_at_least_as_extreme A T K A_K T_K A_T median_A median_T median_K',result)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
