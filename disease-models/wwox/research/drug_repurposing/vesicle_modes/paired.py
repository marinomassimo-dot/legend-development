"""Same-animal differences across cell classes in public perturbation data.
Both control arms required within each stratum. Never infer cell-class effects by comparing p values.
"""
from prepare import *
from collections import defaultdict
from itertools import product
panels={'ves':'Syp Sv2a Vamp2 Syn1','V1':'Atp6v1h Atp6v1a Atp6v1d Atp6v1f','V0':'Atp6v0a1 Atp6v0c','RAVE':'Dmxl2 Rogdi Wdr7','remove':'Synj1 Dnajc6 Hspa8','energy':'Ckb Ckmt1 Aldoa Pkm Pgk1 Hk1','G':'Atp6v1g1 Atp6v1g2','CLC':'Clcn3 Clcn4','fuse':'Syt1 Syt2 Snap25 Stxbp1'}
measures=features+list(panels)+['loader','guide','UMI','complexity','mt']
class Collection:
 def __init__(self,path):
    z=np.load(path)
    self.names=z['labels'];self.g=list(self.names).index('Wwox');self.n=len(self.names)
    self.y=np.column_stack([z[k]for k in features]).astype(float)*1e6/z['dep'][:,None]
    self.d={k:z[k]for k in ['source','lit','age','t','dep','gu','mt','genes','sub','group','batch','pv','I','cx']}
    self.labels=z['subnames'][self.d['sub']].astype('U20')
    self.m=max(self.d['source'])+1
    self.lit=np.zeros(self.m,int);self.lit[self.d['source']]=self.d['lit']
    self.age=np.zeros(self.m,int);self.age[self.d['source']]=self.d['age']
 def ix(self,c):
    a=self.d
    b=(a['I'] if c!='E' else ~a['I'])&a['cx']
    if c=='nonPV': b&=~a['pv']
    if c=='PV':b&=a['pv']
    if c=='SST':b&=np.char.startswith(self.labels,'053 ')
    return np.flatnonzero(b)
 def match(self,c,mode,focus=True):
    ix=self.ix(c);a=self.d;tags=a['t'][ix]
    cols=[a[k][ix]for k in ['source','batch','group','sub']]
    def band(x,n):
        return np.searchsorted(np.quantile(x,np.arange(1,n)/n),x)
    n=5 if mode!='coarse' else 2
    dep=a['dep'][ix]
    cols.append(band(dep,n))
    if mode in ['guide','quality','strict','coarse']:cols.append(band(a['gu'][ix],3))
    if mode in ['quality','strict']:
        for v in [a['mt'][ix],a['genes'][ix]/dep]:cols.append(band(v,2))
    if mode in ['state','strict']:
        markers='Kcnc1 Kcnc2 Pvalb' if c=='PV' else 'Snap25 Syt1 Stxbp1' if c=='E' else 'Gad1 Gad2'
        state=np.sum(np.log1p(self.y[ix][:,[features.index(g) for g in markers.split()]]/10),axis=1)
        cols.append(band(state,3))
    j=np.ravel_multi_index(tuple(np.searchsorted(np.unique(k),k)for k in cols),[np.unique(k).size for k in cols])
    _,ic=np.unique(j,return_inverse=True)
    ic=ic.ravel();nstr=ic.max()+1
    if focus:
        mask=np.isin(tags,[2,3,self.g]);ic=ic[mask];tags=tags[mask];ix=ix[mask]
    y=self.y[ix]
    def add(s):return y[:,[features.index(k)for k in s.split()]].sum(1)
    y=np.column_stack([y,*[add(s)for s in panels.values()],add('Slc17a7 Slc17a6' if c=='E' else 'Slc32a1'),a['gu'][ix],a['dep'][ix],a['genes'][ix]/a['dep'][ix],a['mt'][ix]])
    assert len(measures)==y.shape[1]
    sel=tags>=4
    key=tags.astype('int64')[sel]*nstr+ic[sel]
    z,at,r,count=np.unique(key,return_index=True,return_inverse=True,return_counts=True)
    mm=a['source'][ix][sel][at]
    group=z//nstr;st=z%nstr
    def rowsum(yy,ir,n):
        v=np.zeros((n,len(measures)))
        np.add.at(v,ir.ravel(),yy)
        return v
    w=count.copy()
    ctrl=[]
    for t in (2,3):
        q=tags==t
        ns=np.bincount(ic[q],minlength=nstr)
        w=np.minimum(w,ns[st])
        ctrl.append(rowsum(y[q],ic[q],nstr)/np.maximum(ns,1)[:,None])
    valid=w>0
    mkey=group[valid]*self.m+mm[valid]
    code,h=np.unique(mkey,return_inverse=True)
    h=h.ravel()
    weight=np.bincount(h,weights=w[valid])
    vu=[]
    for j in range(3):
        if j==0:v=(rowsum(y[sel],r,len(count))/count[:,None])[valid]
        else:v=ctrl[j-1][st[valid]]
        vu.append(rowsum(v*w[valid,None],h,len(code))/weight[:,None])
    return code,weight,np.stack(vu,axis=1)
