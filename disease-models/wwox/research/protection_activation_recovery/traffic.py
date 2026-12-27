"""Cycle 96. Public matrices only. Reuse cycle 95 gates and control arms."""
import csv
import gzip
import hashlib
import itertools
import json
from pathlib import Path
import sys
import tempfile
import numpy as np
import preservation as p
import preservation_check as pc
from pv_transfer import save

HERE = Path(__file__).resolve().parent
PANEL = (HERE / "traffic.sha256").read_text().splitlines()
GENES = [s.split()[1][:-4] for s in PANEL]
# Exact protein SHA256 from UniProt P97300, isoforms 2, 1, 3 respectively.
PROTEINS = {
    # UniProt P60879-1 (b) and P60879-2 (a), developmental comparator.
    "91a6e9a883600e47c7dc751635104ce2810e0a55cc45f218d2dca06fc0027f47": "snap_b",
    "65c74ef6c4b7dde9888337129fcc663ce9448b4672f08d426b8cc44f641efd25": "snap_a",
    "a2bcd4093a23060782c1c8bea5b3e98acea6c78fd5aaa1cb8eab046d8d881ce9": "long",
    "1fff30dd97639cc4fd06ae4f9433bab75922f0e32debfd52efe1059ff2a22830": "short",
    "4068498453489d6ab2e3924db812a6da69215f4e79387ecfe01b1a003758e755": "short",
}
STD = dict(zip(map(''.join, itertools.product('TCAG', repeat=3)),
               'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'))


def coding(cache, out):
    seq = {}
    with gzip.open(cache / "Mus_musculus.GRCm38.cdna.all.fa.gz", "rt") as f:
        for line in f:
            if line.startswith(">"):
                name = line[1:].split()[0] if ((" gene_symbol:Nptn " in line or " gene_symbol:Snap25 " in line) and
                                                " transcript_biotype:protein_coding " in line) else ""
            elif name:
                seq[name] = seq.get(name, "") + line.strip()
    records = []
    for name, dna in seq.items():
        aa = ["".join(STD.get(dna[i:i+3], "?") for i in range(f, len(dna)-2, 3))
              for f in range(3)]
        prot = max((z[z.index("M"):] for v in aa for z in v.split("*") if "M" in z), key=len)
        digest = hashlib.sha256(prot.encode()).hexdigest()
        records.append([name, len(prot), digest, PROTEINS.get(digest, "other")])
    assert sorted(x[3] for x in records) == ["long","other","other","other","short","short","snap_a","snap_b"]
    save(out/"traffic_proteins.tsv", "transcript aa protein_sha256 exact_class", records)
    return {i.split('.')[0]: (n, k) for i,n,h,k in records}


def isoforms(cache, out):
    select = coding(cache, out)
    records, per = [], []
    for study in ["GSE158681","GSE158682"]:
        name = next(s.split()[1] for s in (HERE/"preservation.sha256").read_text().splitlines()
                    if s.split()[1].startswith(study+"_"))
        with gzip.open(cache/name, "rt") as f:
            rd = csv.reader(f, delimiter="\t")
            ids = next(rd)[3:]
            selected = [r for r in rd if r[0].split('.')[0] in select]
        assert len(selected) == len(select)
        for model,c,k in p.REGIONS[study]:
            ix = [i for i,s in enumerate(ids) if s.startswith((c,k))]
            loss = np.array([ids[i].startswith(k) for i in ix])
            for mode in ["TPM","length_proxy"]:
                a = np.zeros((6,len(ix)))
                for r in selected:
                    n,cl = select[r[0].split('.')[0]]
                    value = np.array([float(r[3+i]) for i in ix])
                    if mode == "length_proxy":
                        value *= float(r[2])
                    a[0] += value*(cl=="long")
                    a[1] += value*(cl=="short")
                    a[2] += value*(n==277 and cl=="other")
                    a[3] += value*(not cl.startswith("snap"))
                    a[4] += value*(cl=="snap_b")
                    a[5] += value*(cl=="snap_a")
                long,short,possible,total,snap_b,snap_a = a
                assert np.all(snap_a>0) and np.all(snap_b>0)
                assert np.all(long>0) and np.all(short>0)
                for pos,j in enumerate(ix):
                    per.append([model,mode,ids[j],*a[:,pos],long[pos]/total[pos]])
                for label,v in [("long",long),("short",short),("long_over_short",long/short),
                                ("long_over_all_coding",long/total),
                                ("snap_b_over_a",snap_b/snap_a),
                                ("long_vs_snap_b",long/snap_b),
                                ("short_vs_snap_a",short/snap_a),
                                ("ratio_of_ratios",long* snap_a/(short*snap_b)),
                                ("long_over_wider_short",long/(short+possible))]:
                    y = np.log2(v)
                    delta = lambda b: y[b].mean()-y[~b].mean()
                    perm = [delta(np.isin(np.arange(len(ix)),i)) for i in
                            itertools.combinations(range(len(ix)), int(loss.sum()))]
                    records.append([model,mode,label,*p.effect(y,loss,np.zeros(len(ix)))[:3],
                                    sum(abs(t)>=abs(delta(loss))-1e-10 for t in perm),len(perm)])
    save(out/"traffic_isoforms.tsv","model scale readout fold low high tail allocations",records)
    save(out/"traffic_libraries.tsv","model scale library long short other277 coding snap_b snap_a long_share",per)


