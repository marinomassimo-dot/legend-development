"""Audit whether post-challenge timing alone can separate Nptx2 from immediate early transcripts."""
from pathlib import Path
import numpy as np
from pv_transfer import save
import transition
import sys,hashlib
p1,p2,out=map(Path,sys.argv[1:4])
for s in Path(__file__).with_name('transition.sha256').read_text().splitlines():
    sha,name=s.split()
    root=p1 if name.startswith('GSE215425') else p2
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==sha
transition.PANEL='Nptx1 Nptx2 Nptxr Arc Egr1 Fos Npas4 Gria1 Gria4 Kcnc1 Kcnc2 Pvalb Plat Lrp1 Serpini1 Hapln1 Bcan Slc7a11 Atp1a2 Slc1a2 Wwox Sirt3 Nampt Nmnat2 Sarm1 Slc6a8 Ckb Mpc1 Pgk1 Per2 Dbp Homer1 Syn1 Snap25 Syt1 Map2'.split()
ids={}
list(transition.read(p1,'GSE215425',ids))
rows=[]
for series in ['GSE241219','GSE319769']:
    for time,y,loss,lookup,sex in transition.read(p2,series,ids):
        l=np.log2(y[y.min(1)>0])
        offset=np.log2(np.median(2**(l-l.mean(1,keepdims=True)),axis=0))
        v={g:np.log2(y[i])-offset for g,i in lookup.items() if y[i].min()>0}
        for ref in ['Fos Arc Egr1','Syn1 Snap25 Syt1 Map2']:
            v['Nptx2_over_'+ref.replace(' ','_')]=v['Nptx2']-np.mean([v[g] for g in ref.split()],axis=0)
        for g,x in v.items():
            a=x[~loss]
            b=x[loss]
            omitted=[b.mean()-np.delete(a,i).mean() for i in range(len(a))]+[np.delete(b,i).mean()-a.mean() for i in range(len(b))]
            rows.append([series,time,g,len(a),len(b),2**(b.mean()-a.mean()),2**min(omitted),2**max(omitted)])
save(out/'cycle60_seizures.tsv','series time gene n_baseline n_challenge ratio omit_min omit_max',rows)
