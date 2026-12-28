"""State-matched P17 nuclear and organoid channel contrasts."""
from pathlib import Path
import sys
import gzip
import numpy as np
import activity as act
from pv_transfer import save

GENES='KCNJ3 KCNJ6 KCNJ9 HCN1 HCN2 HCN3 HCN4 GABBR1 GABBR2 ADORA1 KCTD12 KCTD16 KCNQ2 KCNQ3'.split()
PAIRS=[('KCNJ6','HCN2'),('KCNJ3','HCN2'),('KCNJ6','HCN1'),
       ('KCNJ6','KCNJ3 KCNJ9'),('HCN2','HCN1 HCN3 HCN4'),
       ('KCNJ3 KCNJ6 KCNJ9','HCN1 HCN2 HCN3 HCN4'),
       ('KCTD12','KCTD16'),('GABBR1','GABBR2')]

def ratios(values):
    for a,b in PAIRS:
        if not all(g in values for g in (a+' '+b).split()):continue
        s=sum(values[k] for k in a.split())
        t=sum(values[k] for k in b.split())
        if min(t)>0 and min(s)>0:
            yield (a+'/'+b).replace(' ','+'),s/t

def run(out):
    act.GENES=sorted(set(act.GENES+GENES))
    d,x,arm,flags,multi,state=act.read()
    rows=[]
    for hits in [2,3]:
        for match in ['depth','state']:
            allix,allw,b=act.matched(d,arm,flags,multi,state,'all',hits,match)
            for tag in ['all','prox','other']:
                if tag!='all' and match=='depth': continue
                q=(state[allix,2]==(tag=='prox')) if tag!='all' else np.ones(len(allix),bool)
                ix,w=allix[q],allw[q]
                y={}
                prefix=[hits,match,tag,*np.bincount(arm[ix]),round(w.sum()/2)]
                for g in GENES:
                    val=x[g][ix]
                    z=val*1e6/d[ix]
                    def avg(a):
                        return np.array([np.average(a[arm[ix]==j],weights=w[arm[ix]==j]) for j in (0,1)])
                    y[g]=avg(z)
                    counts=[int(val[arm[ix]==j].sum()) for j in (0,1)]
                    rows.append(prefix+[g,*counts,*avg(val>0),*y[g],y[g][1]/y[g][0] if y[g][0] else 'NA'])
                for g,V in ratios(y):
                    rows.append(prefix+[g,*['NA']*4,*V,V[1]/V[0]])
    save(out/'balance.tsv','hits match stratum ctrl ko weight metric ctrl_umi ko_umi ctrl_det ko_det ctrl_mean ko_mean fold',rows)
    human={}
    with gzip.open(next(Path('files/geo/GSE156243').glob('*Salmon*gz')),'rt') as f:
        assert next(f).split()=='gene cko1 cko2 cko3 cko4 cwt1 cwt2'.split()
        for line in f:
            g,*v=line.split()
            if g in GENES:human[g]=np.array(v,float)
    rows=[]
    for label,v in ratios(human):
        idx=np.arange(len(v))
        def fold(i):
            return 2**(np.mean(np.log2(v[(idx<4)&(idx!=i)]))-np.mean(np.log2(v[(idx>=4)&(idx!=i)])))
        om=[fold(i) for i in idx]
        rows.append([label,fold(-1),min(om),max(om),sum(v[i]>v[j] for i in range(4) for j in (4,5))])
    save(out/'balance_human.tsv','metric fold low high higher_of_8',rows)

if __name__=='__main__':
    run(Path(sys.argv[1]))
