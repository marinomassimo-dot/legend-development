"""Cell sensitivity after cycle 110, adapted from opposed.py. Descriptive contrasts in the public UCSC whole-brain perturbation screen."""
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
    manifest = HERE / "statecell.sha256"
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


def load_arms(cache):
    genes = inputs(cache)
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
    th = meta('region_level2')[keep] == names('region_level2').index('TH')
    nn = meta('neuron_type')[keep] == names('neuron_type').index('Non-Neuron')
    return genes, targets, arms, depth, x, source, litter, cat, cortex, hip, exc, inh, pv, th, nn


def run(cache, out):
    out.mkdir(exist_ok=True, parents=True)
    genes, targets, arms, depth, x, source, litter, cat, cortex, hip, exc, inh, pv, th, nn = load_arms(cache)
    tests = [('TH_Glut',th & exc), ('TH_GABA',th & inh), ('CTX_PV',cortex & inh & pv),
             ('CTX_Glut',cortex & exc), ('CTX_other_GABA',cortex & inh & ~pv),
             ('CTX_non_neuron',cortex & nn), ('HIP_Glut', hip & exc)]
    coverage, contrasts = [], []
    for label, selector in tests:
        for i,arm in enumerate(targets):
            group = selector & (arms == i)
            vals = x[group]
            for j,g in enumerate(genes):
                coverage.append([label, arm, g, len(vals), len(np.unique(source[group])),
                                 int(vals[:,j].sum()),int((vals[:,j]>0).sum()),
                                 np.mean(vals[:,j]*1e6/depth[group]) if len(vals) else 'NA'])
        for bins in [5,3,10]:
            if not selector.any():
                continue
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
            ls = np.unique(litter[ix])
            raw = np.stack([x[ix][a==j].sum(0).astype(int) for j in range(3)])
            def means(mask):
                return np.stack([np.average(x[ix][t]*1e6/depth[ix][t,None],axis=0,weights=w[t])
                                 for j in range(3) for t in [mask & (a==j)]])
            def divide(p,q):
                return np.divide(p,q,out=np.full_like(p,np.nan),where=q>0)
            def stats(c):
                r = divide(c[0],c[1:].mean(0))
                return np.r_[r,divide(r[genes.index('Hcn2')],r[genes.index('Hcn4')])]
            c = means(np.ones(len(a),bool))
            r = stats(c)
            loo = np.stack([stats(means(litter[ix]!=l)) for l in ls]) if len(ls)>1 else np.full((1,len(r)),np.nan)
            for j,g in enumerate(genes+['Hcn2_vs_Hcn4']):
                bounds = [loo[:,j].min(),loo[:,j].max()]
                line = [*raw[:,j],*c[:,j]] if j<len(genes) else ['NA']*6
                contrasts.append([label,bins,g,*np.bincount(a),w.sum()/3,len(np.unique(source[ix])),len(ls),
                                  *line,*[v if np.isfinite(v) else 'NA' for v in [r[j],*bounds]]])
    save(out/'statecell_coverage.tsv','subset arm gene nuclei mice umi detected mean_cpm',coverage)
    save(out/'statecell.tsv','subset bins gene W_n N_n S_n weight mice litters W_umi N_umi S_umi W_cpm N_cpm S_cpm ratio omit_min omit_max',contrasts)


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:]))

