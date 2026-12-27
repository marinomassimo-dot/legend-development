"""Public mosaic. Adenosine and salvage contrasts, as in cycle72."""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle92.sha256')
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
classes['other_GABA']=classes['GABA']&(sc!=52)
classes['Pvalb_ChC']=sc==51
controls=[]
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
        if k==5:
            for gene in ['Slc29a1','Slc29a2','Adora1','Nampt','Nmnat2','Nt5e','Adk']:
                j=genes.index(gene)
                for level,unit in [('litter',lt),('mouse',m['source'][use])]:
                    contrasts=np.stack([arm(z,unit==e)[:,j] for e in np.unique(unit)])
                    delta=contrasts[:,0]-contrasts[:,1:].mean(1)
                    controls.append([label,gene,level,len(delta),sum(delta>1e-8),sum(delta<-1e-8),int(np.isclose(delta,0,atol=1e-8).sum()),data[0,j]/data[1,j] if data[1,j]>0 else np.nan,data[0,j]/data[2,j] if data[2,j]>0 else np.nan])
        vals=relative(data)
        presence=relative(arm((x>0).astype(float),allrows))
        omits=np.array([relative(arm(z,lt!=l)) for l in np.unique(lt)])
        for j,gene in enumerate(genes):
            r=omits[:,j]
            r=r[np.isfinite(r)]
            rows.append([label,k,gene,contrib,np.unique(m['source'][use]).size,np.unique(lt).size,
                (g==0).sum(),x[g==0,j].sum(),(x[g==0,j]>0).sum(),*list(data[:,j]/contrib),vals[j],presence[j],
                len(r),min(r,default=np.nan),max(r,default=np.nan)])
save(out/'cycle92_supply.tsv','subset bins gene weight mice litters guide_profiles guide_UMI detected_guide guide_cpm nt_cpm safe_cpm fold detection_fold informative_drops omit_low omit_high',rows)
# Ratios of standardized means estimated in both control types. No imputed zeros.
import csv
with (out/'cycle92_supply.tsv').open() as f:
    tab={(x['subset'],int(x['bins']),x['gene']):x for x in csv.DictReader(f,delimiter='\t')}
ratios=[]
for subset,nb in sorted(set(k[:2] for k in tab)):
    for numerator,denominator in [('Slc29a1','Slc29a2'),('Slc29a1','Nampt'),('Slc29a2','Nampt'),('Adk','Adora1'),('Nt5e','Entpd1'),('Nmnat2','Nampt'),('Slc16a7','Mpc1'),('Ckb','Slc6a8')]:
        u,v=(tab[subset,nb,j] for j in (numerator,denominator))
        with np.errstate(divide='ignore',invalid='ignore'):
            m=np.array([[float(r[j]) for j in ('guide_cpm','nt_cpm','safe_cpm')] for r in (u,v)])
            if (m<=0).any():continue
            ratios.append([subset,nb,numerator,denominator,u['guide_UMI'],v['guide_UMI'],float(u['fold'])/float(v['fold']),*(m[0,0]/m[1,0]/(m[0,1:]/m[1,1:]))])
save(out/'cycle92_contrast.tsv','subset bins numerator denominator numerator_umi denominator_umi relative_combined relative_non_target relative_safe_target',ratios)
save(out/'cycle92_units.tsv','subset gene unit total higher lower tied fold_nt fold_safe',controls)
