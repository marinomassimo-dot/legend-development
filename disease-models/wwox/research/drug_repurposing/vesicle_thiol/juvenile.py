"""One P17 hippocampal pool per genotype. Report molecules before any comparison of signs."""
from tools_vt import *
import numpy as np
from nuclear_balance import gate,groups,DLX
from collections import defaultdict
def bins(z,d,names,arm):
    def npres(s):return (z[[names.index(g) for g in s.upper().split()]]>0).sum(0)
    unmixed=~np.any([npres(x)>=2 for k,x in groups.items() if k!='inh'],axis=0)
    inh=((npres(DLX)>=2)|(npres('Gad1 Gad2 Slc32a1')>=2))&unmixed
    nonsst=npres('Sst Vip')==0
    fast=npres('Kcnc1 Kcnc2 Syt2')
    lh=npres('Lhx6')>0
    for name,q in [('Pvalb',npres('Pvalb')>0),('fast',fast>=1),('fast2',fast>=2),
                   ('MGE_like',lh&nonsst),('fast_MGE',lh&nonsst&(fast>0)),('Sst',npres('Sst')>0)]:
        for floor in (500,2000):
            ok=q&inh&(d>=floor)
            if ok.sum()==0:continue
            for b in (1,6):
                a=np.searchsorted(np.quantile(d[ok],np.arange(1,b)/b),d)
                w=np.zeros((len(d),2))
                for k in range(b):
                    v=np.column_stack([ok&(a==k)&(arm==g) for g in (0,1)])
                    n=v.sum(0)
                    if n.min():w+=n.min()*v/n
                mass=round(w[:,0].sum())
                if mass:yield [name,floor,'raw' if b==1 else 'depth',*(w>0).sum(0),mass],w/mass
def main(cache):
 a=np.load(cache/'nuclear.npz')
 z,d,names,arm=(a[g]for g in ('z','d','names','arm'));names=list(names)
 v={}
 for g in 'Gclc Gclm Gss Gpx1 Gpx4 Gsr Prdx2 Srxn1 Slc25a39 Atp6v1a Atp6v0a1 Wwox Pvalb Kcnc1 Kcnc2 Syt2 Gad1 Gad2 Slc32a1 Slc6a1 Syp Snap25'.split():
    assert names.count(g.upper())==1,g
    v[g]=z[names.index(g.upper())].astype(float)
 v['synthesis']=v['Gclc']+v['Gclm']+v['Gss']
 v['without_Gclc']=v['Gclm']+v['Gss']
 v['without_Gss']=v['Gclm']+v['Gclc']
 v['without_Gclm']=v['Gclc']+v['Gss']
 v['synthesis_and_Gpx1']=((v['synthesis']>0)&(v['Gpx1']>0)).astype(float)
 rows=[];cov=[]
 total=(arm[:,None]==np.arange(2)).astype(float)
 full=[(['pool',0,'raw',*total.sum(0).astype(int),int(total.sum(0).min())],total/total.sum(0))]
 for info,w in [*full,*gate(z,d,names,arm),*bins(z,d,names,arm)]:
    sel=(w>0);n=sel.sum(0)
    for k,m in v.items():
        events=(m>0)@w
        cpm=(1e6*m/d)@w
        conditional=[r/h if h else None for r,h in zip(cpm,events)]
        fold=cpm[1]/cpm[0] if cpm[0] else None
        rows.append([*info,k,*(m@sel).astype(int),*((m>0).astype(int)@sel),*events,*conditional,*cpm,fold])
    s,g,b=[(v[h]@sel).astype(int)for h in ('synthesis','Gpx1','synthesis_and_Gpx1')]
    cov.append([*info,*(d@w),*s,*g,*b,int(info[-1]>=20 and min(s)>=20 and min(g)>=10)])
 hdr='gate floor match ctrl KO mass '
 write('juvenile_coverage',hdr+'depth_C depth_K syn_C syn_K GPX_C GPX_K double_C double_K descriptive_floor',cov)
 write('juvenile_redox',hdr+'gene umi_C umi_K positive_C positive_K detection_C detection_K positive_cpm_C positive_cpm_K cpm_C cpm_K ratio',rows)
if __name__=='__main__':main(Path(sys.argv[1]))
