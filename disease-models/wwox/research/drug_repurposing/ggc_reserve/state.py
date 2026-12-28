"""Secondary turnover check across distinct P17 neuron definitions.
Match on observed states. Uncertainty here is a sensitivity envelope, not biological error bars."""
from nuclear_io import *
include_mural()
genes='Gclc Gclm Gss Ggct Chac1 Chac2 Gsr Gpx1 Gpx4 Oplah Abcc1 Slc1a1 Slc25a39 Slc25a40 Afg3l2 Slc15a2 Slc7a11'.split()
endpoints=genes+['Gss/Ggct','Gss/Chac2','Gclm/Chac2','Gss/Gclc','Gss/Gclm','Gss/Slc1a1']
def bins(mode,d,m,h):
    ok=(d>=500)&(h['exc']>=2)&(h['inh']+h['other']+h['astro']==0)
    if mode in ('clean','precise'):ok&=(h['vascular']+h['immune']+h['alt']==0)&(h['plexus']<2)
    if mode=='immature':ok&=(m['Dcx']+m['Sox11']>0)
    if mode=='unmarked':ok&=(m['Dcx']+m['Sox11']==0)
    group=defaultdict(list)
    for i in np.flatnonzero(ok):
        k=[int(2*np.log2(d[i]/500)),int(m['Dcx'][i]+m['Sox11'][i]>0)]
        if mode!='coarse':k+=[int(m[g][i]>0) for g in panels['state'].split()[2:]]
        if mode=='precise':k+=[int(m[g][i]>0) for g in panels['exc'].split()]
        group[tuple(k)].append(i)
    return group
def col(V,g):
    a=g.split('/')
    return V[...,genes.index(a[0])]/(V[...,genes.index(a[1])] if len(a)==2 else V[...,-1])
def stat(V,g):
    with np.errstate(divide='ignore',invalid='ignore'):
        v=col(V,g)
        return v[...,1]/v[...,0]
def fmt(q):
    return round(q,5) if np.isfinite(q) else ''
outrows=[]
for mode in ('coarse','states','clean','precise','immature','unmarked'):
    z=[bins(mode,*a) for a in arms]
    keys=sorted(set(z[0])&set(z[1]))
    mass=np.array([min(len(a[k]) for a in z) for k in keys])
    raw=[]; sizes=[]
    for arm,(d,m,h) in enumerate(arms):
        values=np.stack([m[g] for g in genes]+[d],axis=1)
        raw.append(np.array([values[z[arm][k]].sum(0) for k in keys]))
        sizes.append(np.array([len(z[arm][k]) for k in keys]))
    raw=np.stack(raw,axis=1)
    sizes=np.stack(sizes,axis=1)
    vec=raw*mass[:,None,None]/sizes[...,None]
    for g in endpoints:
        a=g.split('/')
        num=raw.sum(axis=0)[:,genes.index(a[0])]
        den=raw.sum(axis=0)[:,genes.index(a[1])] if len(a)==2 else raw.sum(axis=0)[:,-1]
        loo=stat(vec.sum(0)-vec,g)
        outrows.append([mode,g,*sizes.sum(0),len(keys),sum(mass),*num.astype(int),*den.astype(int),
            fmt(stat(vec.sum(0),g)),fmt(np.min(loo)),fmt(np.max(loo)),int(np.isfinite(loo).sum()),int(min(*num,*den)<10)])
save('states','gate endpoint nC nK strata weight uC uK denC denK fold omit_stratum_low omit_stratum_high finite sparse',outrows)
