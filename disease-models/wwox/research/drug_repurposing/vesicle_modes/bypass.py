"""A small check on transmitter context for a putative alternate pump."""
from tools_vt import *
from nuclear_balance import gate
import numpy as np
from itertools import product
from collections import Counter
import carrier
def run(path,files):
    f=np.load(path);z,d,names,arm=[f[j]for j in ('z','d','names','arm')]
    names=list(names)
    genes='PDE3A PDE3B MT3 SLC30A3 ATP4A ATP4B ATP12A SLC9A7 ATP6V1A SYP GAD1 SLC17A7'.split()
    ids=[names.index(g) for g in genes];assert all(names.count(g)==1 for g in genes)
    rows=[];over=[]
    base=(arm[:,None]==np.arange(2)).astype(float)
    pick=[(['pool',0,'raw',*base.sum(0).astype(int),int(base.sum(0).min())],base/base.sum(0))]
    for b,w in [*pick,*gate(z,d,names,arm)]:
        for i,col in enumerate(w.T):
            j=col>0;h=z[ids][:,j];cpm=h/d[j]*1e6
            for g,r,m in zip(genes,h,cpm):
                rows.append([*b,i,g,j.sum(),r.sum(),(r>0).sum(),m@col[j]])
            for title,targets in [('PDE','0 1'),('alpha','4 6'),('pair','4 5'),('pair2','6 5'),('zinc','2 3'),('pumpZn','3 4 5'),('A_V','7 8')]:
                a=h[list(map(int,targets.split()))]>0
                t=a.any(0) if title in ('PDE','alpha')else a.all(0)
                over.append([*b,i,title,j.sum(),t.sum(),t@col[j]])
    write('bypass_counts','gate depth state control loss weight arm gene profiles UMI detected CPM',rows)
    write('bypass_joint','gate depth state control loss weight arm panel profiles detected fraction',over)
    bulk=[]
    for name,labs,g,tr,wt,loss in carrier.data(files):
        a=[i for i,k in enumerate(labs)if k.startswith(wt)]
        b=[i for i,k in enumerate(labs)if k.startswith(loss)]
        for gene in genes:
            vals=g.get(gene)
            for tag,s in [('control',a),('loss',b)]:
                bulk.append([name,gene,tag,len(s),int((vals[s]>0).sum())if vals is not None else None,np.median(vals[s]) if vals is not None else None])
    write('bypass_presence','model gene group n positive median_raw',bulk)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
