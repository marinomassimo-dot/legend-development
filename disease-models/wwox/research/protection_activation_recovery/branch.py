"""Matched guide comparisons. Public postnatal mosaic nuclei, no functional inference."""
from pathlib import Path
import gzip
import json
import hashlib
import sys
import zlib
import numpy as np
from opposed import inputs, get, save, animals

HERE = Path(__file__).resolve().parent
PANEL = "Wwox Adora1 Abcc8 Kcnj11 Kcnj6 Kcnj3 Abcc9 Trpm4 Kcnj8 Adk Nt5e Slc29a1 Slc29a2 Entpd1 Ada Panx1 Ppp1r9a Rgs4 Kcnq2 Kcnq3 Kcnc1 Kcnc2 Sirt3 Oxct1 Acat1 Bdh1 Sucla2 Suclg1 Suclg2 Dlst Ogdh Mmut Pcca Pccb Mpc1".split()


def data(cache):
    inputs(cache)
    index = json.loads((cache/"index.json").read_text())
    for line in (HERE/"branch.sha256").read_text().splitlines():
        digest, name = line.split()
        path = cache/name
        if not path.exists():
            get(cache, name, "exprMatrix.bin", index[name[:-4]])
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    fields = {v["name"]:v for v in json.loads((cache/"dataset.json").read_text())["metaFields"]}

    def meta(k):
        return np.frombuffer(gzip.decompress((cache/(k+".gz")).read_bytes()), fields[k]["arrType"].lower())

    def names(k):
        return [s for s,n in fields[k]["valCounts"]]

    targets = ["Wwox","Adk","Mpc1","Kcnj6","Kcnc1","Kcnq2","Kcna1","Non_target","Safe_target"]
    codes = [names("gene_target").index(g) for g in targets]
    tag = meta("gene_target")
    keep = np.isin(tag,codes)
    arms = (tag[keep,None]==np.array(codes)).argmax(axis=1)
    depth = meta("numRNAUMIs")[keep].astype(float)
    cols = []
    for gene in PANEL:
        buf = zlib.decompress((cache/(gene+".bin")).read_bytes())
        start = 2+int.from_bytes(buf[:2],"little")
        assert buf[2:start].decode()==gene
        raw = np.expm1(np.frombuffer(buf,"<f4",offset=start)[keep].astype(float))*depth/10000
        assert np.min(raw)>=0 and np.abs(raw-np.rint(raw)).max()<.001
        cols.append(np.rint(raw))
    raw = np.column_stack(cols)
    info = animals(cache/"media-3.xlsx")
    cat = np.column_stack([meta(k)[keep] for k in ("source","batch","predicted_group","predicted_subclass")])
    lit = np.array([info[name][0] for name in names("source")])[cat[:,0]]
    def has(k,v):
        return meta(k)[keep]==names(k).index(v)
    hip = has("region_level2","HIP") & has("neuron_type","Glut")
    pv = has("region_level2","Isocortex") & has("neuron_type","GABA") & has("predicted_subclass","052 Pvalb Gaba")
    cortex = has("region_level2","Isocortex") & has("neuron_type","Glut")
    hip_pv = has("region_level2","HIP") & has("neuron_type","GABA") & has("predicted_subclass","052 Pvalb Gaba")
    names_sc = np.array(names("predicted_subclass"))[cat[:,-1]]
    parts = {k:hip & (names_sc==v) for k,v in (("CA1_ProS","016 CA1-ProS Glut"),("CA3","017 CA3 Glut"),("DG","037 DG Glut"))}
    return raw, cat, lit, depth, arms, targets, hip, pv, cortex, hip_pv, parts


