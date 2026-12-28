"""Chromosome sensitivity for matched mouse coding expression. No inferred sex labels."""
from tissue176 import readtissue, Path, sys, np, save, READER, importlib, gzip, re
from collections import defaultdict


def run(out):
    spec = importlib.util.spec_from_file_location('public_reader',READER)
    r = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    paths = r.check_inputs()
    chrom = defaultdict(set)
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')),'rt') as f:
        for line in f:
            if not line.startswith(">"):continue
            g = re.search(r'gene_symbol:(\S+)',line)
            c = re.search(r'chromosome:GRCm38:([^:]+)',line)
            if g and c:
                chrom[g[1].upper()].add(c[1])
    genes = sorted(g for g in chrom if chrom[g]=={"X"})
    assert "SLC38A5" in genes
    signatures = ["DDX3Y","KDM5D","UTY","EIF2S3Y"]
    rows = []
    for study,scope,t,ctrl,_ in readtissue(genes+signatures+["XIST","SLC38A3"]):
        if study not in ("GSE158681","GSE158682") or scope!="all":
            continue
        x = t["XIST"]
        present = np.sum([t[g]>=1 for g in signatures],axis=0)
        groups = [("all",ctrl|~ctrl),("Xist_low_Y_detected",(x<1)&(present>=2)),
                  ("Xist_detected_Y_low",(x>=1)&(present==0)),("remaining",~((x<1)&(present>=2)))]
        use = [g for g in genes if g!="SLC38A5" and min(t[g])>0]
        m = np.stack([t[g] for g in use])
        for label,idx in groups:
            c,k = ctrl&idx,~ctrl&idx
            estimates = ["NA"]*4
            if c.any() and k.any():
                def fold(y):
                    return 2**(np.log2(y[...,k]).mean(-1)-np.log2(y[...,c]).mean(-1))
                peer = fold(m)
                f = fold(t["SLC38A5"])
                estimates = [f,np.median(peer),f/np.median(peer),int(sum(peer<=f))]
            rows.append([study,label,c.sum(),k.sum(),len(use),*estimates])
    save(out/"chrom177.tsv","dataset marker_screen nC nK other_X Slc38a5_TPM other_X_median relative others_le",rows)


if __name__=="__main__":
    run(Path(sys.argv[1]))
