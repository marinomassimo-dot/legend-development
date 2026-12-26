"""Public P17 pooled nuclei. Separate shift in recovered UMI mass from within-group change."""
from pathlib import Path
import numpy as np
from pv_transfer import save
import astrostate,sys
genes='ACAN BCAN HAPLN1 HAPLN4 VCAN TNR ADAMTS4 ADAMTS5 MMP9 TIMP1 KCNC1 KCNC2 GRIA1 GRIA4 SLC38A1 SLC38A2 SLC38A3 SLC38A5 GLS GLUL'.split()
extra='PDGFRA CSPG4 OLIG1 OLIG2 SOX10 PLP1 MOG MYRF MAG CNP GFAP FGFR3 HEPACAM SOX9'.split()
astrostate.PANEL=sorted(set(astrostate.PANEL+genes+extra))
r,paths,d,x,a=astrostate.read()
out=Path(sys.argv[1])
def hits(s):
    return sum((x[g]>0).astype(int) for g in s.split())
rows=[]
sums=[]
for spec in ['ordinary','lineage','alternative','depth']:
    use=d>=(1000 if spec=='depth' else 500)
    kinds=dict(r.CLASSES)
    if spec!='ordinary':
        kinds['oligo']='OLIG1 OLIG2 SOX10'
        if spec=='alternative':
            kinds['astro']='FGFR3 HEPACAM SOX9 ALDH1L1'
    gates={k:hits(s)>=2 for k,s in kinds.items()}
    co=sum(v.astype(int) for v in gates.values())
    grp=np.where(co>1,'mixed','other').astype('U12')
    for k,v in gates.items():
        grp[(co==1)&v]=k
    if spec!='ordinary':
        lineage=grp=='oligo'
        early=hits('PDGFRA CSPG4')>=1
        late=hits('MYRF MOG MAG CNP')>=2
        grp[lineage&early&~late]='precursor'
        grp[lineage&late&~early]='late'
        grp[lineage&early&late]='transition'
    labels=sorted(set(grp[use]))
    for g in genes:
        if g not in x:continue
        totals=np.array([d[use&(a==i)].sum() for i in [0,1]])
        totalx=np.array([x[g][use&(a==i)].sum() for i in [0,1]])
        base=totalx/totals*1e6
        mix=within=overlap=0.
        for k in labels:
            masks=[use&(a==i)&(grp==k) for i in [0,1]]
            n=np.array([m.sum() for m in masks])
            mass=np.array([d[m].sum() for m in masks])
            count=np.array([x[g][m].sum() for m in masks])
            share=mass/totals
            rate=np.divide(count*1e6,mass,out=np.zeros(2),where=mass>0)
            if min(n):
                comp=(share[1]-share[0])*rate.mean()
                cond=share.mean()*(rate[1]-rate[0])
                mix+=comp
                within+=cond
            else:
                overlap+=np.diff(rate*share)[0]
                comp=cond='NA'
            rows.append([spec,g,k,*n,*mass,*count,*rate,comp,cond])
        assert abs(mix+within+overlap-np.diff(base)[0])<1e-7
        sums.append([spec,g,*totalx,*base,base[1]/base[0] if base[0] else 'NA',mix,within,overlap])
save(out/'cycle57_groups.tsv','gates gene population ctrl_n loss_n ctrl_mass loss_mass ctrl_gene loss_gene ctrl_cpm loss_cpm mix within',rows)
save(out/'cycle57_effects.tsv','gates gene ctrl_gene loss_gene ctrl_cpm loss_cpm ratio mix within unsupported',sums)
# Check robustness within comparable marker signatures and UMI bands.
match=[]
for name,markers in [('astro',r.CLASSES['astro']),('astro_alt','FGFR3 HEPACAM SOX9 ALDH1L1'),('inh',r.CLASSES['inh']),('exc',r.CLASSES['exc'])]:
    group=name.split('_')[0]
    features=np.stack([x[g]>0 for g in markers.split()],1)
    exclude=np.logical_or.reduce([hits(s)>=2 for k,s in r.CLASSES.items() if k!=group])
    for degree in (2,3):
        keep=(features.sum(1)>=degree)&~exclude&(d>=500)
        di=d[keep]
        arm=a[keep]
        for bins in (5,10,20):
            band=np.searchsorted(np.quantile(di,np.arange(1,bins)/bins),di,side='right')
            state=np.c_[band,features[keep]]
            if group=='astro':
                state=np.c_[state,hits('VIM FABP7 HES5 SOX2')[keep]>=2,hits('KCNJ10 GJB6 SLC1A2 SLC4A4')[keep]>=2,hits('GFAP SERPINA3N VIM LCN2 C3')[keep]>=1]
            _,idx=np.unique(state,return_inverse=True,axis=0)
            counts=np.bincount(idx*2+arm,minlength=(idx.max()+1)*2).reshape(-1,2)
            wt=counts.min(1)[idx]/counts[idx,arm]
            for gene in ['BCAN','ACAN','HAPLN1','SLC38A1','SLC38A3','GLS']:
                z=x[gene][keep]
                raw=np.bincount(arm,weights=z*(wt>0))
                avg=np.bincount(arm,weights=z*wt*1e6/di)/counts.min(1).sum()
                match.append([name,degree,bins,counts.min(1).sum(),*raw,gene,*avg,avg[1]/avg[0] if avg[0] else 'NA'])
save(out/'cycle57_matched.tsv','group degree bins weight ctrl_umi loss_umi gene ctrl_cpm loss_cpm ratio',match)
