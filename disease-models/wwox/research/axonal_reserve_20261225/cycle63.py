"""Public cross-population descriptive audit of major ion handling routes. No causal inference."""
import gzip,json,sys
from pathlib import Path
import numpy as np
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
from fetch import get
from idh1 import weights
import astrostate
cache,out=map(Path,sys.argv[1:3])
manifest=Path(__file__).with_suffix('.sha256')
genes=[l.split()[1][:-4] for l in manifest.read_text().splitlines()]
index=json.loads((cache/'index.json').read_text())
for g in genes:get(cache,g+'.bin','exprMatrix.bin',index[g])
fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
def read(f):
    return np.frombuffer(gzip.decompress((cache/(f+'.gz')).read_bytes()),fields[f]['arrType'].lower())
def names(f):return [s for s,n in fields[f]['valCounts']]
def match(f,s):return read(f)==names(f).index(s)
groups=['Wwox','Non_target','Safe_target']
tags=np.stack([match('gene_target',g) for g in groups])
exc=match('neuron_type','Glut')
pv=match('predicted_subclass','052 Pvalb Gaba')&match('neuron_type','GABA')
take=tags.any(0)&(exc|pv)&match('region_level2','Isocortex')
m={k:read(k)[take] for k in ('numRNAUMIs','batch','source','predicted_group','predicted_subclass')}
d=m['numRNAUMIs'].astype(float)
a=tags[:,take].argmax(0)
info=animals(cache/'media-3.xlsx')
lit=np.array([info[name][0] for name in names('source')])[m['source']]
age=np.array([info[name][2] for name in names('source')])[m['source']]
labels,mat=feature_columns(cache,take,d,genes,manifest.name)
assert labels==genes
rows=[]
def div(a,b):return a/b if b>0 else 'NA'
for name,sel in [('PV',pv[take]),('E',exc[take])]:
    arm=a[sel]
    z=mat[sel]
    y=z*1e6/d[sel,None]
    fam=lit[sel]
    days=age[sel]
    mouse=m['source'][sel]
    for k in [3,5,10]:
        _,_,w=weights(arm,{key:val[sel] for key,val in m.items()},d[sel],k,None)
        for day in [-1,*sorted(set(days))]:
            ww=w if day<0 else w*(days==day)
            if not ww.sum():continue
            w0=ww[arm==0].sum()
            assert np.allclose(np.bincount(arm,weights=ww),w0)
            def arms(v):
                return np.stack([v[arm==j].sum(0) for j in range(3)])
            raw=arms(z*(ww>0)[:,None])
            val=arms(y*ww[:,None])/w0
            litters=np.unique(fam[ww>0])
            L=np.stack([arms(y*(ww*(fam==l))[:,None])/(ww[(fam==l)&(arm==0)].sum()) for l in litters])
            pool=L.mean(0)
            for i,g in enumerate(genes):
                x,b,c=val[:,i]
                rows.append([name,k,day,g,len(litters),len(set(mouse[ww>0])),w0,*raw[:,i],div(x,b),div(x,c),div(2*x,b+c),div(2*pool[0,i],pool[1,i]+pool[2,i]),int((2*L[:,0,i]>L[:,1,i]+L[:,2,i]).sum())])
save(out/'cycle63_age.tsv','gate bins day_or_allMinus1 gene litters mice weight guide_umi nt_umi safe_umi vs_nt vs_safe vs_mean equal_litter litters_above',rows)
panel=[g.upper() for g in genes]
extra='PROX1 WFS1 GRIK4 DCX SOX11 CALB1 PDGFRA CSPG4 OLIG1 OLIG2 SOX10'.split()
astrostate.PANEL=sorted(set(astrostate.PANEL+panel+extra))
r,paths,d,x,a=astrostate.read()
def hits(s):return sum((x[g]>0).astype(int) for g in s.split())
keys=dict(r.CLASSES)
keys['oligo']='OLIG1 OLIG2 SOX10'
gates={k:hits(s)>=2 for k,s in keys.items()}
ng=sum(v.astype(int) for v in gates.values())
rows=[]
for name in ['exc','inh']:
    for need in [2,3]:
        use=(hits(keys[name])>=need)&(ng==1)&(d>=500)
        arm=a[use]
        flags=[x[g][use]>0 for g in keys[name].split()]
        if name=='exc':flags.extend([hits(s)[use]>0 for s in ['PROX1','WFS1','GRIK4','DCX SOX11','CALB1']])
        else:flags.append(x['PVALB'][use]>0)
        for bins in [5,10,20]:
            level=np.searchsorted(np.quantile(d[use],np.arange(1,bins)/bins),d[use],side='right')
            k=np.unique(np.column_stack([level,*flags]),axis=0,return_inverse=True)[1].ravel()
            sizes=np.bincount(k*2+arm,minlength=2*(max(k)+1)).reshape(-1,2)
            wt=sizes.min(1)[k]/sizes[k,arm]
            if not wt.sum():continue
            for g in panel:
                if g not in x:continue
                z=x[g][use]
                raw=np.bincount(arm,weights=z*(wt>0))
                b=np.bincount(arm,weights=wt*z*1e6/d[use])
                tot=np.bincount(arm,weights=wt*z)
                depth=np.bincount(arm,weights=wt*d[use])
                rows.append([name,need,bins,g,wt.sum()/2,*raw,div(b[1],b[0]),div(tot[1]/depth[1],tot[0]/depth[0])])
save(out/'cycle63_state.tsv','gate min_hits bins gene weight wt_umi ko_umi ratio_mean_cpm ratio_pooled',rows)
