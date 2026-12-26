"""Public Wwox tissue and nuclei. Compare glial contact genes with lineage and state references."""
import csv
import gzip
import re
import sys
from pathlib import Path
from collections import defaultdict

import numpy as np
import astrostate
from pv_transfer import save

GENES='GJC2 GJB1 KCNJ10 SLC16A1 SLC2A1 GJA1 GJB6 GJD2 PVALB SARM1 NMNAT2'.split()
REFS=['raw','OLIG1 OLIG2 SOX10','MYRF MAG MOG','PLP1 MBP CNP','ALDH1L1 SOX9 HEPACAM','GAD1 GAD2 SLC32A1']
STAGE='MYRF MAG MOG OPALIN CLDN11'.split()


def tissue(paths,out):
    ref={}
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')),'rt') as stream:
        for line in stream:
            if line.startswith('>') and 'transcript_biotype:protein_coding ' in line:
                name=re.search(r'gene_symbol:(\S+)',line)
                if name:
                    ref[line[1:].split('.')[0]]=name[1].upper()
    rows=[]
    for study,c,k in [('GSE158681','S_Ctrl_','S_KO_'),('GSE158682','CRTX_S_Ctrl_','CRTX_S_KO_'),
                      ('GSE158681','N_Ctrl_','N_KO_'),('GSE158681','WT_','KO_'),('GSE156243','cwt','cko')]:
        human=study=='GSE156243'
        with gzip.open(next(p for p in paths if p.name.startswith(study)),'rt') as f:
            tab=csv.reader(f,delimiter='\t')
            start=1 if human else 3
            header=next(tab)[start:]
            take=[i for i,n in enumerate(header) if n.startswith((c,k))]
            loss=np.array([header[i].startswith(k) for i in take])
            assert min(loss.sum(),(~loss).sum())>=2
            x=defaultdict(lambda:np.zeros(len(take)))
            for row in tab:
                gene=row[0] if human else ref.get(row[0].split('.')[0])
                if gene:
                    x[gene]+=np.array([float(row[i+start]) for i in take])
        if human:
            scale=sum(x.values())/1e6
            for v in x.values():
                v/=scale
        for g in GENES:
            single='MYRF MAG MOG PLP1 MBP CNP'.split() if g=='GJC2' else []
            for panel in REFS+single:
                names=[] if panel=='raw' else panel.split()
                meta=[study,c,g,panel,(~loss).sum(),loss.sum(),x[g][~loss].mean(),x[g][loss].mean()]
                if min(x[t].min() for t in [g]+names)<=0:
                    rows.append(meta+['NA']*3)
                    continue
                z=np.log(x[g])
                if names:
                    z-=np.mean([np.log(x[t]) for t in names],axis=0)
                def fold(ix):
                    return np.exp(z[ix&loss].mean()-z[ix&~loss].mean())
                omission=[fold(np.arange(len(z))!=j) for j in range(len(z))]
                rows.append(meta+[fold(np.ones(len(z),bool)),min(omission),max(omission)])
    save(out/'relay_tissue.tsv','study control_prefix gene reference n_ctrl n_loss raw_mean_ctrl raw_mean_loss fold omit_min omit_max',rows)


def nuclei(r,d,x,a,out):
    def hits(names):
        return sum((x[t]>0).astype(int) for t in names)
    core=hits('OLIG1 OLIG2 SOX10'.split())
    late=hits(STAGE)
    early=hits('PDGFRA CSPG4 VCAN'.split())
    excl=hits('SLC17A7 CAMK2A GAD1 GAD2 SLC32A1 RBFOX3'.split())<=1
    astr=hits(r.CLASSES['astro'].split())
    base=excl&(d>=500)
    late_pool=base&(late>=2)&(early==0)
    gates={'lineage':base&(core>=2),'later':late_pool,'later_lineage':late_pool&(core>=2),
           'astrocyte':base&(astr>=2)&(core<2)&(late<2)}
    rows=[]
    for gate,sel in gates.items():
        for bins in [0,3,5,10]:
            idx=np.flatnonzero(sel)
            tag=a[idx]
            w=np.ones(len(idx))
            if bins:
                bands=np.searchsorted(np.quantile(d[idx],np.arange(1,bins)/bins),d[idx])
                n=np.bincount(bands*2+tag,minlength=bins*2).reshape(-1,2)
                w=n.min(1)[bands]/n[bands,tag]
                assert np.allclose(np.bincount(tag,weights=w),n.min(1).sum())
            for j,label in enumerate(['ctrl','KO']):
                active=(tag==j)&(w>0)
                if not active.any():
                    continue
                ii=idx[active]
                for gene in GENES+['MAG','MOG','SOX10']:
                    v=x[gene][ii]
                    ww=w[active]
                    y=v*1e6/d[ii]
                    leave=(np.sum(ww*y)-ww*y)/(ww.sum()-ww)
                    rows.append([gate,bins,label,gene,len(ii),ww.sum(),(v>0).sum(),v.sum(),
                                 np.average(y,weights=ww),np.dot(v,ww)*1e6/np.dot(d[ii],ww),
                                 np.average(v>0,weights=ww),min(leave),max(leave)])
    save(out/'relay_nuclei.tsv','gate bands arm gene n weight positive raw_umi mean_cpm pooled_cpm detection omit_one_min omit_one_max',rows)


if __name__=='__main__':
    out=Path(sys.argv[1])
    astrostate.PANEL=sorted(set(astrostate.PANEL+GENES+STAGE+'OLIG1 PDGFRA CSPG4 VCAN'.split()))
    r,paths,d,x,a=astrostate.read()
    nuclei(r,d,x,a,out)
    tissue(paths,out)
