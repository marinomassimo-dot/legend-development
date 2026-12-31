"""Audit conditional depletion and observable response as distinct questions."""
from tools_vt import *
import numpy as np
def run(source='tian_benchmark',out='calibration_targets'):
    x=list(tsv(source+'.tsv'))
    assert len(x)==181
    rows=[]
    for group in ('all','full','near','stronger','single_both','selected'):
        def accept(r):
            n=int(r['arm1'])+int(r['arm2'])
            hit=r['target_pool']!='NA'
            if group=='all':return True
            if group=='full':return int(r['regions'])==4
            if group=='selected':return r['target'] in ['ATP6AP2','DMXL1','GSR','DNAJC6','SYNJ1','PSAP']
            if group=='near':return r['target_umi_ref']!='NA'and 50<=int(r['target_umi_ref'])<=202 and 46<=n<=186 and int(r['regions'])==4
            return hit and float(r['target_zpool'])<0 and float(r['target_pool'])<.05 and (group=='stronger' or (float(r['target_both'])<.05 and float(r['target_z1'])<0 and float(r['target_z2'])<0))
        v=[r for r in x if accept(r)]
        ok=[r for r in v if r['target_pool']!='NA']
        target=sum(float(r['target_pool'])<.05 and float(r['target_zpool'])<0 for r in ok)
        joint=sum(float(r['target_both'])<.05 and float(r['target_z1'])<0 and float(r['target_z2'])<0 for r in ok)
        binary=lambda r:[int(r[t])>0 for t in ('n_both','n_pool')]
        red=np.array([binary(r)for r in v])
        tails=np.array([[float(r[j])for j in ('other_tail_both','other_tail_pool')]for r in v])
        rows.append([group,len(v),len(ok),target,joint,*red.sum(0),red.any(1).sum(),red.all(1).sum(),(~red.any(1)).sum(),(tails.min(1)<=.045).sum(),(tails.min(1)<=.055).sum()])
    write(out,'group n detectable nominal_depleted both_depleted hit_both hit_pool hit_either hit_all neither cutoff045 cutoff055',rows)
if __name__=='__main__':run()
