"""Public cross-model tests of candidate NAD use and resupply. RNA cannot assign flux."""
import argparse
import csv
from pathlib import Path
import tempfile
import numpy as np
import converge, idh1, idh1_screen, redox_fork
from pv_transfer import save

GENES='Wwox Nampt Nmnat1 Nmnat2 Nmnat3 Sarm1 Cd38 Parp1 Nadk Nadk2 Sirt3 Slc25a51 Hk1 Pfkfb3 Pgd Rpia Gclm Gclc Gss Gsr Slc7a11'.split()
TARGETS='Sarm1 Cd38 Parp1 Nadk Nadk2 Nmnat2 Gclm Gsr'.split()

def ratio(x,y):
    return x/y if y>0 else np.nan

def screen(cache,out):
    old=converge.GENES,idh1.GENES,idh1_screen.PINS,redox_fork.PANEL
    rows=[]
    def record(model,gate,ref,component,base,weight,n,ab,den,loo):
        a,b=ab
        c,d=den
        rows.append([model,gate,ref,component,base,weight,n,a,b,c,d,ratio(a,b),ratio(c,d),ratio(a*d,b*c),*loo])
    try:
        converge.GENES=idh1.GENES=GENES
        idh1_screen.PINS=Path(__file__).with_suffix('.sha256')
        for cls,gate,d,x,a,w in converge.p17():
            values={g:np.bincount(a,weights=w*x[g]*1e6/d)/np.bincount(a,weights=w) for g in GENES}
            for g in TARGETS:
                for base in ['Nampt','Nadk','Nmnat2']:
                    if g!=base:
                        record('P17-'+cls,gate,'control',g,base,round(w.sum()/2),int(x[g][(w>0)&(a==1)].sum()),values[g][::-1],values[base][::-1],['NA']*3)
        a,m,d,x=idh1.extract(cache)
        for extra in [None,'guideUMIs','num_genes']:
            _,_,w=idh1.weights(a,m,d,5,extra)
            def means(v):
                return np.stack([np.average(x[a==j]*1e6/d[a==j,None],axis=0,weights=v[a==j]) for j in range(3)])
            mu=means(w)
            omissions=np.stack([means(w*(m['lit']!=k)) for k in np.unique(m['lit'][w>0])])
            for g in TARGETS:
                j=GENES.index(g)
                for base in ['Nampt','Nadk','Nmnat2']:
                    if g==base:continue
                    k=GENES.index(base)
                    for idx in [1,2]:
                        u=omissions
                        with np.errstate(divide='ignore',invalid='ignore'):
                            lo=u[:,0,j]*u[:,idx,k]/(u[:,idx,j]*u[:,0,k])
                        valid=lo[np.isfinite(lo)]
                        record('mosaic',extra or 'depth',['','NT','safe'][idx],g,base,round(w.sum()/3),int(x[(w>0)&(a==0),j].sum()),mu[[0,idx],j],mu[[0,idx],k],[len(valid),min(valid,default='NA'),max(valid,default='NA')])
        redox_fork.PANEL=[g.upper() for g in GENES]
        with tempfile.TemporaryDirectory() as work:
            folder=Path(work)
            redox_fork.line(folder)
            with (folder/'redox_fork_line.tsv').open() as f:
                vals={r['gene']:[float(r[x]) for x in ('KO1','KO2','KO3','KO4','WT1','WT2')] for r in csv.DictReader(f,delimiter='\t') if r['denominator']=='CPM'}
        def gm(y):
            return np.array([np.prod(v)**(1/len(v)) for v in [y[:4],y[4:]]])
        for g in TARGETS:
            for base in ['Nampt','Nadk','Nmnat2']:
                if g==base:continue
                v,z=[np.array(vals[h.upper()]) for h in (g,base)]
                omit=[]
                if min(*v,*z)>0:
                    y=np.log(v/z)
                    omit=[np.exp(y[:4][np.arange(4)!=k].mean()-y[4:][np.arange(4,6)!=k].mean()) for k in range(6)]
                record('organoid','bulk','WT',g,base,'NA','NA',gm(v),gm(z),[len(omit),min(omit,default='NA'),max(omit,default='NA')])
    finally:
        converge.GENES,idh1.GENES,idh1_screen.PINS,redox_fork.PANEL=old
    save(out/'debt.tsv','model gate ref gene denominator weight loss_gene_UMI loss_gene ref_gene loss_base ref_base gene_fold base_fold ratio_fold valid_omissions low high',
         [['NA' if isinstance(v,float) and not np.isfinite(v) else v for v in r] for r in rows])

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['cache','out']:p.add_argument(key,type=Path)
    a=p.parse_args()
    screen(a.cache,a.out)
