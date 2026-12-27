"""Descriptive within-mouse contrasts in the public UCSC whole-brain perturbation screen."""
from pathlib import Path
import gzip
import json
import hashlib
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "axonal_reserve_20261225"))
from mosaic import animals
import zlib
from pv_transfer import save
from fetch import get


def inputs(cache):
    cache.mkdir(exist_ok=True, parents=True)
    manifest = HERE / "opposed.sha256"
    genes = []
    for line in manifest.read_text().splitlines():
        digest, name = line.split()
        if name.endswith(".bin"):
            genes.append(name[:-4])
        path = cache / name
        if not path.exists():
            if name == "media-3.xlsx":
                get(cache, name, "https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx")
            elif name == "index.json":
                get(cache, name, "exprMatrix.json")
            elif name.endswith(".bin"):
                index = json.loads((cache / "index.json").read_text())
                get(cache, name, "exprMatrix.bin", index[name[:-4]])
            elif name.endswith(".gz"):
                get(cache, name, "metaFields/" + name[:-3] + ".bin.gz")
            else:
                get(cache, name)
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(name)
    return genes


def run(cache, out):
    genes = inputs(cache)
    out.mkdir(exist_ok=True, parents=True)
    fields = {v["name"]: v for v in json.loads((cache/"dataset.json").read_text())["metaFields"]}

    def meta(k):
        return np.frombuffer(gzip.decompress((cache/(k+".gz")).read_bytes()), fields[k]["arrType"].lower())

    def names(k):
        return [s for s,n in fields[k]["valCounts"]]

    targets = ["Wwox", "Non_target", "Safe_target"]
    codes = [names("gene_target").index(g) for g in targets]
    tag = meta("gene_target")
    keep = np.isin(tag, codes)
    arms = (tag[keep,None] == np.array(codes)).argmax(axis=1)
    depth = meta("numRNAUMIs")[keep].astype(float)
    counts = []
    for gene in genes:
        b = zlib.decompress((cache/(gene+".bin")).read_bytes())
        pos = 2 + int.from_bytes(b[:2],"little")
        assert b[2:pos].decode() == gene
        log_values = np.frombuffer(b,"<f4",offset=pos)
        raw = np.expm1(log_values[keep].astype(float)) * depth / 10000
        assert np.min(raw) >= 0 and np.abs(raw - np.rint(raw)).max() < 0.001
        counts.append(np.rint(raw))
    x = np.column_stack(counts)
    info = animals(cache/"media-3.xlsx")
    source = meta("source")[keep]
    litter = np.array([info[name][0] for name in names("source")])[source]
    cat = np.column_stack([meta(k)[keep] for k in ("source","batch","predicted_group","predicted_subclass")])
    cortex, hip, hyp = [meta("region_level2")[keep] == names("region_level2").index(s)
                        for s in ("Isocortex","HIP","HY")]
    exc, inh = [meta("neuron_type")[keep] == names("neuron_type").index(s) for s in ("Glut","GABA")]
    pv = cat[:,3] == names("predicted_subclass").index("052 Pvalb Gaba")
    census, estimates, modules = [], [], []
    rng = np.random.default_rng(20261227)
    # Post hoc sensitivity checks. Ratios compare equal-weight geometric means of gene folds.
    sets = {"ketone":"Bdh1 Oxct1 Acat1", "matrix":"Mdh2 Ndufs1 Ogdh Sdha Tomm20 Vdac1",
            "Sirt3":"Sirt3", "MPC":"Mpc1 Mpc2", "Kcnj11":"Kcnj11", "Abcc8":"Abcc8",
            "Adora1":"Adora1","MCT2":"Slc16a7","Acat1":"Acat1","Wwox":"Wwox"}
    for area, selector in [("CTX_PV", cortex & inh & pv), ("CTX_other_GABA", cortex & inh & ~pv),
                           ("CTX_Glut", cortex & exc), ("HIP_Glut", hip & exc), ("HY", hyp)]:
        for i, arm in enumerate(targets):
            group = selector & (arms == i)
            counts = x[group]
            census.append([area,arm,len(counts),len(np.unique(source[group])),
                           *[(counts[:,genes.index(g)] >= n).sum() for g in ["Hcrt","Hdc","Pmch"] for n in (1,2,5)]])
        for bins in [5,3,10]:
            q = np.searchsorted(np.quantile(depth[selector],np.arange(1,bins)/bins),depth[selector])
            _, st = np.unique(np.column_stack([cat[selector],q]),axis=0,return_inverse=True)
            st = st.ravel()
            size = np.bincount(3*st+arms[selector],minlength=3*(st.max()+1)).reshape(-1,3)
            w = size.min(1)[st]/size[st,arms[selector]]
            ix = np.flatnonzero(selector)[w>0]
            if not len(ix):
                continue
            w = w[w>0]
            a = arms[ix]
            assert np.allclose(np.bincount(a,weights=w),w.sum()/3)
            ls, li = np.unique(litter[ix],return_inverse=True)
            b = np.zeros((len(ls),3,len(genes)))
            np.add.at(b,(li.ravel(),a),x[ix]*(w*1e6/depth[ix])[:,None])
            c = b.sum(axis=0)
            if area != "HY":
                draws = rng.multinomial(len(ls), np.ones(len(ls))/len(ls), size=20000)
                idx = {name:[genes.index(g) for g in panel.split()] for name,panel in sets.items()}
                data = np.concatenate([c[None], (draws @ b.reshape(len(ls),-1)).reshape(-1,3,len(genes))])
                with np.errstate(divide="ignore", invalid="ignore"):
                    rat = data[:,0]/data[:,1:].mean(1)
                    geom = {name:np.exp(np.mean(np.log(rat[:,ids]),axis=1)) for name,ids in idx.items()}
                    for item, ref in [(k,None) for k in sets]+[("ketone","matrix"),("ketone","MPC"),
                                                           ("Sirt3","matrix"),("Acat1","matrix"),("Abcc8","Kcnj11")]:
                        vals = geom[item] if ref is None else geom[item]/geom[ref]
                        good = vals[1:][np.isfinite(vals[1:])]
                        modules.append([area,bins,item,ref or "none",len(ls),vals[0],len(good),
                                        *np.quantile(good,[0.025,0.975])])
            raw = np.stack([x[ix][a==j].sum(0).astype(int) for j in range(3)])
            with np.errstate(divide="ignore",invalid="ignore"):
                fold = c[0]/c[1:].mean(0)
                om = c[None]-b
                loo = om[:,0]/om[:,1:].mean(1)
                splits = c[0]/c[1:]
            for j,g in enumerate(genes):
                usable = np.isfinite(loo[:,j]) & (om[:,1:,j].mean(1)>1e-8)
                bounds = [loo[usable,j].min(),loo[usable,j].max()] if usable.all() else [np.nan]*2
                numbers = [*c[:,j]/(w.sum()/3),fold[j],*splits[:,j],*bounds]
                estimates.append([area,bins,g,*np.bincount(a),w.sum()/3,len(np.unique(source[ix])),len(ls),
                                  *raw[:,j],*[v if np.isfinite(v) else "NA" for v in numbers]])
    save(out/"opposed_modules.tsv","region bins item reference litters ratio usable q025 q975",modules)
    save(out/"opposed_counts.tsv","region arm profiles mice Hcrt1 Hcrt2 Hcrt5 Hdc1 Hdc2 Hdc5 Pmch1 Pmch2 Pmch5",census)
    save(out/"opposed_guides.tsv","region bins gene W_n N_n S_n weight mice litters W_umi N_umi S_umi W_cpm N_cpm S_cpm ratio vs_N vs_S omit_litter_min omit_litter_max",estimates)


if __name__ == "__main__":
    run(*map(Path,sys.argv[1:]))
