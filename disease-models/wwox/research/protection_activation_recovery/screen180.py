"""Descriptive specificity screen for the public single-guide study. No guide design.
python3 screen180.py CACHE OUT [scratch] after guide180.py from repository root.
Study genes are background perturbations, not true nulls. Shared controls and mice.
"""
from pathlib import Path
import numpy as np
from statecell import save, HERE

import csv, json, hashlib, sys, time, gzip, zlib
import tempfile

TARGET = "Srr Wwox Slc38a2 Slc7a5 Phgdh Syt1 Snap25 Grin1".split()


def read(cache):
    for record in ("statecell","pool180","guidemeta"):
        for l in (HERE/(record+".sha256")).read_text().splitlines():
            sha,name = l.split()
            assert hashlib.sha256((cache/name).read_bytes()).hexdigest()==sha
    fields = {v["name"]:v for v in json.loads((cache/"dataset.json").read_text())["metaFields"]}
    def field(name):
        return np.frombuffer(gzip.decompress((cache/(name+".gz")).read_bytes()),fields[name]["arrType"].lower())
    def names(name):
        return [s for s,n in fields[name]["valCounts"]]
    alltargets = names("gene_target")
    assert alltargets[:4]==["Unassigned","Multiple","Non_target","Safe_target"]
    single = field("num_guides")==1
    assert (single==(field("gene_target")>=2)).all()
    tag = field("gene_target")[single]
    depth = field("numRNAUMIs")[single].astype(float)
    reg = field("region_level2")[single]
    category = np.column_stack([field(g)[single] for g in ("source","batch","predicted_group","predicted_subclass","region_level2")])
    gu = field("guideUMIs")[single]
    div = field("num_genes")[single]
    nt = field("neuron_type")[single]
    ctx = reg==names("region_level2").index("Isocortex")
    hip = reg==names("region_level2").index("HIP")
    exc = nt==names("neuron_type").index("Glut")
    inh = nt==names("neuron_type").index("GABA")
    pv = category[:,3]==names("predicted_subclass").index("052 Pvalb Gaba")
    a = {}
    for g in TARGET+["Dcx","Sox11","Calb1","Slc17a7","Camk2a","Gad1","Gad2"]:
        b = zlib.decompress((cache/(g+".bin")).read_bytes())
        pos = 2+int.from_bytes(b[:2],"little")
        assert b[2:pos].decode()==g
        raw = np.expm1(np.frombuffer(b,dtype="<f4",offset=pos)[single].astype(float))*depth/10000
        assert np.min(raw)>=0 and np.abs(raw-np.rint(raw)).max()<0.001 and np.max(raw)<32767
        a[g] = np.rint(raw).astype(np.int16)
    state = np.c_[category,(a["Dcx"]+a["Sox11"])>0,a["Calb1"]>0]
    masks = {"HipExc":hip&exc,"CtxExc":ctx&exc,"CtxInh":ctx&inh,"AllExc":exc,"AllInh":inh,"AllPV":pv,
             "CtxGlutMarkers":ctx&(a["Slc17a7"]>0)&(a["Camk2a"]>0)&(a["Gad1"]+a["Gad2"]==0)}
    values = np.column_stack([a[g]*1e6/depth for g in TARGET])
    return alltargets,tag,depth,category,state,gu,div,masks,values


def summarize(arms,d,keys,source,values,bins):
    # Same overlap weights as within.match, encoding the biological strata once.
    cuts = np.quantile(d,np.arange(1,bins)/bins)
    q = np.searchsorted(cuts,d)
    key = keys*bins+q
    _,st = np.unique(key,return_inverse=True)
    st = st.ravel()
    c = np.bincount(st*3+arms,minlength=3*(st.max()+1)).reshape(-1,3)
    z = c.min(1)
    ix = np.flatnonzero(z[st]>0)
    w = z[st[ix]]/c[st[ix],arms[ix]]
    m = source[ix].astype(int)
    a = arms[ix]
    mice,inv = np.unique(m,return_inverse=True)
    if len(mice)<3:
        return None
    ids = inv.ravel()*3+a
    denom = np.bincount(ids,weights=w)
    assert (denom>0).all()
    # Equal weight by mouse, then control type. Exact match includes mouse.
    wt = w/denom[ids]
    pooled = np.stack([wt*(a==j) for j in range(3)])@values[ix]
    t,n,s = pooled
    with np.errstate(divide="ignore",invalid="ignore"):
        ratio = t*2/(n+s)
    return len(mice),sum(a==0),ratio


