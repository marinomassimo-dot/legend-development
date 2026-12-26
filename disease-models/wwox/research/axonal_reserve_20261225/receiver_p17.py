"""Public P17 hippocampus. Same gates and input hashes as the preceding review."""
from pathlib import Path
import sys
import numpy as np
import converge
import astrostate
from pv_transfer import save


def check(out):
    original = astrostate.PANEL
    try:
        astrostate.PANEL = 'GJD2 SARM1 PVALB SST LHX6 KCNC1'.split()
        r, _, d, x, arm = astrostate.read()
    finally:
        astrostate.PANEL = original
    counts = {name:sum((x[g]>0).astype(int) for g in genes.split()) for name,genes in r.CLASSES.items()}
    co = sum((v>=2).astype(int) for v in counts.values())
    base = (co==1) & (counts['inh']>=2)
    raw = []
    for gate, mask in [('all',d>0),('inh1',(counts['inh']>=1)&(d>=500)),('inh2',base & (d>=500)),
                       ('inh2_deep',base & (d>=1500)),('inh2_PVproxy',base & (d>=500) & ((x['PVALB']+x['KCNC1'])>0))]:
        for i, label in enumerate(['ctrl','ko']):
            k = mask & (arm==i)
            for gene in ['GJD2','PVALB','SST','LHX6','KCNC1','SARM1']:
                raw.append([gate,label,gene,int(k.sum()),int(d[k].sum()),int(x[gene][k].sum()),
                            int((x[gene][k]>0).sum()),int(((x[gene][k]>0)&(x['GJD2'][k]>0)).sum())])
    save(out/'receiver_gates.tsv','gate group gene n umi molecules detected also_Gjd2',raw)
    old = converge.GENES
    rows = []
    try:
        converge.GENES = 'Gjd2 Sarm1 Nmnat2 Sirt3 Nadk2 Idh2 Gsr'.split()
        for cls, gate, d, x, a, w in converge.p17():
            if cls == 'astro':
                continue
            for i, label in enumerate(['ctrl', 'ko']):
                k = (a==i) & (w>0)
                for gene, val in x.items():
                    rows.append([cls,gate,label,gene,int(k.sum()),round(w[k].sum()),int(val[k].sum()),
                                 int(np.sum(val[k]>0)),np.average(1e6*val[k]/d[k],weights=w[k]),
                                 int(((val[k]>0)&(x['Gjd2'][k]>0)).sum())])
    finally:
        converge.GENES = old
    save(out/'receiver_p17.tsv','class gate arm gene nuclei weight molecules positive cpm also_Gjd2',rows)


if __name__ == '__main__':
    check(Path(sys.argv[1]))
