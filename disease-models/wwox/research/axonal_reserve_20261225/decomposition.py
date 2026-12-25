"""Secondary specificity checks, comparing matched targets under the same transformations."""
import argparse
import csv
from pathlib import Path
import specificity


def audit(cache):
    import numpy as np
    chosen = []
    def inspect(name,weight,nlit,values):
        if 75 <= weight <= 125 and nlit==8:
            chosen.append((name,values))

    for row in specificity.screen(cache,inspect):
        pass
    assert len(chosen)==841
    chosen.sort(key=lambda t: t[0]!='Wwox')
    assert chosen[0][0]=='Wwox'
    values=np.stack([m for _,m in chosen])
    total=values.sum(2)
    assert np.allclose(total[:,:, -1],total[:,0:1,-1])
    assert np.allclose(total[0,:,-1],100)
    assert np.all(total[:,:,:3]>0)
    # Omit the same litter from each contrast, keeping previously matched strata.
    parts=np.concatenate((total[:,:,None,:],total[:,:,None,:]-values),axis=2)
    present=values[0,0,:,-1]>0
    assert present.sum()==8
    parts=parts[:,:,np.r_[True,present],:]
    extra=len(specificity.TARGETS)
    for scale,k in [('cell',0),('pooled',extra),('detection',extra+3)]:
        for index,j in [('Ckb/Nadk2',(0,1)),('Nadk/Nadk2',(2,1)),('Ckb/Nadk',(0,2)),
                        ('Ckb',(0,None)),('inverse_Nadk2',(None,1))]:
            i,d=j
            v=parts[:,:,:,k:k+3]
            top=v[:,:,:,i] if i is not None else np.ones(v.shape[:3])
            bottom=v[:,:,:,d] if d is not None else np.ones(v.shape[:3])
            assert (top[0]>0).all() and (bottom[0]>0).all()
            valid=((bottom>0)&(top>0)).all(axis=1)
            with np.errstate(divide='ignore',invalid='ignore'):
                ratios=top/bottom
                effects=ratios[:,0:1]/ratios[:,1:]
            extreme=(effects[1:]>=effects[0]).all(axis=1) & valid[1:]
            num=extreme.sum(0)
            den=valid[1:].sum(0)
            yield [scale,index,f'{effects[0,0,0]:.5f}',f'{effects[0,1,0]:.5f}',
                   num[0],den[0],num[1:].min(),num[1:].max(),den[1:].min(),den[1:].max(),
                   int(extreme.all(1).sum()),int(valid[1:].all(1).sum())]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs',type=Path)
    parser.add_argument('out',type=Path)
    args = parser.parse_args()
    with (args.out/'decomposition.tsv').open('w',newline='') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow('scale measure ratio_NT ratio_safe meet_both eligible omit_num_min omit_num_max omit_den_min omit_den_max always_meet always_estimable'.split())
        w.writerows(audit(args.inputs))
