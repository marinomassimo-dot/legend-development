"""Coelution is a diagnostic risk, not precursor proof. All 40 traces per polarity."""
from tools_vt import *
import numpy as np
from peaks import cor
from assign import sample
from statistics import median

def run(root,fly):
    templates=[('neg','Glu',731.5,'OxoPro'),('pos','Gln',750.5,'OxoPro'),
       ('neg','GSH',710.5,'gGC'),('pos','GSH',709.5,'gGC'),('pos','GSH',709.5,'CysGly'),
       ('pos','GSH',709.5,'GluAla'),('neg','GSH',710.5,'GluAla'),
       ('pos','Glu',731.5,'GluAlaGly'),('neg','Glu',731.5,'GluAlaGly'),
       ('pos','Gly',783.5,'Ser'),('neg','Gly',784.25,'Ser')]
    labels=sample(fly);results=[]
    for pol,x,c,y in templates:
        d=[]
        for p in sorted(root.glob(pol+'_*Exp.npz')):
            n=p.name[4:-4]
            with np.load(p)as z:
                t=z['times'];m=np.abs(t-c)<10
                a,b=(z['q'][1,list(z['keys']).index(tag),m]for tag in [x,y])
                if min((a>0).sum(),(b>0).sum())<3:continue
                d.append((t[m][b.argmax()]-t[m][a.argmax()],np.corrcoef(a,b)[0,1],np.trapezoid(a,t[m]),np.trapezoid(b,t[m]),labels[n]))
        between=within=None
        if len(d)>2:
            cells=[i[4]for i in d]
            u,v=[np.array([i[j]for i in d]) for j in (2,3)]
            def res(q):return [q[i]/median(q[[g==z for g in cells]]) for i,z in enumerate(cells)]
            between=cor(u,v);within=cor(res(u),res(v))
        med=lambda x:median(x)if len(x) else None
        results.append([pol,x,c,y,len(d),med([abs(r[0]) for r in d]),med([r[1] for r in d]),between,within])
    write('coelution','mode anchor time feature usable median_abs_gap_s median_scan_corr rho_area rho_within_group',results)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
