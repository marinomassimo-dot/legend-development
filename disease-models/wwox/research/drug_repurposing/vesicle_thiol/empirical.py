"""Empirical specificity, cortical PV only. Perturbation effects and shared selection are not a zero-effect null."""
from perturb import *
from features import pan
from numpy import unique as uniq
def group_sum(a,g,n):
    if a.ndim==1:return np.bincount(g,weights=a,minlength=n)
    return np.column_stack([np.bincount(g,weights=x,minlength=n)for x in a.T])
def assign(x):
 a,b=np.unique(x,axis=0,return_inverse=True)
 return a,b.ravel()
def weights(tag,mouse,litter,w,method):
 if method=='mass':return w
 bymob,r=assign(np.column_stack([tag,mouse]))
 one=w/group_sum(w,r,len(bymob))[r]
 if method=='mouse':return one
 byl,r=assign(np.column_stack([tag,litter]))
 return one/group_sum(one,r,len(byl))[r]
class Whole:
 def __init__(self,cache):
    z=np.load(cache/'all_inh.npz')
    ix=(z['sub'][z['cat'][:,3]]=='052 Pvalb Gaba')&z['cx']&z['inh']
    self.names=z['names'];self.tag=z['tag'][ix];self.n=len(self.names);self.g=list(self.names).index('Wwox')
    self.cat=z['cat'][ix];self.dep=z['dep'][ix];self.lit=z['lit'][ix];self.age=z['age'][ix]
    self.idx=np.isin(self.tag,[2,3,self.g]);self.pv=ix.sum()
    self.raw={g:z[g][ix].astype(float) for g in glist if g in z}
    self.score=np.mean([np.log1p(self.raw[g]*1e5/self.dep) for g in ('Kcnc1','Kcnc2','Pvalb')],axis=0)
    self.read={g:x for g,x in self.raw.items() if g in selected or g in ['Rbfox3','Nnt','Wdr7','Mpc1','Glrx2','Prdx3','Slc1a1','Sdha','Pvalb','Kcnc1','Kcnc2']}
    for k,gs in pan.items():
        if len(gs)<2 or k=='other' or not set(gs)<=set(self.raw):continue
        self.read['m_'+k]=sum(self.raw[j]for j in gs)
    self.read['m_PV_proxy']=sum(self.raw[j]for j in ('Kcnc1','Kcnc2','Pvalb'))
    self.read['depth']=self.dep
    self.genes=list(self.read)
    self.y=np.stack(list(self.read.values()),axis=1)
    self.y[:,:-1]*=(1e6/self.dep)[:,None]
 def estimate(self,bins=5,state=False,basis='all',age=0):
    base=self.idx if basis=='three' else np.ones(self.pv,dtype=bool)
    band=np.searchsorted(np.quantile(self.dep[base],np.arange(1,bins)/bins),self.dep)
    z=np.column_stack([self.cat,self.lit,band])
    if state:
        t=np.searchsorted(np.quantile(self.score[base],[1/3,2/3]),self.score)
        z=np.column_stack([z,t])
    st,s=assign(z)
    def grp(sel,j,q):
        n=np.bincount(j,minlength=q)
        v=group_sum(self.y[sel],j,q)/np.maximum(1,n[:,None])
        return n,v
    idx=(self.tag>=4)&((self.age==age)if age else True)
    e,i=assign(np.column_stack([self.tag[idx],s[idx]]))
    tag,s0=e.T;counts,mean=grp(idx,i,len(e))
    mass=counts.copy()
    allv=[mean]
    for ctrl in [2,3]:
        keep=self.tag==ctrl
        n,v=grp(keep,s[keep],len(st))
        mass=np.minimum(mass,n[s0])
        allv.append(v[s0])
    valid=mass>0
    val=np.stack([m[valid]for m in allv],axis=1)
    mm=st[s0[valid],0];ll=st[s0[valid],4];tg=tag[valid];mw=mass[valid]
    def distinct(v):
        return np.bincount(uniq(np.column_stack([tg,v]),axis=0)[:,0],minlength=self.n)
    info=np.column_stack([np.bincount(self.tag[idx],minlength=self.n),group_sum(counts[valid],tg,self.n),group_sum(mw,tg,self.n),distinct(mm),distinct(ll)])
    for label in ('mass','mouse','litter'):
        w=weights(tg,mm,ll,mw,label)
        total=group_sum(w,tg,self.n)
        b=np.array([group_sum(u*w[:,None],tg,self.n) for u in val.transpose(1,0,2)])
        means=ratio(b.transpose(1,0,2),total[:,None,None])
        yield label,info,means
def main(cache):
 a=Whole(cache);print(a.pv,a.n,flush=True)
 sensitivity=[];observed=[];allsets=[];coverage=[]
 choices=[(5,False,'all',0),(5,False,'three',0),(1,False,'all',0),(10,False,'all',0),(5,True,'all',0),(5,False,'all',37),(5,False,'all',42)]
 for b,s,t,age in choices:
    for m,info,v in a.estimate(b,s,t,age):
        config=[b,int(s),t,age,m]
        focus=a.g
        ok=(info[:,2]>=.75*info[focus,2])&(info[:,2]<=1.25*info[focus,2])&(np.abs(info[:,3]-info[focus,3])<=7)&(np.abs(info[:,4]-info[focus,4])<=1)
        good=ok&(np.arange(a.n)!=focus)
        counts=[int(x)for x in info[focus]]
        r=ratio(v[:,0],v[:,1:].mean(1));u=ratio(v[:,0:1],v[:,1:])
        coverage.append([*config,*counts,int(good.sum()),int((info[:,2]>0).sum())])
        if b==5 and not s and t=='all' and not age and m=='mass':
            fields='Wwox m_synthesis Gclc Gclm Gss Gpx1 Gsr Glrx Srxn1 Prdx2 Slc25a39 Atp6v1a Slc6a1 m_PV_proxy depth'.split()
            for j in np.flatnonzero(info[:,2]>0):
                allsets.append([a.names[j],int(ok[j]),*[int(x)for x in info[j]],*clear(r[j,[a.genes.index(g) for g in fields]])])
        for h,g in enumerate(a.genes):
            pool=r[good,h];pool=pool[np.isfinite(pool)]
            y=r[focus,h]
            if len(pool)==0 or not np.isfinite(y):continue
            val=(pool<=y).mean()
            one=[*config,g,*counts,*clear(v[focus,:,h]),*clear(u[focus,:,h]),y,len(pool),val,*np.quantile(pool,[.05,.5,.95])]
            if g in ['Wwox','m_synthesis','Gss','Gpx1','Gsr','Glrx','Gclc','Gclm','Slc25a39','Srxn1','Prdx2','Atp6v1a','m_PV_proxy','depth']:sensitivity.append(one)
            if b==5 and not s and t=='all' and not age and m=='mass':observed.append(one)
    print(b,s,t,age,flush=True)
 hdr='bins state basis age weighting gene eligible kept mass mice litters mean_W mean_NT mean_ST vs_NT vs_ST combined others fraction_at_or_below p05 median p95'
 write('biological_reference',hdr,observed)
 write('biological_stress',hdr,sensitivity)
 write('guide_coverage','bins state basis age weighting eligible kept mass mice litters others measured',coverage)
 write('guide_benchmark','target within_support eligible kept weight mice litters '+' '.join(fields),allsets)
if __name__=='__main__':main(Path(sys.argv[1]))