def run(cache,out):
    x,cat,lit,depth,arms,targets,hip,pv,cortex,hip_pv,parts = data(cache)
    out.mkdir(exist_ok=True,parents=True)
    records, overlap, effects = [], [], []
    for target,g in enumerate(targets[:-2]):
        for region,reg in [("HIP",hip),("CTX_PV",pv),("CTX_Glut",cortex),("HIP_PV",hip_pv)]:
            if target and region in ("CTX_Glut","HIP_PV"):
                continue
            use = reg & ((arms==target)|(arms>=len(targets)-2))
            ids = np.flatnonzero(use)
            a = np.where(arms[ids]==target,0,arms[ids]-len(targets)+3)
            for bins in [5,3,10]:
                q = np.searchsorted(np.quantile(depth[ids],np.arange(1,bins)/bins),depth[ids])
                _,s = np.unique(np.column_stack([cat[ids],q]),axis=0,return_inverse=True)
                s = s.ravel()
                z = np.bincount(s*3+a,minlength=3*(s.max()+1)).reshape(-1,3)
                w = z.min(1)[s]/z[s,a]
                groups = {region:np.ones(len(ids),bool)}
                if region=="HIP" and target==0:
                    for part,mask in parts.items():
                        groups[part] = mask[ids]
                        groups["without_"+part] = ~mask[ids]
                for label,subset in groups.items():
                    keep = subset & (w>0)
                    if not keep.any():
                        continue
                    ix = ids[keep]
                    arm,wt = a[keep],w[keep]
                    weight = wt.sum()/3
                    assert np.allclose(np.bincount(arm,weights=wt),weight)
                    c = x[ix]
                    cpm = c*1e6/depth[ix,None]
                    families,l = np.unique(lit[ix],return_inverse=True)
                    b = np.zeros((len(families),3,len(PANEL)))
                    np.add.at(b,(l.ravel(),arm),wt[:,None]*cpm)
                    sums = b.sum(0)
                    means = sums/weight
                    counts = np.stack([c[arm==i].sum(0).astype(int) for i in range(3)])
                    det = np.stack([((c[arm==i]>0)*wt[arm==i,None]).sum(0)/weight for i in range(3)])
                    component = np.stack([(c[arm==i]*wt[arm==i,None]).sum(0)/
                                          (depth[ix][arm==i]*wt[arm==i]).sum() for i in range(3)])
                    with np.errstate(divide="ignore",invalid="ignore"):
                        ratio = means[0]/means[1:].mean(0)
                        pooled = component[0]/component[1:].mean(0)
                        om = sums[None]-b
                        loo = om[:,0]/om[:,1:].mean(1)
                        splits = means[0]/means[1:]
                    context = [g,label,bins,len(np.unique(cat[ix,0])),len(families),weight,*np.bincount(arm)]
                    for j,name in enumerate(PANEL):
                        bounds = [loo[:,j].min(),loo[:,j].max()] if len(families)>1 and (om[:,1:,j].mean(1)>1e-8).all() else [np.nan]*2
                        vals = [*means[:,j],ratio[j],*splits[:,j],pooled[j],*bounds,*det[:,j]]
                        records.append(context+[name,*counts[:,j],*[v if np.isfinite(v) else "NA" for v in vals]])
                    if target!=0:
                        continue
                    for names in ["Abcc8 Adora1","Abcc8 Kcnj11","Abcc8 Kcnj11 Adora1","Kcnj6 Adora1","Abcc8 Trpm4","Ppp1r9a Adora1"]:
                        cols = [PANEL.index(n) for n in names.split()]
                        for i in range(3):
                            hits = (c[arm==i][:,cols]>0)
                            strata = s[keep][arm==i]
                            ns = np.bincount(strata)
                            e = ns.astype(float)
                            for hit in hits.T:
                                e *= np.bincount(strata,weights=hit)/np.maximum(ns,1)
                            _,coarse = np.unique(np.column_stack([cat[ix[arm==i],3],q[keep][arm==i]]),axis=0,return_inverse=True)
                            coarse = coarse.ravel()
                            n2 = np.bincount(coarse)
                            e2 = n2.astype(float)
                            for hit in hits.T:
                                e2 *= np.bincount(coarse,weights=hit)/np.maximum(n2,1)
                            overlap.append([label,bins,names,i,len(hits),hits.all(1).sum(),e.sum(),int(ns[ns>1].sum()),e2.sum()])
                    if region=="HIP":
                        for gene in ("Abcc8","Adora1","Kcnj11","Wwox","Slc29a1","Adk","Nt5e"):
                            j = PANEL.index(gene)
                            effects.append([label,bins,gene,weight,means[0,j],means[1:,j].mean(),sums[0,j]-sums[1:,j].mean()])
    save(out/"branch_profiles.tsv","target region bands mice litters weight targeted non_target safe_target gene raw_T raw_N raw_S cpm_T cpm_N cpm_S fold vs_N vs_S pooled loo_min loo_max detected_T detected_N detected_S",records)
    save(out/"branch_overlap.tsv","region bands genes arm profiles joint expected_exact n_in_multicell_strata expected_subclass_depth",overlap)
    save(out/"branch_parts.tsv","region bands gene weight cpm_T cpm_controls weighted_difference",effects)


if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
