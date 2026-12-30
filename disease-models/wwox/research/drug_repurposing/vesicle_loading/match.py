"""Common-support guide contrasts. Each reported row is descriptive."""
from common import *
from panels import *
import sys
groups=dict(transporter=['Slc32a1'],supply=['Gad1','Gad2'],
 pump='Atp6v0a1 Atp6v0c Atp6v1a Atp6v1b2 Atp6v1e1 Atp6ap1 Atp6ap2'.split(),
 energy='Pgk1 Ndufs1 Sdha'.split(),fusion='Syt2 Stxbp1 Dnm1'.split())
targets=['Wwox']+sum(groups.values(),[])
class Screen:
 def __init__(self,path):
    z=np.load(path)
    self.names=list(z['names'])
    from resources import extra
    self.c={k:z[k] for k in genes+extra if k in z}
    for k in ('cat','dep','lit','tag','age','cx'):
        setattr(self,k,z[k])
    sub=z['sub'][self.cat[:,3]]
    self.sites=dict(all=self.cx,PV=self.cx&(sub=='052 Pvalb Gaba'),SST=self.cx&(sub=='053 Sst Gaba'),hip=~self.cx)
    for k,m in panels.items():self.c[k]=sum(self.c[g] for g in m.split() if g in self.c)
    self.c['state']=self.c['Kcnc1']+self.c['Kcnc2']+self.c['Pvalb']
    self.ks=list(self.c)
    self.cols=np.asarray([self.c[g] for g in self.ks]).T*1e6/self.dep[:,None]
 def strata(self,site,bins,state=False):
    ii=np.flatnonzero(self.sites[site])
    q=np.searchsorted(np.quantile(self.dep[ii],np.arange(1,bins)/bins),self.dep[ii])
    z=np.column_stack([self.cat[ii],q])
    if state:
        score=np.mean([np.log1p(self.c[g][ii]*1e5/self.dep[ii]) for g in ('Kcnc1','Kcnc2','Pvalb')],axis=0)
        level=np.searchsorted(np.quantile(score,[1/3,2/3]),score)
        z=np.column_stack([z,level])
    self.ii=ii
    self.st,self.gi=np.unique(z,axis=0,return_inverse=True)
    self.gi=self.gi.ravel()
    self.taglocal=self.tag[ii]
    self.ctrl=[np.flatnonzero(self.taglocal==i) for i in [2,3]]
    self.nctrl=[np.bincount(self.gi[j],minlength=len(self.st)) for j in self.ctrl]
 def matched(self,guide,mode='match'):
    jj=np.flatnonzero(self.taglocal==self.names.index(guide))
    self.available=len(jj)
    sizes=[np.bincount(self.gi[jj],minlength=len(self.st)),*self.nctrl]
    support=np.minimum.reduce(sizes)
    glob=[];ws=[]
    for j,n in zip([jj,*self.ctrl],sizes):
        ix=self.gi[j]
        ok=support[ix]>0 if mode!='raw' else np.ones(len(j),bool)
        glob.append(self.ii[j[ok]])
        w=support[ix[ok]]/n[ix[ok]] if mode=='match' else np.ones(ok.sum())
        ws.append(w)
    return glob,ws
 def by_litter(self,glob,ws):
    ll=np.unique(self.lit)
    ind=[np.array([(self.lit[i]==l)*w for l in ll]) for i,w in zip(glob,ws)]
    return np.array([a @ self.cols[i] for a,i in zip(ind,glob)]),np.array([a.sum(axis=1) for a in ind])

def fold(x):
 with np.errstate(divide='ignore',invalid='ignore'):
    return x[0]/x[1:]
def run(path):
 s=Screen(path)
 out=[]
 contrasts=[(k,'unit') for k in s.ks]+[(g,h) for g in ['Slc32a1','Gad1','Gad2','v1','v0','Atp6v0a1','gly','ox','ck','endo','release'] for h in ['sv','Gad2','v0'] if g!=h]
 def measures(mat):
    return np.array([fold(mat[:,s.ks.index(g)]/(1 if h=='unit' else mat[:,s.ks.index(h)])) for g,h in contrasts])
 for site in s.sites:
  for bins,st,mode in [(5,False,'raw'),(5,False,'support'),(5,False,'match'),(1,False,'match'),(10,False,'match'),(5,True,'match')]:
    s.strata(site,bins,st)
    ix,w=s.matched('Wwox',mode)
    a,n=s.by_litter(ix,w)
    j=ix[0];ll=np.flatnonzero(n[0])
    if not len(ll):continue
    def avg(a,n):return a.sum(axis=1)/n.sum(axis=1)[:,None]
    with np.errstate(invalid='ignore',divide='ignore'):
        nominal=measures(avg(a,n))
        omit=np.array([measures(avg(np.delete(a,l,axis=1),np.delete(n,l,axis=1))) for l in ll]) if len(ll)>1 else np.full_like(nominal[None],np.nan)
        equal=measures((a[:,ll]/n[:,ll,None]).mean(axis=1)) if mode=='match' else np.full_like(nominal,np.nan)
        ages=[measures(avg(a[:,t],n[:,t])) for t in (np.isin(np.unique(s.lit),np.unique(s.lit[s.age==age])) for age in [37,42])]
    for k,(g,h) in enumerate(contrasts):
        out.append([site,mode,bins,int(st),g,h,s.available,len(j),int(round(w[0].sum())),len(np.unique(s.cat[j,0])),len(ll),sum(s.age[j]==37),sum(s.age[j]==42),
            *nominal[k],*omit[:,k].min(axis=0),*omit[:,k].max(axis=0),*equal[k],*ages[0][k],*ages[1][k]])
 save('matched.tsv','site stage bins state gene denominator eligible kept weight mice litters P37 P42 non safe lo_non lo_safe hi_non hi_safe eq_non eq_safe young_non young_safe old_non old_safe',out)
if __name__=='__main__':run(sys.argv[1])
