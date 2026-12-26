"""Specificity and sensitivity of the IDH1 hypothesis in the public postnatal mosaic."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from fetch import get
from pv_transfer import save
import specificity

PINS = Path(__file__).with_name('idh1.sha256')
GENES = 'Idh1 Pgd Me1 Wwox'.split()


def verify(directory):
    index = json.loads((directory/'index.json').read_text())
    for line in PINS.read_text().splitlines():
        sha,name = line.split()
        if not (directory/name).exists():
            if name.endswith('.gz'):
                get(directory,name,'metaFields/'+name[:-3]+'.bin.gz')
            else:
                get(directory,name,'exprMatrix.bin',index[name[:-4]])
        assert hashlib.sha256((directory/name).read_bytes()).hexdigest()==sha


def screen(directory,out):
    verify(directory)
    holds = {}
    def record(label,weight,nlit,values):
        if nlit == 8:
            holds[label] = values
    old = specificity.TARGETS,specificity.PROBES
    try:
        specificity.TARGETS,specificity.PROBES = GENES,['Wwox']
        regional = [r for r in specificity.screen(directory,record) if r[1]=='Wwox']
    finally:
        specificity.TARGETS,specificity.PROBES = old
    save(out/'idh1_region.tsv','region target n weight litters Idh1_umi Pgd_umi Idh1_NT Pgd_NT Idh1_safe Pgd_safe relative_NT relative_safe Wwox_NT Wwox_safe',regional)
    assert len(holds)==841
    a = np.stack([holds.pop('Wwox'),*holds.values()]).sum(2)
    rows=[]
    joint=[]
    for j,metric in [(0,'cell'),(4,'count'),(7,'detection')]:
        with np.errstate(divide='ignore',invalid='ignore'):
            v = a[:,:,j:j+3]
            z = v[:,0:1,:]/v[:,1:,:]
            measures = [z[:,:,i] for i in range(3)] + [z[:,:,0]/z[:,:,i] for i in [1,2]]
        for k,r in enumerate(measures):
            up = k not in [1,2]
            ok = np.all(np.isfinite(r)&(r>0),axis=1)
            assert ok[0]
            is_extreme = (r>=r[0] if up else r<=r[0]).all(1)
            rows.append([metric,['Idh1','Pgd','Me1','Idh1/Pgd','Idh1/Me1'][k],*r[0],int(ok[1:].sum()),
                         int((ok&is_extreme)[1:].sum())])
        ok = np.all(np.isfinite(z)&(z>0),axis=(1,2))
        for n in [2,3]:
            sign = np.array([1,-1,-1])[:n]
            same = (sign*(z[:,:,:n]-1)>0).all((1,2))
            beyond = (sign*(z[:,:,:n]-z[0,:,:n])>=0).all((1,2))
            valid = np.all(np.isfinite(z[:,:,:n])&(z[:,:,:n]>0),axis=(1,2))
            for lab,mask in [('direction',same),('component_extremes',beyond)]:
                rows.append([metric,'+'.join(GENES[:n])+'_'+lab,'NA','NA',valid[1:].sum(),(valid&mask)[1:].sum()])
        # Diagnose the corner rule. Many perturbations may lack a more extreme neighbour.
        signed = z*np.array([1.,-1.,-1.])
        ok = np.all(np.isfinite(z)&(z>0),axis=(1,2))
        t = signed[ok].reshape(ok.sum(),6)
        frontier = sum(not (np.all(t>=r,axis=1)&np.any(t>r,axis=1)).any() for r in t)
        # Compare the same axes with one geometric contrast, one direction only.
        with np.errstate(divide='ignore',invalid='ignore'):
            contrast = z[...,0]/np.sqrt(z[...,1]*z[...,2])
        more = (contrast[1:]>=contrast[0]).all(1)&ok[1:]
        joint.append([metric,len(t),frontier,*contrast[0],more.sum(),(more&same[1:]).sum()])
    save(out/'idh1_joint.tsv','metric all_eligible nondominated_all balance_NT balance_safe others_ge_both also_same_sign',joint)
    save(out/'idh1_screen.tsv','metric endpoint fold_NT fold_safe eligible_other other_meeting_rule',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mosaic',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    screen(args.mosaic,args.out)
