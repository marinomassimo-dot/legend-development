"""Audit tPA, supply, counter-regulation and input organisers across public pooled nuclear classes."""
from pathlib import Path
import numpy as np
from pv_transfer import save
import astrostate,sys
genes='PLAT PLG PLAU PLAUR SERPINI1 SERPINE1 SERPINF2 LRP1 HAPLN1 BCAN NPTX1 NPTX2 NPTXR GRIA1 GRIA4 KCNC1 KCNC2 FOS ARC EGR1 NPAS4 PVALB SLC7A11'.split()
extra='PROX1 WFS1 GRIK4 DCX SOX11 CALB1 PDGFRA CSPG4 OLIG1 OLIG2 SOX10 PLP1 MOG MYRF MAG CNP GFAP FGFR3 HEPACAM SOX9'.split()
astrostate.PANEL=sorted(set(astrostate.PANEL+genes+extra))
r,paths,d,x,a=astrostate.read()
out=Path(sys.argv[1])
def hits(s):return sum((x[g]>0).astype(int) for g in s.split())
rows=[]
keys=dict(r.CLASSES)
keys['oligo']='OLIG1 OLIG2 SOX10'
valid=d>=500
gates={k:hits(s)>=2 for k,s in keys.items()}
ng=sum(v.astype(int) for v in gates.values())
for g in genes:
    if g not in x:continue
    for name in ['all',*keys,'mixed','other']:
        take=valid&({'all':valid,'mixed':ng>1,'other':ng==0}.get(name,gates.get(name,valid)&(ng==1)))
        z=x[g][take]
        t=a[take]
        total=np.bincount(t,weights=z)
        pos=np.bincount(t,weights=z>0)
        cpm=total*1e6/np.bincount(t,weights=d[take])
        rows.append([name,g,*np.bincount(t),*total,*pos,*cpm,cpm[1]/cpm[0] if cpm[0] else 'NA'])
save(out/'cycle59_classes.tsv','population gene n_ctrl n_loss ctrl_umi loss_umi positive_ctrl positive_loss cpm_ctrl cpm_loss ratio',rows)
cross=[]
for name,markers in keys.items():
    use=gates[name]&(ng==1)&valid
    idx=np.where(use)[0]
    t=a[use]
    ident=np.stack([x[g][use]>0 for g in markers.split()],1)
    if name=='astro':states=[hits('VIM FABP7 HES5 SOX2')>=2,hits('KCNJ10 GJB6 SLC1A2 SLC4A4')>=2,hits('GFAP SERPINA3N VIM LCN2 C3')>0]
    if name=='exc':states=[hits(s)>0 for s in ['PROX1','WFS1','GRIK4','DCX SOX11','CALB1']]
    if name=='inh':states=[x['PVALB']>0]
    if name=='oligo':states=[hits('PDGFRA CSPG4')>=1,hits('MYRF MOG MAG CNP')>=2]
    for bins in [5,10,20]:
        level=np.searchsorted(np.quantile(d[use],np.arange(1,bins)/bins),d[use],side='right')
        for mode,design in [('depth',level[:,None]),('marker',np.c_[level,ident]),('state',np.c_[level,ident,np.stack(states,1)[use]])]:
            _,k=np.unique(design,axis=0,return_inverse=True)
            sizes=np.bincount(k*2+t,minlength=2*(max(k)+1)).reshape(-1,2)
            wt=sizes.min(1)[k]/sizes[k,t]
            if not wt.sum():continue
            for g in genes:
                if g not in x:continue
                z=x[g][idx]
                tot=np.bincount(t,weights=z*(wt>0))
                pos=np.bincount(t,weights=(z>0)*(wt>0))
                v=wt*z*1e6/d[use]
                b=np.bincount(t,weights=v)
                c=b/np.bincount(t,weights=wt)
                # Influence bounds with fixed design. Remove only the largest individual RNA contribution.
                tops=np.array([v[t==i].max() for i in [0,1]])
                lo=(b[1]-tops[1])/b[0] if b[0] else 'NA'
                hi=b[1]/(b[0]-tops[0]) if pos[0]>1 else 'NA'
                cross.append([name,mode,bins,g,wt.sum()/2,*tot,*pos,*c,c[1]/c[0] if c[0] else 'NA',lo,hi])
save(out/'cycle59_support.tsv','population mode bins gene weight ctrl_umi loss_umi ctrl_pos loss_pos ctrl_cpm loss_cpm ratio largest_ko_zero largest_ctrl_zero',cross)
