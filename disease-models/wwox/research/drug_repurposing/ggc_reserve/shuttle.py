"""GLUL activity is a GPX1-sensitive rival from PMID 16463122. A cell-state check excluding
all cycle endpoints from the astroglial identity panel. Matched nuclear RNA only."""
from nuclear_io import *
include_mural()
genes='Glul Slc1a2 Slc1a3 Slc38a3 Slc38a5 Slc38a1 Slc38a2 Slc38a7 Slc38a8 Slc38a10 Gls Gls2 Slc7a11 Slc1a1 Gss Gclc Gsr Gclm Gpx1 Gpx4 Abcc1 Chac2 Ggct'.split()
genes=[g for g in genes if all(g in a[1] for a in arms)]
astro='Aqp4 Aldh1l1 Sox9 Gja1 Aldoc S100b Itpr2 Gpc5'.split()
def bins(mode,d,m,h):
    score=sum((m[g]>0).astype(int) for g in astro)
    ok=(d>=500)&(h['exc']+h['inh']+h['other']+h['vascular']+h['immune']==0)&(h['plexus']<2)
    ok&=(score>=int(mode[-1]))
    if mode.startswith('noPlex'):ok&=(h['plexus']==0)
    z=defaultdict(list)
    for i in np.flatnonzero(ok):
        k=[int(2*np.log2(d[i]/500))]
        if not mode.startswith('depth'):k+=[int(h['reactive'][i]>0),int(score[i]>int(mode[-1]))]
        if mode.startswith('Ttr'):k+=[int(m['Ttr'][i]>0)]
        z[tuple(k)].append(i)
    return z
if __name__ == '__main__':
    rows=[]
    for mode in ['depth2','state2','Ttr2','noPlex2','depth3','state3','Ttr3','noPlex3','state4']:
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
        for g in genes+['Slc38a3/Glul','Slc38a5/Glul','Slc38a3+Slc38a5/Glul','Gss/Glul']:
            a=g.split('/')
            summ=lambda v:sum(v[...,genes.index(s)] for s in a[0].split('+'))
            den=lambda v:v[...,genes.index(a[1])] if len(a)==2 else v[...,-1]
            def stat(v):
                with np.errstate(divide='ignore',invalid='ignore'):
                    x=summ(v)/den(v)
                    return x[...,1]/x[...,0]
            def fmt(x):return round(x,6) if np.isfinite(x) else None
            c,k=summ(raw.sum(0)).astype(int)
            loo=stat(vec.sum(0)-vec)
            rows.append([mode,g,*sizes.sum(0),len(keys),sum(mass),c,k,*den(raw.sum(0)).astype(int),fmt(stat(vec.sum(0))),fmt(np.min(loo)),fmt(np.max(loo)),int(np.isfinite(loo).sum()),int(min(c,k)<10)])
    save('shuttle','gate endpoint nC nK strata weight uC uK denC denK fold omit_stratum_low omit_stratum_high finite sparse',rows)
