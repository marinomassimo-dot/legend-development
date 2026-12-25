"""One-background human bulk contrast. Compare sparse NPY signal to other genes."""
import argparse
import csv
import gzip
import hashlib
from pathlib import Path
import numpy as np
from downstream import READER
from pv_transfer import save

D=Path(__file__).parent
PANEL=('NPY POU3F4 TAF9B ZNF597 WWOX NADK SLC6A8 SLC1A1 GSS SLC25A52 SLC25A53 NPTX2 CD38 CHGA SST PVALB GAD1 GAD2 SLC32A1 DLX1 DLX2 DLX5 DLX6 LHX6 TTR SLC17A7 FOXG1 CCK VIP RELN NPY2R NPY1R PAX6 '
       'NPY5R PROX1 CALB1 TAC1 SATB1 NKX2-1 HTR3A MEIS2 KCNC1 KCNC2 GPHN SARM1 NAMPT NMNAT2 SLC25A51 SIRT3 NADK2 CKB '
       'SLC16A7 MPC1 NMRK1 CCKBR SYN1 SNAP25 SYT1 MAP2 SLC7A11 NPY4R NPY4R2').split()


def data():
    with (READER.parent/'inputs.tsv').open() as f:
        line,=[r for r in csv.DictReader(f,delimiter='\t') if 'GSE156243' in r['input']]
    raw=Path(line['input'])
    assert hashlib.sha256(raw.read_bytes()).hexdigest()==line['sha256']
    with gzip.open(raw,'rt') as stream:
        header,*table=csv.reader(stream,delimiter='\t')
    assert header==['gene','cko1','cko2','cko3','cko4','cwt1','cwt2']
    names=[r[0] for r in table]
    return names,np.array([r[1:] for r in table],float)


def scaled(mat):
    good=mat.min(axis=1)>0
    z=np.log2(mat[good])
    size=np.median(2**(z-z.mean(1,keepdims=True)),axis=0)
    return mat/size


def measure(out):
    names,x=data()
    v=scaled(x)
    ko=np.array([True]*4+[False]*2)
    assert len(names)==len(set(names))
    kept=[]
    for i in range(len(ko)):
        mask=np.arange(len(ko))!=i
        vs=scaled(x[:,mask])
        kept.append(vs[:,ko[mask]].mean(1)/np.where(vs[:,~ko[mask]].mean(1)>0,vs[:,~ko[mask]].mean(1),np.nan))
    def ratio(a):
        return a[:,ko].mean(1)/np.where(a[:,~ko].mean(1)>0,a[:,~ko].mean(1),np.nan)
    output=[]
    rel=ratio(v)
    cpm=ratio(x/x.sum(0))
    wt=v[:,~ko].mean(1)
    j=names.index('NPY')
    for g in dict.fromkeys(PANEL):
        if names.count(g)!=1:
            continue
        i=names.index(g)
        tested=np.array([a[i] for a in kept])
        z=v[i]
        ref=[names.index(a)for a in ['SYN1','SNAP25','SYT1','MAP2']]
        transformed=z/np.exp(np.mean(np.log(v[ref]),axis=0))
        yn=ratio(transformed[None,:])[0]
        gm=2**(np.log2(z[ko]).mean()-np.log2(z[~ko]).mean()) if min(z)>0 else np.nan
        vals=[x[i,~ko].min(),x[i,~ko].max(),x[i,ko].min(),x[i,ko].max(),rel[i],gm,cpm[i],
              yn,tested.min(),tested.max(),z[ko].max()/z[~ko].min() if min(z[~ko])>0 else np.nan]
        output.append([g]+[n if np.isfinite(n) else 'NA' for n in vals])
    save(out/'early.tsv','gene wt_min wt_max ko_min ko_max ratio geometric cpm neuronal omit_min omit_max worst_individual_ratio',output)
    background=[]
    for factor in [1.5,2,4]:
        match=(wt>=wt[j]/factor)&(wt<=wt[j]*factor)
        for tag,eligible in [('mean',match),('both',match&(x[:,~ko].min(1)>=x[j,~ko].min()/factor))]:
            use=eligible&(np.arange(len(wt))!=j)
            n=int(use.sum())
            group=np.mean(v[use][:,ko],axis=1)
            lower=int((rel[use]<=rel[j]).sum())
            zero=int((group==0).sum())
            background.append([factor,tag,n,lower,zero])
    save(out/'early_reference.tsv','factor match other_genes as_low all_ko_zero',background)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    measure(parser.parse_args().output)
