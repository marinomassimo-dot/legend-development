"""Common support, joint detection and mixture stress tests for the NAD and glutathione hypotheses."""
from pathlib import Path
import argparse
import numpy as np
from pv_transfer import save
import astrostate, idh1, idh1_screen

GENES='Rpia Prps1 Prps2 Nampt Nmrk1 Nmnat2 Gclm Gclc Gss Gsr Pgd Nadk Nadk2 Nnt Idh2 Slc7a11 Slc1a2'.split()
PAIRS=[('Rpia','Gclm'),('Rpia','Gclc'),('Gclm','Gclc'),('Rpia','Prps1'),
       ('Nampt','Gclm'),('Prps1','Gclm'),('Nadk2','Nnt'),('Nadk2','Idh2')]
def div(a,b):
    return float(a/b) if b else 'NA'

def p17():
    current=astrostate.PANEL
    try:
        astrostate.PANEL=sorted(set(current+[g.upper() for g in GENES]+['DCX','SOX11','CALB1','PROX1','WFS1','GRIK4']))
        r,_,d,x,arm=astrostate.read()
    finally:
        astrostate.PANEL=current
    def bits(s):
        return np.stack([x[g]>0 for g in s.split()],axis=1)
    groups={key:bits(mark) for key,mark in r.CLASSES.items()}
    co=sum(v.sum(1)>=2 for v in groups.values())
    for name in ['exc','inh','astro']:
        flags=groups[name]
        for mode in ['marker','state','strict']:
            if name=='inh' and mode=='state': continue
            mask=(co==1)&(d>=500)&(flags.sum(1)>=(3 if mode=='strict' else 2))
            if mode=='state' and name=='astro':
                _,idx,y,w=next(z for z in astrostate.designs(r,d,x,arm) if z[0]=='state')
            else:
                idx=np.flatnonzero(mask)
                y=arm[idx]
                keys=[np.searchsorted(np.quantile(d[idx],np.arange(1,11)/10),d[idx],side='right'),*flags[idx].T]
                if mode=='state':
                    keys.extend([bits('DCX SOX11')[idx].any(1),*bits('CALB1 PROX1 WFS1 GRIK4')[idx].T])
                k=np.unique(np.column_stack(keys),axis=0,return_inverse=True)[1].ravel()
                sizes=np.bincount(k*2+y,minlength=2*(k.max()+1)).reshape(-1,2)
                w=sizes.min(1)[k]/sizes[k,y]
            vals={g:x[g.upper()][idx] for g in GENES if g.upper() in x}
            yield name,mode,d[idx],vals,y,w

def mosaic(cache):
    old=idh1.GENES,idh1_screen.PINS
    try:
        idh1.GENES=GENES
        idh1_screen.PINS=Path(__file__).with_suffix('.sha256')
        a,m,d,x=idh1.extract(cache)
    finally:
        idh1.GENES,idh1_screen.PINS=old
    for extra in [None,'guideUMIs','num_genes']:
        _,_,w=idh1.weights(a,m,d,5,extra)
        # 0 control NT, 1 guide, 2 safe.
        yield 'guide',extra or 'depth',d,dict(zip(GENES,x.T)),np.array([1,0,2])[a],w

def run(cache,out):
    means,overlap,shifts,mixtures=[],[],[],[]
    pm={}
    for name,mode,d,x,a,w in [*p17(),*mosaic(cache)]:
        W=np.bincount(a,weights=w)
        assert np.allclose(W,W[0]) and W[0]>0
        mean=lambda v:np.bincount(a,weights=w*v)/W
        total=lambda v:np.bincount(a,weights=v*(w>0)).astype(int)
        f={g:mean(v*1e6/d) for g,v in x.items()}
        pm[name,mode]=f
        for g,v in x.items():
            n=total(v)
            for i,mu in enumerate(f[g]):
                means.append([name,mode,i,g,int(round(W[i])),total(np.ones(len(a)))[i],n[i],mu,mean(v>0)[i]])
        for g,h in PAIRS:
            if g not in x or h not in x:continue
            u,v=x[g]>0,x[h]>0
            for i in range(len(W)):
                overlap.append([name,mode,i,g,h,total(u)[i],total(v)[i],total(u&v)[i]])
        for i in [0,2][:len(W)-1]:
            for g,h in [('Gclm','Gclc'),('Rpia','Pgd'),('Nmrk1','Nampt'),('Nnt','Nadk2'),('Nadk2','Nadk')]:
                if g not in f or h not in f:continue
                shifts.append([name,mode,i,g,h,div(f[g][1],f[g][i]),div(f[h][1],f[h][i]),div(f[g][1]*f[h][i],f[g][i]*f[h][1])])
    for mode in ['marker','state','strict']:
        for percent in range(101):
            z=percent/100
            p={g:(1-z)*pm['exc',mode][g]+z*pm['astro',mode][g] for g in ['Rpia','Gclm','Gclc','Prps1','Nampt']}
            mix={g:div(v[1],v[0]) for g,v in p.items()}
            mixtures.append([mode,percent,*mix.values(),div(p['Gclm'][1]*p['Gclc'][0],p['Gclm'][0]*p['Gclc'][1])])
    for tag,head,rows in [
        ('means','gate match arm gene weight supported molecules cpm detection',means),
        ('overlap','gate match arm first second first_positive second_positive both_positive',overlap),
        ('shifts','gate match reference first second first_fold second_fold ratio_fold',shifts),
        ('mixture','match astro_percent Rpia Gclm Gclc Prps1 Nampt Gclm_over_Gclc',mixtures)]:
        save(out/('converge_'+tag+'.tsv'),head,rows)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['cache','out']:p.add_argument(key,type=Path)
    a=p.parse_args()
    run(a.cache,a.out)
