"""Receptor shift relative to glial modules and matched capture controls, no nuclear p-value."""
from tools_vt import *
import carrier,numpy as np
from collections import Counter,defaultdict
from nuclear_balance import gate
mods=dict(core='AQP4 ALDH1L1 SLC1A3 GLUL',home='ATP1A2 SLC1A2 KCNJ10 SLC4A4',response='GFAP VIM C3 SERPINA3N',independent='SOX9 GJA1 SLC6A11 NDRG2')
def bulk(root):
    out=[]
    for name,labs,g,tr,wt,loss in carrier.data(root):
        m=[l for l,k in enumerate(labs) if k.startswith(wt)]
        r=[l for l,k in enumerate(labs) if k.startswith(loss)]
        allj=m+r; j=np.arange(len(allj)); b=j<len(m)
        for t in ['PPARA','ATP6V0E','ATP6V0E1']:
            if t not in g or min(g[t][allj])<=0:continue
            for mod,line in mods.items():
                valid=[s for s in line.split() if s in g and min(g[s][allj])>0]
                if len(valid)<2:continue
                Y=np.log2(g[t][allj])-np.mean([np.log2(g[s][allj])for s in valid],0)
                def estimate(e):
                    return 2**(Y[~b&e].mean()-Y[b&e].mean())
                sub=[estimate(j!=u)for u in j]
                out.append([name,t,mod,','.join(valid),len(m),len(r),estimate(j>=0),min(sub),max(sub)])
    write('glial_bulk','source target ref genes ctrl loss ratio lo hi',out)
def nuclei(inp):
    f=np.load(inp)
    z,d,nm,arm,span=[f[i]for i in ('z','d','names','arm','span')]
    c=Counter(nm); nm=list(nm)
    idx=lambda s:[nm.index(g) for g in s.split()if c[g]==1]
    pool=np.array([(c[t]==1 and t not in set((' '.join(mods.values())).split()))for t in nm])&(span>0)
    out=[];joint=[]
    for row,w in gate(z,d,nm,arm):
        if row[0]!='astro':continue
        use=np.flatnonzero(w.sum(1)>0)
        dep=np.searchsorted(np.quantile(d[use],np.arange(1,6)/6),d)
        for mode,markers in [('depth',''),('response',mods['response']),('home',mods['home']),('core_response',mods['core']+' '+mods['response']),('alternative',mods['independent'])]:
            strata=defaultdict(lambda:[[],[]])
            for i in use:
                strata[dep[i],tuple(z[idx(markers),i]>0)][arm[i]].append(i)
            keep=[p for p in strata.values()if all(p)]
            total=sum(min(map(len,p))for p in keep)
            weight=np.zeros_like(w)
            for p in keep:
                for a,items in enumerate(p):weight[items,a]=min(map(len,p))/len(items)/total
            assert np.allclose(weight.sum(0),1.)
            if not markers:assert np.allclose(weight,w)
            mask=weight.sum(1)>0
            x=z[:,mask];a=weight[mask];dp=d[mask]
            m=x@(a*1e6/dp[:,None]);h=(x>0)@a
            prefix=[row[1],mode,*np.sum(a>0,0),total]
            for t in ['PPARA','ATP6V0E','PPARG','PPARD','TFEB']:
                k=nm.index(t)
                if min(m[k])<=0:continue
                rat=m[k,1]/m[k,0]
                for src in ('pooled','control'):
                    level=m.mean(1) if src=='pooled'else m[:,0]
                    det=h.mean(1) if src=='pooled'else h[:,0]
                    valid=pool&(level>0)&(det>0)
                    valid[k]=False
                    pos=np.flatnonzero(valid)
                    L=np.column_stack([level,det,span])
                    dis=(np.log(L[pos]/L[k])**2).sum(1)
                    ids=pos[np.argsort(dis,kind='stable')[:200]]
                    below=(m[ids,1]<=m[ids,0]*rat)
                    out.append([*prefix,t,*m[k],*h[k],rat,src,len(ids),below.sum(),(m[ids,0]==0).sum()])
            i,j=idx('PPARA ATP6V0E')
            for g in range(2):
                use_g=a[:,g]>0
                both=(x[i]>0)&(x[j]>0)
                joint.append([*prefix,g,(x[i,use_g]>0).sum(),(x[j,use_g]>0).sum(),both[use_g].sum(),both@a[:,g],sum(min(map(len,p))/total*(z[i,p[g]]>0).mean()*(z[j,p[g]]>0).mean() for p in keep)])
    write('glial_match','depth match ctrl loss mass gene ctrlCPM lossCPM ctrlDetect lossDetect ratio source n_nearest n_at_or_below zero_ctrl',out)
    write('glial_pairs','depth match ctrl loss mass arm receptor target both jointRate expectedWithinStrata',joint)
if __name__=='__main__':nuclei(Path(sys.argv[1]));bulk(Path(sys.argv[2]))
