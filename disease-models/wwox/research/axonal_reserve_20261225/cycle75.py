"""Public Wwox mosaic GSH, reductant supply and cell identity. Same arguments as cycle72."""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle75.sha256')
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
save(out/'cycle75_supply.tsv','subset bins gene weight mice litters guide_profiles guide_UMI detected_guide guide_cpm nt_cpm safe_cpm fold detection_fold informative_drops omit_low omit_high',rows)
# Check sensitivity to cell identity and count distribution using the same profile indices.
# The transporter and enzyme panels are descriptive. No flux direction follows.
sets={'synthesis':['Gclc','Gclm','Gss'],'reduction':['Gsr'],'ppp':['G6pdx','Pgd'],'cytosol':['Idh1','Me1'],'cytkinase':['Nadk'],'mitokinase':['Nadk2'],'matrix':['Nnt','Idh2'],'interneuron':['Gad1','Gad2','Slc32a1'],'identity':['Pvalb','Kcnc1','Kcnc2'],'glycolysis':['Pkm','Pfkp']}
take=sc==52
idx=np.flatnonzero(take)
t=np.where(a[take]==ww,0,a[take]-1)
m={g:v[take] for g,v in keys.items()}
lt=lit[take]
v=mat[take]
h=d[take]
cpm=v*1e6/h[:,None]
rows=[]
rng=np.random.default_rng(20261227)
for bins in (5,3,10):
    k,counts,w=weights(t,m,h,bins,None)
    ids=[genes.index(g) for g in ['Pvalb','Kcnc1','Kcnc2']]
    for name,q in [('base',w),('pv_detect',v[:,ids[0]]>0),('kv_detect',v[:,ids[1:]].sum(1)>0),('both',(v[:,ids[0]]>0)&(v[:,ids[1:]].sum(1)>0))]:
        if name=='base':
            mass=w
        else:
            sub=2*k+q.astype(int)
            n=np.bincount(sub*3+t,minlength=3*(sub.max()+1)).reshape(-1,3)
            mass=n.min(1)[sub]/n[sub,t]
        mask=mass>0
        labs=np.unique(lt[mask])
        if len(labs)<2:continue
        reps=rng.multinomial(len(labs),np.ones(len(labs))/len(labs),size=20000)
        for tag,z in [('cpm',cpm),('presence',(v>0).astype(float))]:
            block=np.zeros((len(labs),3,z.shape[1]))
            np.add.at(block,(np.searchsorted(labs,lt[mask]),t[mask]),mass[mask,None]*z[mask])
            draws=np.einsum('br,rmg->bmg',np.vstack([np.ones(len(labs)),reps]),block)
            with np.errstate(divide='ignore',invalid='ignore'):
                folds=draws[:,0]/draws[:,1:].mean(1)
                values={key:np.prod(folds[:,[genes.index(g) for g in nameset]],axis=1)**(1/len(nameset)) for key,nameset in sets.items()}
                for key in ['ppp','cytosol','matrix','synthesis','interneuron','identity']:
                    values[key+'_over_Gsr']=values[key]/values['reduction']
                for key in ['interneuron','identity','glycolysis']:
                    values['synthesis_over_'+key]=values['synthesis']/values[key]
            for key,number in values.items():
                ok=number[1:][np.isfinite(number[1:])&(number[1:]>0)]
                quant=np.quantile(ok,[.025,.975]) if len(ok)>0 else [np.nan]*2
                rows.append([bins,name,tag,key,mass.sum()/3,len(labs),number[0],len(ok),*quant])
save(out/'cycle75_modules.tsv','bins control estimator set weight litters ratio finite_positive q025 q975',rows)
