"""Specificity and developmental challenge to an exploratory mouse Rpia signal."""
from pathlib import Path
import numpy as np
import hashlib,csv,tempfile,argparse
import specificity,nrfwindow_check
from pv_transfer import save


def analyse(cache,age,out):
    old=specificity.TARGETS,specificity.PROBES
    genes=['Rpia','Pgd','Tkt','Wwox','Rpe','Taldo1','Gpi1']
    pins=dict(s.split()[::-1] for s in Path(__file__).with_name('carbon_return.sha256').read_text().splitlines())
    for g in genes:
        assert hashlib.sha256((cache/(g+'.bin')).read_bytes()).hexdigest()==pins[g+'.bin']
    groups={}
    def see(label,n,count,t):
        if count==8:groups[label]=t
    try:
        specificity.TARGETS=genes
        specificity.PROBES=['Wwox']
        regional=[r for r in specificity.screen(cache,see) if r[1]=='Wwox']
    finally:
        specificity.TARGETS,specificity.PROBES=old
    save(out/'pentose_regions.tsv','region target n weight litters Rpia_umi Pgd_umi Rpia_NT Pgd_NT Rpia_safe Pgd_safe relative_NT relative_safe Wwox_NT Wwox_safe',regional)
    assert len(groups)==841
    a=np.stack([groups.pop('Wwox'),*groups.values()])
    rows=[]
    for metric,offset in [('norm',0),('UMI',7),('detection',10)]:
        for i in range(3):
            y=a[:,:,:,offset+i]
            x=a[:,:,:,-1]
            f=y.sum(2)/x.sum(2)
            v=f[:,0,None]/f[:,1:]
            omit=(y[0].sum(1)[:,None]-y[0])/(x[0].sum(1)[:,None]-x[0])
            r=omit[0]/omit[1:]
            supported=x[0].min(0)>0
            assert supported.sum()==8
            per=y[0][:,supported]/x[0][:,supported]
            below=(per[0]<per[1:]).all(0)
            rows.append([genes[i],metric,*v[0],len(v)-1,int((v[1:]<=v[0]).all(1).sum()),int(below.sum()),
                         *r.min(1),*r.max(1)])
    save(out/'pentose_specificity.tsv','target metric NT safe other_targets as_low_both litters_lower_than_both min_NT min_safe max_NT max_safe',rows)
    old=nrfwindow_check.PANEL
    try:
        nrfwindow_check.PANEL=['RPIA','TKT','RPE','TALDO1','GPI','PGD','G6PD','SLC2A1','PRPS1','PRPS2']
        with tempfile.TemporaryDirectory() as tmp:
            nrfwindow_check.main(age,Path(tmp))
            (out/'pentose_age.tsv').write_bytes((Path(tmp)/'nrfwindow_check.tsv').read_bytes())
    finally:nrfwindow_check.PANEL=old


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['cache','age','out']:p.add_argument(key,type=Path)
    a=p.parse_args()
    analyse(a.cache,a.age,a.out)