def ratio(v):
    with np.errstate(divide='ignore',invalid='ignore'):
        return v[...,0:1,:]/v[...,1:,:]
def join(pool,arms,mode,focus=True):
    a,b=arms
    x,m,u=pool.match(a,mode,focus);y,n,v=pool.match(b,mode,focus)
    key,i,j=np.intersect1d(x,y,return_indices=True)
    return key//pool.m,key%pool.m,m[i],n[j],np.stack((u[i],v[j]),axis=1)
def paired(pool):
    out=[];units=[];by=[]
    for site,mode in product(['PV','I','nonPV','SST'],['depth','guide','quality','state','strict','coarse']):
        t,m,a,b,v=join(pool,(site,'E'),mode)
        assert np.all(t==pool.g)
        w=np.minimum(a,b);lit=pool.lit[m];ages=pool.age[m]
        for j in range(len(m)):
            units.append([site,mode,int(m[j]),lit[j],ages[j],int(a[j]),int(b[j]),w[j]])
        for label,h in [('mass',w),('mouse',np.ones_like(w)),('litter',1/np.bincount(lit)[lit])]:
            summary=[site,mode,label,len(m),len(set(lit)),int(sum(a)),int(sum(b)),int(sum(w))]
            val=np.average(v,axis=0,weights=h)
            if label=='mass'and mode in ('depth','guide'):
                for j,k in enumerate(measures):
                    by.append([site,mode,k,*val[:,:,j].ravel()])
            with np.errstate(invalid='ignore',divide='ignore'):
                r=ratio(val);dd=r[0]/r[1]
                adj=dd/dd[:,measures.index('ves'),None]
                ll=np.stack([ratio(np.average(v[lit!=l],axis=0,weights=h[lit!=l])) for l in set(lit)])
                lo=ll[:,0]/ll[:,1]
                for i,k in enumerate(measures):
                    if k in ['Gad1','Gad2','Slc32a1','Slc17a7','Slc17a6','Pvalb','Kcnc1','Kcnc2','Syt2','Slc6a1']:continue
                    for j,ctrl in enumerate(('NT','ST')):
                        clean=lambda a:float(a) if np.isfinite(a) else None
                        u=lo[:,j,i]
                        out.append([*summary,k,ctrl,*[clean(q) for q in (r[0,j,i],r[1,j,i],dd[j,i],adj[j,i],u.min(),u.max())]])
    write('paired','subset spec weight mice litters I_overlap E_overlap pair_mass readout ref I_FC E_FC I_over_E per_ves omit_litter_min omit_litter_max',out)
    write('paired_means','subset spec readout I_W I_NT I_ST E_W E_NT E_ST',by)
    write('paired_units','subset spec source_index litter age I_overlap E_overlap shared',units)
if __name__=='__main__':paired(Collection(Path(sys.argv[1])/'mix.npz'))
