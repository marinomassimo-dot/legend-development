"""Descriptive conditioning only. A second assay of baseline severity is from the same study."""
from tools_vt import *
import numpy as np,gzip,re
from nuclear_balance import groups,DLX
from collections import Counter,defaultdict
def bulk(files):
    m={}
    with gzip.open(files/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz','rt') as f:
        for x in f:
            if '\ttranscript\t' not in x:continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',x))
            if 'gene_name' in a:m[a['transcript_id']+'.'+a['transcript_version']]=a['gene_name'].upper()
    b=defaultdict(lambda:np.zeros(5))
    with gzip.open(next((files/'geo/GSE158681').glob('*TPM_Table.txt.gz')),'rt')as f:
        rd=csv.reader(f,delimiter='\t')
        assert next(rd)[3:8]==['S_Ctrl_1','S_Ctrl_2','S_KO_1','S_KO_2','S_KO_3']
        for x in rd:
            if x[0] in m:b[m[x[0]]]+=np.array(x[3:8],float)
    return {k:x[2:].mean()/x[:2].mean() for k,x in b.items() if min(x[:2].mean(),x[2:].mean())>0}
def run(path,files):
    b=bulk(files)
    mat=np.load(path)
    z,d,n,arm,span=(mat[g] for g in ('z','d','names','arm','span'));n=list(n);c=Counter(n)
    idx=lambda s:[n.index(g) for g in s.split()]
    calls=lambda s:(z[idx(s)]>0).sum(0)
    allow=~np.any([calls(s)>=2 for k,s in groups.items() if k!='inh'],axis=0)&(d>=500)
    g=allow&(calls('GAD1 GAD2')==2);a=allow&(calls(DLX)>=2)
    sub=z[idx('LHX6 SST VIP')]>0
    early=calls('DCX SOX11 GABRA3 SLC12A2')
    late=calls('SLC12A5 NEFH GABRA1')
    rr=[];bg=[];q=n.index('TBC1D24')
    valid=np.array([c[k]==1 for k in n])&(span>0)
    valid[idx(' '.join(groups.values())+' '+DLX+' TBC1D24 DCX SOX11 GABRA3 SLC12A2 SLC12A5 NEFH GABRA1')]=False
    base=np.array([b.get(k,np.nan) for k in n])
    for name,use in [('GAD',g),('DLX',a),('both',g&a),('GAD_only',g&~a),('DLX_only',a&~g),('union',g|a)]:
      for mode in ('state','maturity','early','joint'):
        bins=np.searchsorted(np.quantile(d[use],np.arange(1,6)/6),d)
        cells=defaultdict(lambda:[[],[]])
        for i in np.flatnonzero(use):
            keys=dict(state=(),maturity=(np.sign(late[i]-early[i]),),early=(bool(early[i]),),joint=(bool(early[i]),bool(late[i])))
            cells[(bins[i],*sub[:,i],*keys[mode])][arm[i]].append(i)
        pairs=[v for v in cells.values() if all(v)]
        if len(pairs)<2:continue
        ww=np.zeros((len(d),2));mass=[]
        for pair in pairs:
            mass.append(min(map(len,pair)))
            for h,p in enumerate(pair):ww[p,h]=mass[-1]/len(p)
        w=ww/sum(mass);use2=np.any(w>0,axis=1)
        zz=z[:,use2]
        x=zz@(w[use2]*1e6/d[use2,None]);f=(zz>0)@w[use2]
        ratio=lambda t:t[1]/t[0] if t[0]>0 else np.nan
        change=ratio(x[q]);omit=[]
        for j,p in enumerate(pairs):
            val=np.array([np.mean(z[q,aa].astype(float)*1.e6/d[aa]) for aa in p])
            omit.append(ratio(x[q]-val*mass[j]/sum(mass)))
        head=[name,mode]
        rr.append([*head,*np.bincount(arm[use],minlength=2),*(ww>0).sum(0),len(pairs),sum(mass),*x[q],change,np.nanmin(omit),np.nanmax(omit),base[q]])
        if np.min(x[q])<=0:continue
        for match in ('control','pooled','pooled_severity'):
            basis=x[:,0] if match=='control' else x.mean(1)
            det=f[:,0] if match=='control' else f.mean(1)
            with np.errstate(divide='ignore',invalid='ignore'):
                ds=np.log2(basis/basis[q])**2+np.log2(det/det[q])**2+np.log2(span/span[q])**2
                if match=='pooled_severity':ds+=np.log2(base/base[q])**2
                ok=valid&np.isfinite(ds)&(x[:,0]>0)
                j=np.where(ok)[0];j=j[np.argsort(ds[j],kind='stable')]
            for count in (25,100):
                ids=j[:count];rat=x[ids,1]/x[ids,0]
                bg.append([*head,match,len(ids),sum(rat<=change),*np.quantile(rat,[.1,.5,.9]),np.sqrt(ds[ids[-1]]),np.nanmedian(base[ids])])
    write('selection','gate mode start_c start_k kept_c kept_k strata mass ctrl_cpm ko_cpm ratio omit_min omit_max bulk_ratio',rr)
    write('selection_background','gate mode match k at_or_below p10 median p90 radius median_bulk',bg)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
