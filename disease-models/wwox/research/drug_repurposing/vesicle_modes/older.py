"""Animal-blocked sensitivity in a hypomorph, no region as an extra subject."""
from tools_vt import *
import numpy as np,gzip
from collections import Counter
from itertools import product,combinations
def run(base):
    def inp(key):
        with gzip.open(next(base.glob('GSE215425_'+key+'*.gz')),'rt')as f:return list(csv.reader(f,delimiter='\t'))
    rows=inp('processed');col=rows[0][2:]
    assert sorted(col)==sorted(next(r[1:]for r in inp('series')if r[:1]==['!Sample_title']))
    sym=[r[1] for r in rows[1:]];m=Counter(sym)
    data=np.array([r[2:]for r in rows[1:]],float)
    by={g:v for g,v in zip(sym,data) if m[g]==1}
    names=['Tbc1d24','Meak7','Oxr1','Ncoa7','Clcn3','Clcn4','Vps18','Vps39','Rab7','Rab35','Synj1','Srrm3','Srrm4','Atp6v1h','Atp6v1a','Slc16a7','Oxct1','Wwox']
    modules=dict(ves='Syp Sv2a Vamp2 Syn1',inh='Gad1 Gad2 Slc32a1',glial='Gfap Aif1',neuronal='Rbfox3 Snap25 Syt1',late='Gabra1 Slc12a5 Nefh',early='Dcx Sox11 Slc12a2 Gabra3')
    by.update({k:sum(by[i]for i in l.split())for k,l in modules.items()})
    out=[];qc=[];areas={}
    for region in ('HPC','PFC','CTX','CB'):
        use=np.array([n.startswith(region+'_')for n in col])
        animal=[n.split('_')[-1] for n in np.array(col)[use]]
        assert len(animal)==len(set(animal))
        y=np.array(['P47T/P47T' in n for n in np.array(col)[use]])
        sex=np.array([k.startswith('M') for k in animal])
        assert all(((by[g]>by['Xist'])[use]==sex).all() for g in ('Kdm5d','Ddx3y'))
        z=data[:,use];l=np.log2(z[z.min(1)>0])
        shift=np.median(l-l.mean(1,keepdims=True),axis=0)
        areas[region]=(animal,y,sex,shift,use)
    for region in ['HPC','PFC','CTX','CB','joint']:
        animal,y,sex,shift,use=areas[region if region!='joint' else 'HPC']
        sites=['HPC','PFC','CTX']if region=='joint' else [region]
        assert all(areas[t][0]==animal and np.array_equal(areas[t][1],y)for t in sites)
        blocks=[np.where(sex==h)[0]for h in (True,False)]
        perms=[np.isin(np.arange(len(y)),a+b)for a,b in product(*(combinations(k,sum(y[k]))for k in blocks))]
        def effect(s,sel=y,drop=-1):
            def delta(k):
                j=k[k!=drop]
                return s[j[sel[j]]].mean()-s[j[~sel[j]]].mean()
            return np.array([delta(k)for k in blocks])
        for g in names+list(modules):
            if g not in by or any(min(by[g][areas[t][4]])<=0 for t in sites):
                qc.append([region,g,m[g],'missing_or_zero'])
                continue
            for den in (['median','ves','neuronal','inh'] if g=='Tbc1d24'else ['median','ves']):
                if g==den:continue
                x=np.mean([np.log2(by[g][u])-(s if den=='median' else np.log2(by[den][u]))for _,_,_,s,u in (areas[t]for t in sites)],axis=0)
                v=effect(x);mid=v.mean()
                null=[effect(x,sel).mean() for sel in perms]
                loo=[effect(x,drop=i).mean() for i in range(len(x)) if not any((y[k]==y[i]).sum()==1 and i in k for k in blocks)]
                out.append([region,g,den,sum(~y),sum(y),*2**v,2**mid,len(loo),2**min(loo),2**max(loo),sum(r<=mid+1e-10 for r in null),sum(r>=mid-1e-10 for r in null),len(null)])
    write('older','area gene ref C K male female ratio omissions min max left right assignments',out)
    write('older_absent','area gene records reason',qc)
if __name__=='__main__':run(Path(sys.argv[1])/'deepening_downloads/gse215425')
