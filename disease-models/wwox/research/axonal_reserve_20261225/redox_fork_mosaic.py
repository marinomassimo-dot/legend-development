"""Re-use the matched public hippocampal mosaic for one post hoc redox contrast."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from fetch import get
import specificity
from pv_transfer import save

EXTRA = ['G6pdx','Pgd','Gpd1','Gpd2','Gsr','Pfkfb3']
PIN = Path(__file__).with_name('redox_fork.sha256')


def fetch(directory):
    index = json.loads((directory/'index.json').read_text())
    for name in EXTRA:
        get(directory, name+'.bin', 'exprMatrix.bin', index[name])


def compare(directory,out):
    pins = dict(pair.split()[::-1] for pair in PIN.read_text().splitlines())
    assert set(pins)=={g+'.bin' for g in EXTRA}
    for name,digest in pins.items():
        assert hashlib.sha256((directory/name).read_bytes()).hexdigest()==digest
    prior = specificity.TARGETS
    genes = ['Pgd','Ldha','G6pdx','Ldhb',*EXTRA[2:],*prior]
    profiles = {}

    def record(label,weight,nlit,values):
        if nlit==8:
            profiles[label]=values

    try:
        specificity.TARGETS = genes
        regional = [row for row in specificity.screen(directory,record) if row[1]=='Wwox']
        save(out/'redox_fork_region.tsv',
             'region guide assigned weight litters Pgd_umi Ldha_umi Pgd_NT Ldha_NT Pgd_safe Ldha_safe ratio_NT ratio_safe self_NT self_safe',
             regional)
    finally:
        specificity.TARGETS = prior
    assert len(profiles)==841
    a = np.stack([profiles.pop('Wwox'),*profiles.values()])
    assert np.allclose(a[0,:,:,-1].sum(1),100)
    mask = a[0,0,:,-1]>0
    assert mask.sum()==8
    full = a.sum(2,keepdims=True)
    data = np.concatenate([full,full-a[:,:,mask,:]],axis=2)
    for scale,k in [('cell',0),('pooled',len(genes)),('detection',len(genes)+3)]:
        for i,g in enumerate(genes[:8 if scale=='cell' else 3]):
            for ref in (['unit','Ldha','Ldhb'] if scale=='cell' and i not in (1,3)
                        else ['unit','Ldha'] if scale!='cell' and i!=1 else ['unit']):
                num = data[...,k+i]
                den = data[...,-1 if ref=='unit' else k+genes.index(ref)]
                with np.errstate(divide='ignore',invalid='ignore'):
                    x = num/den
                    f = x[:,0:1]/x[:,1:]
                z = f[1:,:,0]
                valid = np.all(np.isfinite(z)&(z>0),axis=1)
                ok = (f[0]>0)&np.isfinite(f[0])
                if not ok.all():
                    raise ValueError((scale,g,ref,'zero or missing'))
                low = (z<=f[0,:,0]).all(1)&valid
                high = (z>=f[0,:,0]).all(1)&valid
                yield [scale,g,ref,*x[0,:,0],*f[0,:,0],*f[0,:,1:].min(1),*f[0,:,1:].max(1),
                       int(low.sum()),int(high.sum()),int(valid.sum())]


if __name__=='__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('directory',type=Path)
    args.add_argument('out',type=Path)
    a = args.parse_args()
    fetch(a.directory)
    save(a.out/'redox_fork_mosaic.tsv',
         'scale gene denominator guide NT safe fold_NT fold_safe NT_min safe_min NT_max safe_max at_or_below_both at_or_above_both eligible',
         compare(a.directory,a.out))
