"""Compare stage definitions without requiring Olig1/Olig2/Sox10 co-detection."""
from pathlib import Path
import numpy as np
from pv_transfer import save
import astrostate,sys
genes='SLC22A15 SLC6A8 GAMT GATM GABRA2 GABRG2 SLC6A1 SLC6A11 SLC16A1 SLC16A7 GAD1 GAD2 SLC32A1 CKB CKMT1 GCLC GCLM GSS SLC1A1 PVALB'.split()
extra='PROX1 WFS1 GRIK4 DCX SOX11 CALB1 PDGFRA CSPG4 VCAN BCAS1 ENPP6 OPALIN CLDN11 MBP OLIG1 OLIG2 SOX10 PLP1 MOG MYRF MAG CNP GFAP FGFR3 HEPACAM SOX9'.split()
astrostate.PANEL=sorted(set(astrostate.PANEL+genes+extra))
r,paths,d,x,a=astrostate.read()
out=Path(sys.argv[1])
def hits(s):return sum((x[g]>0).astype(int) for g in s.split())
base=(d>=500)&(sum((hits(s)>=2).astype(int) for key,s in r.CLASSES.items() if key!='oligo')==0)
lin=hits('OLIG1 OLIG2 SOX10')>=2
prec=hits('PDGFRA CSPG4 VCAN')
imm=hits('BCAS1 ENPP6')
late=hits('MYRF OPALIN CLDN11')
myelin=hits('MOG MAG MBP PLP1 CNP')
rows=[]
for label,keep in [('lineage',lin),('precursor',(prec>=2)&(late<2)),('transition',(imm>=1)&(prec==0)&(late<2)),('late',(late>=2)&(prec==0)),('myelin',(myelin>=3)&(prec==0))]:
    for gate,sel in [('free',base&keep),('require_lineage',base&keep&lin)]:
        if gate=='require_lineage' and label=='lineage':continue
        z=a[sel]
        if len(set(z))!=2:continue
        for bins in [1,5,10]:
            k=np.searchsorted(np.quantile(d[sel],np.arange(1,bins)/bins),d[sel],side='right')
            n=np.bincount(k*2+z,minlength=bins*2).reshape(-1,2)
            w=n.min(1)[k]/n[k,z]
            if not np.any(w):continue
            for g in ['GATM','GAMT','SLC22A15','SLC6A8','SLC16A1']:
                u=x[g][sel]
                y=np.bincount(z,weights=w*u*1e6/d[sel])/np.bincount(z,weights=w)
                rows.append([label,gate,bins,g,*np.bincount(z),w.sum()/2,*np.bincount(z,weights=u*(w>0)),*y,y[1]/y[0] if y[0]>0 else 'NA'])
save(out/'cycle74_glia.tsv','stage gate bins gene ctrl_n loss_n weight ctrl_molecules loss_molecules ctrl_cpm loss_cpm ratio',rows)
