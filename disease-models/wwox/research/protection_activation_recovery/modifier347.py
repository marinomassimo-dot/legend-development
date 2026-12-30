"""Public UCSC mosaic. Inputs as in 248 and the features listed in modifier347.sha256."""
from pathlib import Path
import numpy as np
import csv
import hashlib
import json
import sys
import statecell
from balance227 import support


def load(cache):
    def features(root):
        result=[]
        for stem in ('oxidant248','modifier347'):
            for line in Path(__file__).with_name(stem+'.sha256').read_text().splitlines():
                h,name=line.split()
                path=root/name
                if name.endswith('.bin'):
                    result.append(name[:-4])
                    if not path.exists():
                        idx=json.loads((root/'index.json').read_text())
                        statecell.get(root,name,'exprMatrix.bin',idx[name[:-4]])
                assert hashlib.sha256(path.read_bytes()).hexdigest()==h,name
        return result
    old=statecell.inputs
    try:
        statecell.inputs=features
        return statecell.load_arms(cache)
    finally:
        statecell.inputs=old


def summarize(cache,out):
    genes,labels,arm,depth,raw,animal,litter,cat,ctx,hip,exc,inh,pv,th,nn=load(cache)
    pop={'PV':ctx&pv,'otherI':ctx&inh&~pv,'E':ctx&exc,'non_neuron':ctx&nn}
    with (out/'modifier347.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('class matching gene reference animals litters tagged_n detected umis tagged_cpm ref_cpm ratio omit_min omit_max valid_omissions'.split())
        for label,flag in pop.items():
            settings=[('d5',5,cat),('d1',1,cat),('d10',10,cat)]
            if label=='PV':
                finer=cat.copy()
                finer[:,3]=cat[:,2]
                settings.append(('group5',5,finer))
            for method,bins,hierarchy in settings:
                sets=support(flag,hierarchy,arm,depth,bins)
                members=np.concatenate([q[0] for q in sets])
                ls=np.unique(litter[members])
                m=len(set(animal[members]))
                d=np.column_stack([raw,depth])
                rows=np.zeros((len(ls),3,d.shape[1]))
                for z in sets:
                    assert len(set(animal[np.concatenate(z)]))==1
                    h=np.searchsorted(ls,litter[z[0][0]])
                    rows[h]+=min(map(len,z))*np.array([d[q].mean(0) for q in z])
                detail=raw[members]
                full=rows.sum(0)
                all_counts=np.concatenate([full[None],full[None]-rows])
                means=all_counts[:,:,:-1]/all_counts[:,:,[-1]]*1e6
                for j,ref in enumerate(('N','S'),1):
                    for i,g in enumerate(genes):
                        a,b=means[:,0,i],means[:,j,i]
                        ratios=np.divide(a,b,out=np.full_like(a,np.nan),where=b>0)
                        omit=ratios[1:][np.isfinite(ratios[1:])]
                        vals=[a[0],b[0],ratios[0],min(omit,default=np.nan),max(omit,default=np.nan)]
                        write([label,method,g,ref,m,len(ls),len(members),int(sum(detail[:,i]>0)),int(sum(detail[:,i])),
                               *[round(float(x),6) if np.isfinite(x) else 'NA' for x in vals],len(omit)])


if __name__=='__main__':
    summarize(*map(Path,sys.argv[1:]))
