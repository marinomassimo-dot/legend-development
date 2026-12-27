"""Public mosaic. Vitamin transport, recycling and substrate use, as in cycle72."""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle79.sha256')
genes=[l.split()[1][:-4] for l in manifest.read_text().splitlines()]
fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
def meta(k):
    return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
def names(k):return [s for s,n in fields[k]['valCounts']]
tag=meta('gene_target')
target=names('gene_target')
assert target[2:4]==['Non_target','Safe_target']
keep=(meta('region_level2')==names('region_level2').index('Isocortex'))&np.isin(tag,[target.index("Wwox"),2,3])
a=tag[keep]
keys={k:meta(k)[keep] for k in ['source','batch','predicted_group','predicted_subclass']}
subnames=names('predicted_subclass')
sc=np.array([int(n.split()[0]) if n.split()[0].isdigit() else -1 for n in subnames])[keys['predicted_subclass']]
assert 'Pvalb chandelier' in next(n for n in subnames if n.startswith('051 '))
d=meta('numRNAUMIs')[keep].astype(float)
labels,mat=feature_columns(cache,keep,d,genes,manifest.name)
assert labels==genes
info=animals(cache/'media-3.xlsx')
lit=np.array([info[name][0] for name in names('source')])[keys['source']]
from idh1 import weights
from itertools import combinations
kind=meta('neuron_type')[keep]
ww=target.index('Wwox')
glia=np.array([any(i in s for i in ['Oligo','OPC']) for s in subnames])[keys['predicted_subclass']]
classes={'GABA':kind==names('neuron_type').index('GABA'),'Glut':kind==names('neuron_type').index('Glut'),'Lamp5':sc==49,'Pvalb':sc==52,'Sst':sc==53,'OligoOPC':glia,'AstroTE':sc==319}
rows=[]
for label,sel in classes.items():
    if not sel.any():continue
    t=np.where(a[sel]==ww,0,a[sel]-1)
    m={g:v[sel] for g,v in keys.items()}
    for k in (3,5,10):
        _,_,w=weights(t,m,d[sel],k,None)
        use=w>0
        if not use.any():
            print(label,k,'no common support')
            continue
        x=mat[sel][use]
        z=x*1e6/d[sel][use,None]
        lt=lit[sel][use]
        g=t[use]
        mass=w[use]
        def arm(v,mask):
            return np.stack([mass[mask&(g==i)]@v[mask&(g==i)] for i in range(3)])
        def relative(v):
            return np.divide(v[0],v[1:].mean(0),out=np.full(len(genes),np.nan),where=v[1:].mean(0)>0)
        allrows=mass>0
        data=arm(z,allrows)
        contrib=mass.sum()/3
        vals=relative(data)
        presence=relative(arm((x>0).astype(float),allrows))
        omits=np.array([relative(arm(z,lt!=l)) for l in np.unique(lt)])
        for j,gene in enumerate(genes):
            r=omits[:,j]
            r=r[np.isfinite(r)]
            rows.append([label,k,gene,contrib,np.unique(m['source'][use]).size,np.unique(lt).size,
                (g==0).sum(),x[g==0,j].sum(),(x[g==0,j]>0).sum(),*list(data[:,j]/contrib),vals[j],presence[j],
                len(r),min(r,default=np.nan),max(r,default=np.nan)])
save(out/'cycle79_supply.tsv','subset bins gene weight mice litters guide_profiles guide_UMI detected_guide guide_cpm nt_cpm safe_cpm fold detection_fold informative_drops omit_low omit_high',rows)
# Aggregate identification bounds. Tables 1 and 3 of PMID 39280329.
bounds=[]
for label,treat,control in [('C_lower',25,28),('C_adequate',25,22),('E_lower',39,38),('E_adequate',11,12)]:
    for mode,at,ac,bt,bc in [('published_ITT',40,16,40,16),('free_unobserved',40,16,48,20)]:
        x=max(0,at-(50-treat))
        y=max(0,ac-(50-control))
        u=min(treat,bt)
        v=min(control,bc)
        bounds.append([label,mode,treat,control,x,u,y,v,x/treat-v/control,u/treat-y/control])
save(out/'cycle79_bounds.tsv','intake mode active_n control_n a_low a_high c_low c_high RD_low RD_high',bounds)
