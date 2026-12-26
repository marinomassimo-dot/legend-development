"""Post hoc regional LDH contrast. Reuse the exact hippocampal mosaic comparison."""
from pathlib import Path
import argparse
import numpy as np
from pv_transfer import save
import specificity


def compare(cache):
    # First three columns are the ones for which screen also emits raw and detection totals.
    previous=specificity.TARGETS
    profiles={}
    def receive(label,weight,nlit,values):
        if nlit==8:
            profiles[label]=values
    try:
        specificity.TARGETS=['Ldhb','Ldha','Slc16a7',*previous]
        for row in specificity.screen(cache,receive):
            pass
    finally:
        specificity.TARGETS=previous
    assert len(profiles)==841
    a=np.stack([profiles.pop('Wwox'),*profiles.values()])
    assert np.allclose(a[0,:,:,-1].sum(1),100)
    total=a.sum(2,keepdims=True)
    mask=a[0,0,:,-1]>0
    assert mask.sum()==8
    v=np.concatenate([total,total-a[:,:,mask,:]],axis=2)
    for scale,k in [('cell',0),('pooled',len(previous)+3),('detection',len(previous)+6)]:
        def ratio(vals):
            assert (vals[0]>0).all()
            return vals[:,0:1]/vals[:,1:]
        with np.errstate(divide='ignore',invalid='ignore'):
            ldh=ratio(v[:,:,:,k]/v[:,:,:,k+1])
            entry=ratio(v[:,:,:,k+2]/v[:,:,:,-1])
        for term,y in [('Ldhb/Ldha',ldh),('Slc16a7',entry)]:
            z=y[1:,:,0]
            valid=np.all(np.isfinite(z)&(z>0),axis=1)
            lower=(z<=y[0,:,0]).all(1)&valid
            higher=(z>=y[0,:,0]).all(1)&valid
            yield [scale,term,*y[0,:,0],*y[0,:,1:].min(1),*y[0,:,1:].max(1),
                   int(lower.sum()),int(higher.sum()),int(valid.sum())]


if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('inputs',type=Path)
    args.add_argument('out',type=Path)
    a=args.parse_args()
    save(a.out/'shuttle_region.tsv','scale term NT safe NT_min safe_min NT_max safe_max at_or_below_both at_or_above_both eligible',compare(a.inputs))
