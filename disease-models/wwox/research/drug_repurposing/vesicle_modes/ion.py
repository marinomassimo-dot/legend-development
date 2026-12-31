"""Public overlapping profiles. Check whether a transcript pattern even motivates class targeting."""
from tools_vt import *
import ion_fetch,prepare,paired,os,contextlib,numpy as np
from itertools import product
extra=ion_fetch.extra
targets='Wwox Atp6v0c Atp6v1a Atp6v1b2 Atp6v0a1 Gclc Gclm Pde4b Pde4d Adcy1 Adcy5 Hcn1 Hcn2 Prkaca Prkar1a Slc9a7 Slc9a9 Syp'.split()
extra_panels=dict(HCN='Hcn1 Hcn2 Hcn3 Hcn4',PDE='Pde4b Pde4d',mAC='Adcy1 Adcy5',NHE='Slc9a6 Slc9a7 Slc9a9',GSH='Gss Gclc Gclm Gsr Gpx1')
observe=extra+'Wwox Slc9a9 Atp6v1a Atp6v0a1 Atp6v0c V1 V0 RAVE loader ves HCN PDE mAC NHE GSH energy'.split()
def configure():
    if extra[0]not in prepare.features:prepare.features.extend(extra)
    paired.panels.update(extra_panels)
    paired.measures[:]=prepare.features+list(paired.panels)+['loader','guide','UMI','complexity','mt']
def init(d):
    configure()
    z=paired.Collection(d/'ion'/'mix.npz')
    assert set(targets)<=set(z.names)
    return z
def build(p,r,m,d):
    t=d/'ion';t.mkdir(exist_ok=True)
    configure();old=Path.cwd()
    with contextlib.chdir(t):
        prepare.encode(p,r,m,t)
        (old/'ion_sources.tsv').write_bytes(Path('mix_sources.tsv').read_bytes())
def valid(x):return float(x)if np.isfinite(x)else None
def profile(d):
    z=init(d)
    genes=[paired.measures.index(k)for k in observe]
    out=[];qc=[];raw=[];anchors=[];block=[]
    tags=[list(z.names).index(k)for k in targets]
    for s in ('PV','E','I','nonPV'):
        ix=z.ix(s)
        for tag in [z.g,2,3]:
            h=ix[z.d['t'][ix]==tag]
            for j in extra:
                v=z.y[h,prepare.features.index(j)]
                raw.append([s,z.names[tag],j,len(h),len(set(z.d['source'][h])),np.sum(v>0),np.mean(v)])
    for mode in ('guide','state','coarse','strict'):
        w={k:z.match(k,mode,False)for k in ('PV','E','I','nonPV')}
        for site in ('PV','I','nonPV'):
            x,m,u=w[site];y,n,v=w['E']
            keys,i,j=np.intersect1d(x,y,return_indices=True)
            a=np.minimum(m[i],n[j]);l=z.lit[keys%z.m]
            r=np.stack([u[i],v[j]],axis=1)
            for tag in tags:
                ok=keys//z.m==tag
                b=a[ok];lit=l[ok];id=z.names[tag]
                if not len(b):continue
                k=paired.measures.index(id)
                avg=np.average(r[ok],weights=b,axis=0)
                val=avg[:,:,k];h=paired.ratio(val[...,None])[:,:,0]
                qc.append([mode,site,id,ok.sum(),len(set(lit)),b.sum(),*[valid(q)for q in val.ravel()],*[valid(q)for q in h.ravel()]])
                if mode=='guide':
                    for obs,f in zip(observe,genes):
                        anchors.append([site,id,obs,*avg[:,:,f].ravel()])
                if id!='Wwox':continue
                for rule,wt in [('mass',b),('litter',1/np.bincount(lit)[lit])]:
                    z0=r[ok][:,:,:,genes]
                    aa=np.average(z0,axis=0,weights=wt)
                    q=paired.ratio(aa)
                    with np.errstate(divide='ignore',invalid='ignore'):
                        dd=q[0]/q[1]
                        ratios=aa[0]/aa[1]
                        lo=np.stack([paired.ratio(np.average(z0[lit!=t],weights=wt[lit!=t],axis=0))for t in np.unique(lit)])
                        ld=lo[:,0]/lo[:,1]
                    for f,g in enumerate(observe):
                        for ref,name in enumerate(('NT','ST')):
                            vals=[q[0,ref,f],q[1,ref,f],dd[ref,f],np.min(ld[:,ref,f]),np.max(ld[:,ref,f]),ratios[0,f],ratios[ref+1,f]]
                            out.append([mode,site,rule,g,name,len(b),len(set(lit)),b.sum(),*map(valid,vals)])
                if mode=='guide':
                    for family in np.unique(lit):
                        at=lit==family
                        sums=np.average(z0[at],axis=0,weights=b[at])
                        for f,g in enumerate(observe):block.append([site,int(family),g,at.sum(),b[at].sum(),*sums[:,:,f].ravel()])
        print(mode,len(qc),flush=True)
    write('ion_raw','class arm gene raw_n mice detected meanCPM',raw)
    write('ion_target','mode site guide mice litters mass I I_NT I_ST E E_NT E_ST I_NTfold I_STfold E_NTfold E_STfold',qc)
    write('ion_anchor','site guide feature I I_NT I_ST E E_NT E_ST',anchors)
    write('ion_units','site litter feature mice mass I I_NT I_ST E E_NT E_ST',block)
    write('ion_wwox','mode site rule feature reference mice litters mass I_fold E_fold ratio min_LOLO max_LOLO Wwox_I_over_E ref_I_over_E',out)
if __name__=='__main__':
    args=list(map(Path,sys.argv[1:]))
    if len(args)==4:build(*args)
    profile(args[-1])
