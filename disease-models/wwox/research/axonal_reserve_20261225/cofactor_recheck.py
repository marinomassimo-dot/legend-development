"""Empirical specificity in the same Wwox mosaic and targeted organoid contrasts."""
from pathlib import Path
import numpy as np
import csv,gzip,hashlib,argparse
from pv_transfer import save
from downstream import READER
from gclreserve import contrasts
import specificity


def context(cache,out):
    old=specificity.TARGETS,specificity.PROBES
    groups=[]
    genes='Tpk1 Slc25a19 Tkt Wwox Pgd'.split()
    pins=dict(s.split()[::-1] for s in Path(__file__).with_name('cofactor.sha256').read_text().splitlines())
    for g in genes:
        assert hashlib.sha256((cache/(g+'.bin')).read_bytes()).hexdigest()==pins[g+'.bin']
    def see(label,n,count,t):
        if count<6:return
        # First 5 columns are normalized transcript amounts. Last 3 detections are Tpk1, Slc25a19, Tkt.
        for endpoint,x in [('Tpk1',t[:,:,0]),('Slc25a19',t[:,:,1]),('Tkt',t[:,:,2]),('Pgd',t[:,:,4]),
                           ('Tpk1_detection',t[:,:,-4]),('Slc25a19_detection',t[:,:,-3]),('Tkt_detection',t[:,:,-2])]:
            for den,y in [('support',t[:,:,-1]),('Slc25a19',t[:,:,1])]:
                if den=='Slc25a19' and ('detection' in endpoint or endpoint=='Slc25a19'):continue
                sums=x.sum(1)
                if min(sums[1:])<=0 or min(y.sum(1))<=0:continue
                norm=sums/y.sum(1)
                f=norm[0]/norm[1:]
                groups.append([endpoint,den,label,n,count,*f])
    try:
        specificity.TARGETS=genes
        specificity.PROBES=['Wwox']
        for _ in specificity.screen(cache,see):pass
    finally:
        specificity.TARGETS,specificity.PROBES=old
    table=[]
    for target,den in dict.fromkeys((s[0],s[1]) for s in groups):
        chunk=[s for s in groups if s[:2]==[target,den]]
        w,=[s for s in chunk if s[2]=='Wwox']
        rest=np.array([s[-2:] for s in chunk if s[2]!='Wwox'])
        table.append([target,den,*w[3:],len(rest),int(np.sum((rest<=w[-2:]).all(1))),
                      int(np.sum((rest>=w[-2:]).all(1))),int(np.sum((rest==0).all(1)))])
    save(out/'cofactor_specificity.tsv','gene denominator weight litters NT safe other_targets both_as_low both_as_high other_zeros',table)


def human(out):
    with READER.with_name('inputs.tsv').open()as f:
        record,=[x for x in csv.DictReader(f,delimiter='\t') if 'Salmon' in x['input']]
    path=Path(record['input'])
    assert hashlib.sha256(path.read_bytes()).hexdigest()==record['sha256']
    with gzip.open(path,'rt')as f:
        rd=csv.reader(f,delimiter='\t')
        assert next(rd)[1:]==['cko1','cko2','cko3','cko4','cwt1','cwt2']
        x={s[0]:np.array(s[1:],float) for s in rd}
    x['CPM']=sum(x.values())/1e6
    x['syn']=np.exp(np.mean([np.log(x[k]) for k in 'SYN1 SNAP25 SYT1 MAP2'.split()],axis=0))
    rows=[]
    for g in 'TPK1 SLC19A2 SLC19A3 SLC25A19 TKT TALDO1 RPIA RPE PGD BCKDHA OGDH SLC5A6'.split():
        for h in 'CPM syn PGD OGDH SLC25A19'.split():
            if g in x and g!=h and min(x[g])>0:
                rows.append([g,h,*contrasts(x[g]/x[h],np.arange(6)>=4)])
    save(out/'cofactor_human.tsv','target reference fold omit_min omit_max pairwise_lower',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['cache','out']:p.add_argument(key,type=Path)
    a=p.parse_args()
    human(a.out)
    context(a.cache,a.out)
