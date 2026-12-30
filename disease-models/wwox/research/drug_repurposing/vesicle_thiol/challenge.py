"""MTBLS12344 background switch. Group support and rank agreement. No enzyme labels."""
from tools_vt import *
import numpy as np
from assign import sample,groups,supplement
from peaks import cor
from ion_effects import test

def run(d,z):
    meta=sample(d)
    terms=load('substrate_peak_areas.tsv','mode ion peak assay')
    keys=sorted({k[3] for k in terms if 'Exp'in k[3]})
    assert len(keys)==40
    labels=[meta[n] for n in keys]
    paper=[];rows=[];joint=[]
    for sh in [5,8]:
        for r in supplement(z,sh):
            if (sh,r['A']) not in [(5,'467'),(5,'1711'),(8,'214'),(8,'1616'),(8,'441')]:continue
            paper.append([sh-1,r['A'],r['B'],r['C'],r.get('F','absent'),r['S'],r['R']])
    for m in ['neg','pos']:
        def get(j):return np.array([float(terms[m,j,'1',k]['area']) for k in keys])
        refs={t:get(t) for t in ['GSH','MetO','Met','Gly','Gln']}
        refs['MetO_Met']=refs['MetO']/refs['Met']
        terms2=load('../vesicle_reacidification/peak_areas.tsv','mode ion peak assay')
        for s in ['ATP','ADP']:
            refs[s]=np.array([float(terms2[m,s+'_1','1',k]['area']) for k in keys])
        refs['ATP_ADP']=refs['ATP']/refs['ADP']
        for route in ['KD','gain']:
            for bg in ['LacZ','AB42']:
                a,b=groups(labels,route,bg)
                for tag,v in refs.items():
                    r=test(v,a,b)
                    rows.append([m,route,bg,tag,*r])
                    if tag=='GSH':continue
                    p=refs['GSH']
                    residual=lambda q:np.r_[np.log(q[a])-np.log(q[a]).mean(),np.log(q[b])-np.log(q[b]).mean()]
                    joint.append([m,route,bg,tag,cor(p[a],v[a]),cor(p[b],v[b]),cor(p[np.r_[a,b]],v[np.r_[a,b]]),cor(residual(p),residual(v))])
    write('head_cross','mode perturbation background tag control_rho perturbed_rho pooled_rho log_centered_rho',joint)
    write('head_signals','mode perturbation background tag fold omit_min omit_max allocations as_extreme median',rows)
    write('assigned_check','supplement peak mz rt standard log2_LacZ log2_AB42',paper)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
