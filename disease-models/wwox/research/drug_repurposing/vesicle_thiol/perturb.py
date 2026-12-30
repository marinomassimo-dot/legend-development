"""Common-support perturbation guide comparisons. Biological hierarchy kept, no cellwise significance."""
from tools_vt import *
import numpy as np
from features import glist
from collections import defaultdict,Counter
selected='Wwox Prdx2 Srxn1 Slc25a39 Slc6a1 Gss Glrx3 Atp6v1a Atp6v0a1 Gsr Gclc Gclm Gpx1 Glrx Pgd G6pdx Txn1 Txnrd1 Txnip Prdx1 Prdx3 Sod1 Sod2 Syt2 Syp Gad1 Gad2 Slc32a1'.split()
extra=['Prdx2_Srxn1','Slc25a39_Sdha','Atp6v1a_Syp','Slc6a1_Slc32a1']
def ratio(a,b):
 with np.errstate(divide='ignore',invalid='ignore'):
    v=np.asarray(a)/np.asarray(b)
    return np.where(np.isfinite(v),v,np.nan)
def clear(row):
    return [float(v) if np.isfinite(v) else None for v in row]
def intervals(a):
    ok=np.isfinite(a)
    return [min(a[ok]),max(a[ok])] if any(ok) else [None,None]
class Perturb:
 def __init__(self,cache):
    z=np.load(cache/'three.npz')
    tag=z['tag'];self.arm=np.where(tag==2,1,np.where(tag==3,2,0))
    assert np.unique(z['names'][tag[self.arm==0]]).tolist()==['Wwox']
    self.dep=z['dep'];self.cat=z['cat'];self.mouse=self.cat[:,0];self.lit=z['lit'];self.age=z['age']
    self.sub=z['sub'][self.cat[:,3]]
    self.labels={'PV':z['cx']&(self.sub=='052 Pvalb Gaba'),'SST':z['cx']&(self.sub=='053 Sst Gaba'),'cortex_I':z['cx']&z['inh'],'cortex_E':z['cx']&~z['inh'],'hip_I':~z['cx']&z['inh'],'hip_E':~z['cx']&~z['inh']}
    self.genes=[g for g in glist if g in z]
    self.raw=np.column_stack([z[g] for g in self.genes])
    self.cpm=1e6*self.raw/self.dep[:,None]
    self.maturity=np.mean(np.log1p(self.cpm[:,[self.genes.index(g) for g in ('Kcnc1','Kcnc2','Pvalb')]]/10),axis=1)
    self.js=[self.genes.index(g) for g in selected]
 def pairs(self,site,bins,state=False):
    ii=np.flatnonzero(self.labels[site])
    q=np.searchsorted(np.quantile(self.dep[ii],np.arange(1,bins)/bins),self.dep[ii])
    st=np.column_stack([self.cat[ii],q])
    if state:
        assert site=='PV'
        sc=self.maturity[ii]
        st=np.column_stack([st,np.searchsorted(np.quantile(sc,[1/3,2/3]),sc)])
    keys,ic=np.unique(st,axis=0,return_inverse=True)
    by=defaultdict(lambda:[[],[],[]])
    for i,k in zip(ii,ic.ravel()):
        by[k][self.arm[i]].append(i)
    for k in sorted(by):
        groups=by[k];w=min(map(len,groups))
        if w:yield keys[k],w,[np.array(g)for g in groups]
 def weighted(self,site,bins,state=False,include=None):
    rows=[];idsets=[[],[],[]]
    for key,w,ix in self.pairs(site,bins,state):
        if include and not include(w,ix):continue
        row=[*key,w,self.lit[ix[0][0]],self.age[ix[0][0]]]
        for j,h in enumerate(ix):
            assert (self.mouse[h]==key[0]).all()
            idsets[j].extend(h)
        rows.append((key[0],self.lit[ix[0][0]],self.age[ix[0][0]],w,[self.cpm[h].mean(0) for h in ix], [self.dep[h].mean()for h in ix]))
    return rows,idsets
def pack(rows):
    by=defaultdict(list);lookup={}
    for m,l,a,w,y,b in rows:
        by[m].append((w,np.array(y)))
        assert lookup.setdefault(m,(l,a))==(l,a)
    mat=[];mice=sorted(by);weights=[]
    for m in mice:
        w,y=zip(*by[m]);mat.append(np.average(y,axis=0,weights=w));weights.append(sum(w))
    ll=np.array([lookup[m][0]for m in mice])
    return np.array(mice),ll,np.array(weights),np.stack(mat)
def expr(z,gs):
    def ix(g):return gs.index(g)
    return np.concatenate([z,np.stack([ratio(z[...,ix(a)],z[...,ix(b)])for a,b in (s.split('_')for s in extra)],-1)],-1)
def fold(z,gs):
    a=expr(z,gs)
    return ratio(a[...,0:1,:],a[...,1:,:])
def main(cache):
 p=Perturb(cache);output=[];coverage=[];record=[];pts={}
 for site,mask in p.labels.items():
    for bins,state in [(5,False),(1,False),(10,False)]+([(5,True)]if site=='PV'else[]):
        rows,idx=p.weighted(site,bins,state)
        if not rows:continue
        m,ll,w,y=pack(rows);ls=np.unique(ll);pts[site,bins,state]=(m,ll,w,y)
        d=np.average(y,axis=0,weights=w);by_lit=np.stack([y[ll==h].mean(0)for h in ls])
        for ai in range(3):
            base=np.flatnonzero(mask&(p.arm==ai));v=idx[ai]
            coverage.append([site,bins,int(state),ai,len(base),len(v),len(m),len(ls),len(rows),sum(w),sum(p.age[v]==37),sum(p.age[v]==42),np.median(p.dep[v]),np.average([r[5][ai]for r in rows],weights=[r[3]for r in rows])])
        for run,means in [('mass',d),('mouse',y.mean(0)),('litter',by_lit.mean(0))]:
            f=fold(means,p.genes);a=expr(means,p.genes)
            loo=np.stack([fold((np.average(y[ll!=h],weights=w[ll!=h],axis=0) if run=='mass' else y[ll!=h].mean(0) if run=='mouse' else by_lit[ls!=h].mean(0)),p.genes)for h in ls])
            for i,g in enumerate(p.genes+extra):
                if (state or bins!=5 or run!='mass')and g not in selected+extra:continue
                output.append([site,bins,int(state),run,g,*clear(a[:,i]),*clear(f[:,i]),*intervals(loo[:,0,i]),*intervals(loo[:,1,i])])
        if bins==5 and not state:
            for ai,z in enumerate(idx):
                for i,g in enumerate(p.genes):
                    val=p.raw[z,i]
                    record.append([site,ai,g,len(val),sum(val>0),int(val.sum()),len(set(p.mouse[z][val>0])),len(set(p.lit[z][val>0]))])
 write('matched_coverage','subset depth state arm eligible retained mice litters strata shared_mass P37 P42 median_UMI balanced_mean_UMI',coverage)
 write('matched_support','subset arm gene profiles positive sum_UMI positive_mice positive_litters',record)
 write('matched_effects','subset depth state method feature W NT ST W_over_NT W_over_ST omit_NT_min omit_NT_max omit_ST_min omit_ST_max',output)
if __name__=='__main__':main(Path(sys.argv[1]))