def bulk(cache, out):
    syn = "SYN1 SNAP25 SYT1 MAP2"
    carrier = "SLC2A3 SLC12A5 SLC6A8 SLC17A7 ATP1A3"
    panels = [(g.upper(),syn) for g in GENES]+[(g.upper(),carrier) for g in GENES
                                              if g.upper() not in carrier.split()]
    for base in ["GRIA2 GRIA3","NPTN","PICK1","RAB11A RAB11B","GABRA1 GABRA2 GABRG2"]:
        panels.extend([(g,base) for g in ["SLC16A7","SLC1A1","SLC16A7 SLC1A1"]])
    for g in ["KCNA1 KCNA2 KCNAB2","NPTN","SLC16A7","PICK1","ATP2B2","GABRA1","SLC1A1"]:
        for base in ["PCP2 CALB1 GRID2 ITPR1","PVALB GAD1 GAD2 SLC32A1"]:
            panels.append((g,base))
    for g in ["PANK2","SLC25A16","SLC25A42","COASY","SLC25A16 SLC25A42"]:
        panels.append((g,"CS MDH2 SDHA NDUFS1 VDAC1"))
    pc.CHECKS = panels
    pc.within(cache,out)
    (out/"preservation_checks.tsv").rename(out/"traffic_bulk.tsv")


def mixture(cache, out):
    # Two-source counterfactual in ratios of arithmetic group means.
    # Long transcripts follow neuronal RNA. A fraction f of short control
    # transcripts follows a second source. r = 1/(1+f*(source/neuronal-1)).
    with (out/"traffic_libraries.tsv").open() as f:
        libs = list(csv.DictReader(f, delimiter="\t"))
    rows = []
    for model,x,genes,ko,sex in p.inputs(cache):
        data = [z for z in libs if z["model"]==model and z["scale"]=="TPM"]
        if not data:
            continue
        def fold(v):
            return v[ko].mean()/v[~ko].mean()
        a,b = [fold(np.array([float(z[k]) for z in data])) for k in ["long","short"]]
        for panel in ["SYN1 SNAP25 SYT1 MAP2","NEFL NEFM TUBB3 RBFOX3","SLC17A7 CAMK2A RBFOX3"]:
            for other in ["ALDH1L1 SOX9 HEPACAM","OLIG1 OLIG2 SOX10","AIF1 CX3CR1 TYROBP",
                          "PECAM1 CLDN5 KDR","GAD1 GAD2 SLC32A1"]:
                def proxy(gs):
                    y=np.array([x[genes.index(i)] for i in gs.split()])
                    assert np.min(y)>0
                    return fold(np.exp(np.log(y).mean(0)))
                neuron,source = proxy(panel),proxy(other)
                g = source/neuron
                req = (b/a-1)/(g-1) if g>1 else None
                rows.append([model,panel,other,a/b,a/neuron,b/neuron,g,b/a,
                             req if req is not None else "NA",int(req is not None and 0<=req<=1)])
    save(out/"traffic_mixture.tsv","model neuron alternative ratio long_neuron short_neuron shift required_shift required_share feasible",rows)


def load_by_id(paths, arm, genes):
    # Both overlapping Pick1 rows remain in the library size and are reported separately.
    def read(key):
        path = next(p for p in paths if f"_{arm}_filtered_{key}" in p.name)
        return gzip.open(path,"rt")
    with read("features") as f:
        rows = [s.rstrip().split("\t") for s in f]
    assert {r[0] for r in rows if r[1].upper()=="PICK1"} == {
        "ENSMUSG00000068206","ENSMUSG00000116121"}
    names = [r[1].upper() if r[0]!="ENSMUSG00000116121" else "OTHER_PICK1" for r in rows]
    assert all(names.count(g)==1 for g in genes)
    with read("matrix") as f:
        ng,n,nz = map(int,next(t for t in f if not t.startswith("%")).split())
        feat,cell,value=np.fromstring(f.read(),dtype=np.int32,sep=" ").reshape(-1,3).T
    assert ng==len(names) and nz==len(value)
    depth=np.bincount(cell-1,weights=value,minlength=n)
    mapping=np.full(ng,-1)
    mapping[[names.index(g) for g in genes]]=np.arange(len(genes))
    feature=mapping[feat-1]
    sel=feature>=0
    data=np.zeros((n,len(genes)))
    np.add.at(data,(cell[sel]-1,feature[sel]),value[sel])
    return depth,data


def main(cache,mosaic,folder,out):
    out.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td)
        bulk(cache,tmp)
        isoforms(cache,tmp)
        mixture(cache,tmp)
        pc.TEST = [g for g in GENES if g not in ["Gria2","Gria3","Cntnap1"]]
        pc.TEST.append("OTHER_PICK1")
        pc.load = load_by_id
        pc.nuclei(cache,tmp)
        (tmp/"preservation_nuclei.tsv").rename(tmp/"traffic_nuclei.tsv")
        for line in PANEL:
            digest,name=line.split()
            target=mosaic/name
            if not target.exists():
                alt=folder/name
                if not alt.exists():
                    idx=json.loads((mosaic/"index.json").read_text())
                    folder.mkdir(exist_ok=True,parents=True)
                    pc.branch.get(folder,name,'exprMatrix.bin',idx[name[:-4]])
                target=alt
            assert hashlib.sha256(target.read_bytes()).hexdigest()==digest
        combined=tmp/"inputs"
        combined.mkdir()
        for src in [mosaic,folder]:
            for path in src.iterdir():
                link=combined/path.name
                if path.is_file() and not link.exists():
                    link.symlink_to(path.resolve())
        pc.TEST = GENES
        pc.mosaic(combined,tmp)
        (tmp/"preservation_mosaic.tsv").rename(tmp/"traffic_mosaic.tsv")
        for path in tmp.glob("traffic_*.tsv"):
            (out/path.name).write_bytes(path.read_bytes())


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
