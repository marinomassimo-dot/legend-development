"""Cross-cell reference sensitivity for public P17 Wwox tissue.
From repository root: python3 profiles177.py OUT. Requires numpy, xlrd and pinned inputs.
"""
from pathlib import Path
import collections
import gzip
import hashlib
import itertools
import sys
import xlrd
import numpy as np
from tissue176 import readtissue, save

CELL = "Astrocyte Neuron OPC NFO MO Microglia Endothelial".split()
GENES = ("Slc38a3 Slc38a5 Slc38a2 Slc38a1 Glul Slc1a2 Slc1a3 Slc7a11 Slc1a1 "
         "Slc7a5 Pcx Mpc2 Phgdh Gclc Gclm Gss Gsr Ggt1 Ggt5 Anpep Abcc1 "
         "Gad1 Gad2 Pvalb Slc32a1 Syt2 Syt1 Rhot1 Snph Ckb Ckmt1").upper().split()
HERE = Path(__file__).parent


def reference():
    cells = []
    for line in (HERE/"profiles177.sha256").read_text().splitlines():
        sha,name = line.split()
        contents = Path(name).read_bytes()
        assert hashlib.sha256(contents).hexdigest()==sha
        if "_WC" in name:
            continue
        cell = CELL[len(cells)//2]
        assert name.endswith("_"+cell+str(len(cells)%2+1)+".xls.gz")
        book = xlrd.open_workbook(file_contents=gzip.decompress(contents),on_demand=True)
        s = book.sheet_by_name("UCSC Genes FPKM")
        names = [str(n).upper() for n in s.col_values(0)[1:]]
        count = collections.Counter(names)
        data = {n:v for n,v in zip(names,s.col_values(1)[1:]) if count[n]==1}
        cells.append(data)
        book.release_resources()
    common = sorted(set.intersection(*(set(c) for c in cells)))
    x = np.array([[c[k] for k in common] for c in cells]).T
    assert (x>=0).all() and len(cells)==14
    return common, x.reshape(len(common),7,2)


def profile(x):
    return np.sqrt(x/x.sum(axis=1,keepdims=True))


def run(out):
    genes,raw = reference()
    ref = raw.mean(axis=2)
    sub = [g for g in GENES if g in genes]
    print("unmapped",sorted(set(GENES)-set(sub)))
    table = []
    for g in sub:
        i = genes.index(g)
        table.append([g,*ref[i],CELL[ref[i].argmax()],*raw[i,0],*raw[i,6]])
    save(out/"origin177.tsv","gene "+" ".join(CELL)+" largest astro1 astro2 endo1 endo2",table)
    # Choose references without genotype labels. The pooled geometric expression filter
    # uses both arms symmetrically. Within-sample contrasts remove library-wide shifts.
    estimates = []
    byref = []
    for study,scope,t,ctrl,_ in readtissue(genes):
        if study not in ("GSE158681","GSE158682") or scope!="coding":
            continue
        idx = [i for i,g in enumerate(genes) if min(t[g])>0 and ref[i].sum()>=1]
        ids = np.array(genes)[idx]
        pool = np.flatnonzero(~np.isin(ids,GENES))
        obs = np.log2(np.stack([t[g] for g in ids]))
        fc = obs[:,~ctrl].mean(1)-obs[:,ctrl].mean(1)
        level = obs.mean(1)
        variations = np.array([0,*range(1,129)])
        choices = list(itertools.product([0,1],repeat=7))
        for g in sub:
            if g not in ids:
                print(study,g,"unavailable")
                continue
            j = list(ids).index(g)
            # Stress-test all 128 ways to pick one sorted reference per cell class.
            results = collections.defaultdict(list)
            for k in variations:
                base = ref[idx] if k==0 else raw[np.array(idx)[:,None],np.arange(7),choices[k-1]]
                v = np.flatnonzero(base.sum(1)>0)
                if base[j].sum()==0:continue
                dist = np.full(len(base),np.inf)
                h = profile(base[v])
                dist[v] = ((h-np.sqrt(base[j]/base[j].sum()))**2).sum(1)/2
                for rule in ["shape","shape_level"]:
                    dx = dist if rule=="shape" else dist+((level-level[j])/8)**2
                    order = pool[np.argsort(dx[pool],kind="stable")[:100]]
                    assert np.isfinite(dx[order]).all()
                    for size in (20,50,100):
                        s = order[:size]
                        diff = fc[j]-np.median(fc[s])
                        results[rule,size].append([k,2**diff,np.mean(fc[s]<=fc[j]),np.sqrt(dist[s].mean())])
                        if k==0 and rule=="shape_level" and size==50:
                            omit = []
                            for z in range(len(ctrl)):
                                b = np.arange(len(ctrl))!=z
                                val = obs[:,b&~ctrl].mean(1)-obs[:,b&ctrl].mean(1)
                                omit.append(2**(val[j]-np.median(val[s])))
                            byref.append([study,g,len(pool),2**fc[j],2**np.median(fc[s]),
                                          2**diff,min(omit),max(omit),int(sum(fc[s]<=fc[j])),
                                          ",".join(ids[s])])
            for (rule,size),values in results.items():
                a = np.array(values)
                assert a[0,0]==0
                lo,med,hi = np.quantile(a[1:,1],[0,.5,1]) if len(a)>1 else ["NA"]*3
                estimates.append([study,g,rule,size,*a[0,1:],len(a)-1,lo,med,hi])
    save(out/"compare177.tsv","study gene candidates tpm_fold peer_median relative omit_lo omit_hi peers_le names",byref)
    save(out/"stress177.tsv","study gene match k relative peer_fraction_le rms_hellinger n_alternates alt_min alt_median alt_max",estimates)


if __name__=="__main__":
    run(Path(sys.argv[1]))
