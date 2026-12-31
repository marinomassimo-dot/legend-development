"""Perturbation controls. Match within mouse and cell class. No single-guide identities assumed."""
from tools_vt import *
import paired,prepare,traffic,extend,os,contextlib
import numpy as np
from itertools import product
refs='Wwox Syp Tbc1d24 Atp6v0a1 Atp6v1a Atp6v0c Atp6ap1 Atp6ap2 Dmxl2 Clcn3 Clcn4 Sv2a Vps35 Synj1 Syt2 Syn1'.split()
# Mutually disjoint groups, apart from the prespecified single-gene readouts.
readouts=dict(body='Atp6v1h Atp6v1d Atp6v1f',head='Atp6v1g1 Atp6v1g2',RAVE='Rogdi Wdr7',tldc='Oxr1 Ncoa7 Meak7',cargo='Slc9a9 Slc6a17',vesicle='Vamp2',uncoat='Hspa8 Dnajc6',fusion='Snap25 Syt1 Stxbp1',CK='Ckb Ckmt1',fuel='Aldoa Pkm Pgk1 Hk1',retromer='Vps26a Vps26b Vps29',endolys='Vps18 Vps39 Rab7',lysosomes='Lamp1 Lamp2 Ctsd',ampare='Gria1 Gria2 Gria3 Gria4',gabaar='Gabra1 Gabrb2 Gabrg2',arfs='Arf6 Cyth2',oxidation='Oxct1 Bdh1',uptake='Slc16a7 Bsg Emb')
additions='Tbc1d24 Vps35 Oxr1 Ncoa7 Meak7 Vps26a Vps26b Vps29 Vps18 Vps39 Rab7 Lamp1 Lamp2 Ctsd Gria1 Gria2 Gria3 Gria4 Gabra1 Gabrb2 Gabrg2 Arf6 Cyth2 Oxct1 Bdh1 Slc16a7 Bsg Emb'.split()
def build(p,prev,mix,d):
    t=d/'ref'
    t.mkdir(exist_ok=True)
    prior=Path.cwd()
    with contextlib.chdir(t):
        prepare.features.extend(additions)
        prepare.encode(p,prev,mix,t)
        (prior/'reference_sources.tsv').write_bytes(Path('mix_sources.tsv').read_bytes())
def init(d):
    if additions[0] not in prepare.features:prepare.features.extend(additions)
    paired.panels.update(readouts)
    paired.measures[:]=prepare.features+list(paired.panels)+['loader','guide','UMI','complexity','mt']
    z=paired.Collection(d/'ref'/'mix.npz')
    assert set(refs)<=set(z.names) and not set(refs)&set(' '.join(readouts.values()).split())
    return z
def keep(t,mode,c,z,k,w,r,features):
    keepcols=[features.index(j)for j in readouts]
    mask=np.isin(k//z.m,[list(z.names).index(j)for j in refs])
    if mode=='guide':mask[:]=True
    np.savez_compressed(t/(mode+c+'.npz'),key=k[mask],weight=w[mask],r=r[mask][:,:,keepcols],features=list(readouts),lit=z.lit,names=z.names,age=z.age)
def make(d):
    z=init(d)
    out=[];val=[];t=d/'ref'
    for mode,c in product(('guide','state','coarse','strict'),('I','PV','E')):
        k,w,r=z.match(c,mode,False)
        keep(t,mode,c,z,k,w,r,paired.measures)
        for g in refs:
            mask=k//z.m==list(z.names).index(g)
            units=k[mask]%z.m
            cnum=paired.measures.index(g)
            cohort=z.lit[units]
            if not any(mask):continue
            base=r[mask]
            for key,sel in [('all',np.ones(len(units),bool)),('37',z.age[units]==37),('42',z.age[units]==42)]:
                if not any(sel):continue
                for rule,v in [('mass',w[mask]),('equal',np.ones_like(units))]:
                    a=base[sel];h=v[sel];fam=cohort[sel]
                    b=np.average(a,weights=h,axis=0)
                    means=b[:,cnum]
                    total=[len(h),len(set(fam)),int(sum(w[mask][sel]))]
                    if rule=='mass'and key=='all':
                        for j,f in enumerate(paired.measures):
                            val.append([mode,c,g,f,*b[:,j]])
                    for j,tag in [(1,'NT'),(2,'ST')]:
                        fold=lambda t:t[0]/t[j] if t[j]>0 else np.nan
                        remove=[fold(np.average(a[fam!=m,:,cnum],weights=h[fam!=m],axis=0))for m in set(fam)if np.any(fam!=m)]
                        out.append([mode,c,g,rule,key,tag,*total,*means,fold(means),min(remove,default=None),max(remove,default=None)])
        print(mode,c,len(k),flush=True)
    clean=lambda x:x if not isinstance(x,float) or np.isfinite(x) else None
    write('reference_depletion','mode site guide rule age ref mice litters mass assigned NT ST fold omit_lo omit_hi',[[clean(x)for x in r]for r in out])
    write('reference_means','mode site guide readout assigned NT ST',val)
if __name__=='__main__':
    args=list(map(Path,sys.argv[1:]))
    if len(args)==4:build(*args)
    make(args[-1])
