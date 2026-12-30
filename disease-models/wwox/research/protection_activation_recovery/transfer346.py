"""Public cross-preparation analysis. Use cycle 180 inputs from project root, python3 transfer346.py OUT."""
import sys
import csv
from pathlib import Path
import numpy as np
from cortical344 import panels
import bulk180 as bulk


def contrast(y,w,positive,neurons):
    delta=w@y
    return np.stack([delta,delta-np.median(w@positive,axis=-1)[...,None],
                     delta-(w@neurons).mean(-1)[...,None]],axis=-1)


def sources(genes):
    # Use sex-specific weights only for P47T. Unmapped or ambiguous symbols remain NA.
    for study,scope,t,ctrl,mat in bulk.readtissue(genes):
        w=(~ctrl)/(~ctrl).sum()-ctrl/ctrl.sum()
        yield study,scope,t,mat,w,np.zeros(len(w),int)
    names,data=bulk.counts()
    for rg in bulk.REGIONS:
        keep=np.array([s.startswith(rg+"_") for s in names])
        _,m,w,z=bulk.labels(np.array(names)[keep])
        t={g:data[g][keep] if g in data else np.zeros(sum(keep)) for g in genes}
        yield rg,'counts',t,np.stack(list(data.values()))[:,keep],w[z],m


def main(out):
    groups=panels()
    groups['contact']='Nptx1 Nptxr Gria4 Nptn Chst15 Chst3'.split()
    ids=[(k,g.upper()) for k,h in groups.items() for g in h]
    genes=[g for k,g in ids]
    target=sorted(set(genes+bulk.NEURON))
    with (out/'transfer346.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('study scope panel gene n_ref n_mut positive_genes omissions raw raw_lo raw_hi median median_lo median_hi neuronal neuronal_lo neuronal_hi'.split())
        for study,scope,t,mat,w,sex in sources(target):
            valid=mat.min(1)>0
            positive=np.log2(mat[valid]).T
            joined=np.stack([t[g] for g in genes],axis=1)
            y=np.full_like(joined,np.nan)
            ok=joined.min(0)>0
            y[:,ok]=np.log2(joined[:,ok])
            ref=np.log2(np.stack([t[g] for g in bulk.NEURON],axis=1))
            assert np.isfinite(ref).all()
            omit=[]
            for j in range(len(w)):
                b=w.copy()
                mask=(sex==sex[j]) & (np.sign(w)==np.sign(w[j]))
                if mask.sum()==1:
                    continue
                b[mask]*=mask.sum()/(mask.sum()-1)
                b[j]=0
                assert abs(b.sum())<1.e-10
                omit.append(b)
            c=2**contrast(y,np.stack([w]+omit),positive,ref)
            for i,(tag,g) in enumerate(ids):
                header=[study,scope,tag,g,sum(w<0),sum(w>0),int(valid.sum()),len(omit)]
                vals=np.column_stack([c[0,i],c[1:,i].min(0),c[1:,i].max(0)]).ravel()
                write([*header,*[round(float(x),6) if np.isfinite(x) else 'NA' for x in vals]])


if __name__=='__main__':
    main(Path(sys.argv[1]))
