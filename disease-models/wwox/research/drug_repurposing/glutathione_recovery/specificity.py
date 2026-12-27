"""Descriptive negative control, GSE158684. Pass the same input directory as nuclei.py."""
import csv, gzip, sys
from pathlib import Path
import numpy as np

def load(arm):
    prefix = Path(sys.argv[1]) / 'geo' / 'GSE158684' / f'GSE158684_{arm}_filtered_'
    with gzip.open(str(prefix)+'features.tsv.gz','rt') as f:
        names = [s.split('\t')[1] for s in f]
    with gzip.open(str(prefix)+'matrix.mtx.gz','rt') as f:
        m,n,_ = map(int,next(l for l in f if not l.startswith('%')).split())
        a = np.fromstring(f.read(),dtype=np.int32,sep=' ').reshape(-1,3)
    ix,c,v=a.T
    ix=ix-1
    c=c-1
    dep=np.bincount(c,weights=v,minlength=n)
    def hits(symbols):
        detected=np.zeros(n,int)
        for g in symbols.split():
            assert names.count(g)==1
            detected += np.bincount(c[ix==names.index(g)],minlength=n)>0
        return detected
    good=(dep>=500)&(hits('Slc17a7 Camk2a Satb2')>=2)&(hits('Gad1 Gad2 Slc32a1 Aqp4 Aldh1l1 Slc1a2 Olig2 Sox10')==0)
    keys=np.stack([np.floor(2*np.log2(np.maximum(1,dep)/500)),hits('Dcx Sox11')>0,*[hits(g)>0 for g in ['Calb1','Prox1','Wfs1','Grik4']]],1)
    groups={}
    for i in np.flatnonzero(good):
        groups.setdefault(tuple(keys[i]),[]).append(i)
    return names,groups,dep,ix,c,v

ctrl,ko = map(load,['ctrl','ko'])
assert ctrl[0]==ko[0]
common=sorted(set(ctrl[1])&set(ko[1]))
assert len(common)==63
def summarize(data):
    names,groups,dep,ix,c,v=data
    w=np.zeros(len(dep))
    for k in common:
        w[groups[k]]=min(len(ctrl[1][k]),len(ko[1][k]))/len(groups[k])
    assert abs(w.sum()-186)<1e-6
    umi=np.bincount(ix,weights=v*w[c],minlength=len(names))
    return umi*1e6/(dep @ w)
a,b=map(summarize,[ctrl,ko])
from collections import Counter
cnt=Counter(ctrl[0])
valid=np.array([cnt[g]==1 for g in ctrl[0]])
ratio=np.divide(b,a,out=np.full_like(b,np.inf),where=a>0)
rows=[]
for gene in ['Gss','Flad1','Gsr','Gpx1','G6pdx','Pgd','Gclc','Wwox']:
    i=ctrl[0].index(gene)
    for label,metric in [('balanced_mean',(a+b)/2),('control',a)]:
        peers=valid & (np.abs(metric/metric[i]-1)<=.2)
        peers[i]=False
        q=ratio[peers]
        rows.append([gene,round(ratio[i],4),label,len(q),int((q<=ratio[i]).sum()),round(np.mean(q<=ratio[i]),4),round(np.median(q),4)])
with open(Path(__file__).with_name('specificity.tsv'),'w') as f:
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow('gene ratio reference peers at_or_below fraction median'.split())
    writer.writerows(rows)