def run(cache,out,tmp):
    start = time.time()
    names,tag,d,meta,state,gu,div,masks,values = read(cache)
    target = names.index("Wwox")
    print("background",len(names)-5,len(tag),flush=True)
    controls = np.flatnonzero(tag<4)
    header = "group match gene targets_n mice criterion value background_n le ge median q025 q975"
    token = hashlib.sha256(Path(__file__).read_bytes()+(HERE/"pool180.sha256").read_bytes()+(HERE/"statecell.sha256").read_bytes()).hexdigest()[:16]
    output = []
    with (out/"guide180.tsv").open() as f:
        control_check = {(z["region"],z["match"],z["gene"]):z for z in csv.DictReader(f,delimiter="\t")}
    guide = np.c_[meta,gu>10]
    # Keep a reusable sorted list of non-control row indices for each gene.
    order = np.argsort(tag,kind="stable")
    off = np.searchsorted(tag[order],np.arange(len(names)+1))
    for group,sel in masks.items():
        ctrl = controls[sel[controls]]
        labels = tag[ctrl].astype(int)-1
        for label,bins,metadata in [("base",5,meta),("low",3,meta),("high",10,meta),("state",5,state),("guide",5,guide)]:
            file = tmp/(token+"-"+group+"-"+label+".tsv")
            if file.exists():
                output += list(csv.reader(file.read_text().splitlines(),delimiter="\t"))[1:]
                continue
            rows = []
            background = []
            encoded = np.zeros(len(tag),np.int64)
            for column in metadata.T:
                encoded *= int(column.max())+1
                encoded += column
            assert np.min(encoded)>=0
            ckeys,cd,cs,cv = encoded[ctrl],d[ctrl],meta[ctrl,0],values[ctrl]
            for j in range(4,len(names)):
                ix = order[off[j]:off[j+1]]
                ix = ix[sel[ix]]
                if len(ix)<3:
                    continue
                arms = np.r_[np.zeros(len(ix),int),labels]
                x = summarize(arms,np.r_[d[ix],cd],np.r_[encoded[ix],ckeys],
                              np.r_[meta[ix,0],cs],np.concatenate((values[ix],cv)),bins)
                if x is None:
                    continue
                mice,n,ratio = x
                if j==target:
                    observed = (mice,n,ratio)
                else:
                    background.append([mice,n,*ratio])
            mice,n,ratio = observed
            bg = np.array(background)
            for i,g in enumerate(TARGET):
                comp = control_check[group,label,g]
                assert mice==int(comp["mice"]) and n==int(comp["nW"])
                if comp["ratio"]=="NA":
                    continue
                assert abs(ratio[i]-float(comp["ratio"]))<1e-6
                near = (bg[:,1]>=.75*n)&(bg[:,1]<=1.25*n)&(bg[:,0]>=.75*mice)&(bg[:,0]<=1.25*mice)
                for rule,mask in [("all",bg[:,0]>0),("support",near)]:
                    a = bg[mask,i+2]
                    a = a[np.isfinite(a)]
                    assert len(a)>0
                    rows.append([group,label,g,n,mice,rule,ratio[i],len(a),int(sum(a<=ratio[i]+1e-10)),int(sum(a>=ratio[i]-1e-10)),
                                 *np.quantile(a,[.5,.025,.975])])
            scratch = file.with_suffix(".tmp")
            save(scratch,header,rows)
            scratch.replace(file)
            output.extend(rows)
            print(group,label,"complete",round(time.time()-start,1),flush=True)
    save(out/"screen180.tsv",header,output)


if __name__=="__main__":
    if len(sys.argv)>3:
        run(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
    else:
        with tempfile.TemporaryDirectory() as work:
            run(Path(sys.argv[1]),Path(sys.argv[2]),Path(work))
