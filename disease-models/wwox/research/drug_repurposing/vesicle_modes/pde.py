"""Descriptive opportunity versus alternate isoform availability in the same mouse screen."""
from tools_vt import *
import pde_fetch,prepare,paired,os,contextlib,numpy as np
from itertools import product
extra=pde_fetch.extra
def configure():
    prepare.features.extend([g for g in extra if g not in prepare.features])
    paired.panels.update(Pde3='Pde3a Pde3b',Pde4='Pde4b Pde4d',Pde1='Pde1a Pde1b')
    paired.measures[:]=prepare.features+list(paired.panels)+['loader','guide','UMI','complexity','mt']
def init(d):
    configure();return paired.Collection(d/'pde'/'mix.npz')
def build(p,r,m,d):
    t=d/'pde';t.mkdir(exist_ok=True)
    configure();old=Path.cwd()
    with contextlib.chdir(t):
        prepare.encode(p,r,m,t)
        (old/'pde_sources.tsv').write_bytes(Path('mix_sources.tsv').read_bytes())
def valid(x):return float(x)if np.isfinite(x)else None
def profile(d):
    z=init(d);obs=extra+['Pde3','Pde4','Pde1','Wwox','Syp'];genes=[paired.measures.index(k)for k in obs]
    out=[];raw=[];block=[]
    for site in ('PV','E','I','nonPV','SST'):
        ix=z.ix(site)
        for tag in [z.g,2,3]:
            h=ix[z.d['t'][ix]==tag]
            for j in extra:
                v=z.y[h,prepare.features.index(j)]
                raw.append([site,z.names[tag],j,len(h),len(set(z.d['source'][h])),np.sum(v>0),np.mean(v)])
    for mode,site in product(('guide','state','coarse','strict'),('PV','I','nonPV','SST')):
        t,m,a,b,v=paired.join(z,(site,'E'),mode)
        assert np.all(t==z.g)
        w=np.minimum(a,b);lit=z.lit[m];c=v[:,:,:,genes]
        if len(set(lit))<2:continue
        for rule,h in [('mass',w),('litter',1/np.bincount(lit)[lit])]:
            avg=np.average(c,axis=0,weights=h)
            with np.errstate(divide='ignore',invalid='ignore'):
                r=avg[0]/avg[1]
                lo=np.stack([np.average(c[lit!=j],axis=0,weights=h[lit!=j])for j in np.unique(lit)])
                lr=lo[:,0]/lo[:,1]
            for k,g in enumerate(obs):
                out.append([mode,site,rule,g,len(m),len(set(lit)),int(sum(w)),*avg[:,:,k].ravel(),*map(valid,r[:,k]),valid(lr[:,0,k].min()),valid(lr[:,0,k].max())])
        if mode!='guide':continue
        for fam in np.unique(lit):
            s=lit==fam;avg=np.average(c[s],axis=0,weights=w[s])
            for k,g in enumerate(obs):
                block.append([site,g,fam,s.sum(),w[s].sum(),*avg[:,:,k].ravel()])
    write('pde_raw','site guide feature n mice detected CPM',raw)
    write('pde_wwox','mode site weight feature mice litters mass I I_NT I_ST E E_NT E_ST ratio NT_ratio ST_ratio lo hi',out)
    write('pde_litter','site feature litter mice mass I I_NT I_ST E E_NT E_ST',block)
if __name__=='__main__':
    p,r,m,d=map(Path,sys.argv[1:]);build(p,r,m,d);profile(d)
