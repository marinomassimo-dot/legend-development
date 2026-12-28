"""Cross-check cortical editing observations against a different P17 hippocampal model.
Run from the repository root with public cache (see preservation.sha256), reads folder and output folder.
"""
from pathlib import Path
import sys,csv,itertools
import numpy as np
from collections import defaultdict
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root),str(root.parent/'axonal_reserve_20261225')]
import astrostate
from preservation import inputs,effect
cache,reads,out=map(Path,sys.argv[1:4])
out.mkdir(parents=True,exist_ok=True)
def write(name,header,rows):
    with (out/('sub_'+name+'.tsv')).open('w') as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n')
        wr.writerow(header.split())
        for row in rows:wr.writerow([round(float(x),6) if isinstance(x,(float,np.floating)) else x for x in row])
def read(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
obs=[];detail=[]
sets=[]
for suf in ['reads','second']:
    path=reads/('editing_'+suf+'.tsv')
    if not path.exists():continue
    lib=read(path)
    assert [list(t.values())[:5] for t in lib]==[list(t.values())[:5] for t in read(root/('ig1_'+suf+'.tsv'))]
    sets.append((suf,lib))
if len(sets)==2:sets.append(('combined',sets[0][1]+sets[1][1]))
for label,rows in sets:
    names=sorted({r['group'] for r in rows})
    assert len(names)==10
    k=np.array(['P47T' in s for s in names]);sex=np.array(['_M' in s for s in names])
    assert k.sum()==5
    def count(site,base):
        return np.array([sum(int(r[y+'_'+base]) for r in rows if r['group']==s for y in site.split()) for s in names])
    z={}
    for site in ['QR','RG_07745','RG_75316','RG_07745 RG_75316']:
        A,C,G,T=[count(site,b) for b in 'ACGT']
        z[site]=(G,G+A)
        for j,s in enumerate(names):detail.append([label,s,site.replace(' ','+'),A[j],C[j],G[j],T[j]])
    z['75316_fraction']=(z['RG_75316'][1],z['RG_07745 RG_75316'][1])
    for site,(n,d) in list(z.items())+[('RG_flip_minus_flop',(None,None))]:
        if n is None:
            f,b=z['RG_07745'];h,t=z['RG_75316']
            n=f*t-h*b
            d=t*b
        pools=[t[m].sum() for m in [~k,k] for t in [n,d]]
        if site=='RG_flip_minus_flop':pools=['NA']*4
        if not (d>0).all():
            obs.append([label,site.replace(' ','+'),*pools,*(['NA']*7)])
            continue
        v=100*n/d
        def mu(b):return np.mean([v[b&(sex==h)].mean() for h in [0,1]])
        diff=mu(k)-mu(~k)
        loo=[mu(k&(np.arange(10)!=i))-mu((~k)&(np.arange(10)!=i)) for i in range(10)]
        groups=[np.flatnonzero(sex==h) for h in [0,1]]
        choices=itertools.product(*(itertools.combinations(g,int(k[g].sum())) for g in groups))
        perms=[np.isin(np.arange(10),p+q) for p,q in choices]
        tail=sum(abs(mu(m)-mu(~m))>=abs(diff)-1e-10 for m in perms)
        obs.append([label,site.replace(' ','+'),*pools,mu(~k),mu(k),diff,min(loo),max(loo),tail,len(perms)])
write('bases','set library site A C G T',detail)
write('editing','set site c_num c_denom k_num k_denom pct_c pct_k diff_pp low_loo high_loo tail n',obs)
targets='CACNG8 CACNG2 CNIH2 GRIA1 GRIA2 GRIA3 GRIA4 ADARB1 ADAR DLG4 SHISA6 NPTN IQSEC2 CAMK2A GRIN1 GRIK2'.split()
labels='DCX SOX11 CALB1 PROX1 WFS1 GRIK4'.split()
astrostate.PANEL=sorted(set(targets+labels+astrostate.PANEL))
r,paths,d,x,a=astrostate.read()
def marks(s):return np.stack([x[g]>0 for g in s.split()],1)
b=marks(r.CLASSES['exc'])
valid=(b.sum(1)>=2)&(d>=500)
for cl,v in r.CLASSES.items():
    if cl!='exc':valid&=marks(v).sum(1)<2
state=np.c_[b,marks('DCX SOX11').any(1),marks('CALB1 PROX1 WFS1 GRIK4')]
tissue={}
for model,xx,genes,ko,sex in inputs(cache):
    if model=='S_HIP':
        for g in targets:
            u=xx[genes.index(g)]
            if min(u)>0:tissue[g]=effect(np.log2(u),ko,sex)[0]
contrasts=[]
for bins in [5,10,20]:
    depth=np.searchsorted(np.quantile(d[valid],np.arange(1,bins)/bins),d)
    for name,p in [('all',valid),('Prox1',x['PROX1']>0),('Wfs1',x['WFS1']>0),('neither',(x['PROX1']+x['WFS1'])==0),('maturing',(x['DCX']+x['SOX11'])>0),('other',(x['DCX']+x['SOX11'])==0)]:
        strata=defaultdict(lambda:[[],[]])
        for i in np.flatnonzero(valid&p):strata[(depth[i],*state[i])][a[i]].append(i)
        pairs=[v for v in strata.values() if all(v)]
        w=[min(map(len,z)) for z in pairs]
        def means(v):return np.array([np.average([v[z[arm]].mean() for z in pairs],weights=w) for arm in [0,1]])
        def fold(v):return v[1]/v[0] if v[0] else np.nan
        for g in targets:
            c=means(x[g]*1.e6/d)
            fraction=means(x[g]>0)
            pooled=means(x[g])/means(d)
            contrasts.append([bins,name,sum(w),g,fold(c),fold(pooled),*fraction,fold(fraction),fold(c)/fold(fraction) if min(fraction)>0 else 'NA',fold(c)/fold(means(x['GRIA1']*1.e6/d)),tissue[g]/tissue['GRIA1'] if g in tissue else 'NA'])
write('profiles','bins group weight gene fold_cpm fold_pooled detected_ctrl detected_ko detection_fold intensity_fold relative_to_Gria1 tissue_relative_to_Gria1',contrasts)
