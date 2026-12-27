"""Public mosaic. Nuclear-encoded mitochondrial controls and paired cell class estimates. Arguments as in cycle72."""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle76.sha256')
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
classes={'Pvalb':sc==52,'Sst':sc==53,'Lamp5':sc==49,'OtherGABA':(sc!=52)&(kind==names('neuron_type').index('GABA')),'Glut':kind==names('neuron_type').index('Glut')}
groups={'tca':['Mdh2','Ogdh','Sdha','Ndufs1'],'outer':['Vdac1','Tomm20'],'resp':['Sdhb','Uqcrc2','Atp5a1','Cox5a'],'matrix':['Nnt','Idh2'],'synthesis':['Gclc','Gclm','Gss']}
genes_of_interest='Nnt Idh2 Me3 Nadk2 Gsr Txnrd2 Prdx3 Gclc Gclm Gss Idh1 Pgd Mpc1 G6pdx Sirt3 Slc25a51 Slc25a1 Mpc2 Tfam Pdha1 Gls Glul Got2 Glud1 Gpt2 Gls2 Slc1a1 Slc6a8 Ckmt1 Ckb Txn2 Gpx1'.split()
rows=[]
paired=[]
rng=np.random.default_rng(20261227)
lt=np.array([info[name][0] for name in names('source')])
def estimate(tbl):
    with np.errstate(divide='ignore',invalid='ignore'):
        v=tbl[...,0,:]/tbl[...,1:,:].mean(-2)
        out={g:v[...,genes.index(g)] for g in genes_of_interest}
        for key,gs in groups.items():
            out[key]=np.prod(v[...,[genes.index(g) for g in gs]],axis=-1)**(1/len(gs))
        for g in ['Nnt','Idh2','Nadk2','Sirt3','Slc25a51','matrix','Mpc1','Prdx3','Txnrd2']:
            for ref in ('tca','outer','resp'):out[g+'_vs_'+ref]=out[g]/out[ref]
        out['synth_vs_Gsr']=out['synthesis']/out['Gsr']
    return out
for bins in (5,3,10):
    data={}
    for cl,sel in classes.items():
        t=np.where(a[sel]==ww,0,a[sel]-1)
        m={g:v[sel] for g,v in keys.items()}
        _,_,w=weights(t,m,d[sel],bins,None)
        y=mat[sel]
        z=y*1e6/d[sel,None]
        block=np.zeros((len(lt),3,3*len(genes)+1))
        np.add.at(block,(m['source'],t),w[:,None]*np.column_stack([z,y,y>0,np.ones(len(y))]))
        assert np.allclose(block[:,:, -1],block[:,0,-1,None])
        data[cl]=block
        for pos,scale in enumerate(('cpm','count','presence')):
            b=block[:,:,pos*len(genes):(pos+1)*len(genes)]
            stat=estimate(b.sum(0))
            omit=estimate(np.stack([b[lt!=l].sum(0) for l in np.unique(lt[block[:,0,-1]>0])]))
            for g,r in stat.items():
                lo=omit[g]
                lo=lo[np.isfinite(lo)]
                rows.append([cl,bins,scale,g,w.sum()/3,r,min(lo,default='NA'),max(lo,default='NA')])
    for cl in list(classes)[1:]:
        b=np.stack([data['Pvalb'],data[cl]])
        w=b[:,:,0,-1]
        mass=w.min(0)
        b=b*np.divide(mass,w,where=w>0,out=np.zeros_like(w))[:,:,None,None]
        labs=np.unique(lt[mass>0])
        reps=rng.multinomial(len(labs),np.ones(len(labs))/len(labs),size=20000)
        for pos,scale in enumerate(('cpm','count','presence')):
            s=b[:,:,:,pos*len(genes):(pos+1)*len(genes)]
            raw=estimate(s.sum(1))
            for g in ('Nnt','Idh2','Gsr','synthesis','synth_vs_Gsr','Nnt_vs_tca','Nnt_vs_resp','matrix_vs_tca'):
                if g=='Nnt':
                    block=np.stack([s[:,lt==l].sum(1) for l in labs],1)
                    draws=estimate(np.einsum('br,irmg->ibmg',reps,block))
                with np.errstate(divide='ignore',invalid='ignore'):q=draws[g][0]/draws[g][1]
                finite=q[np.isfinite(q)&(q>0)]
                paired.append([bins,scale,cl,g,mass.sum(),int((mass>0).sum()),len(labs),*raw[g],raw[g][0]/raw[g][1],len(finite),*np.quantile(finite,[.025,.975])])
save(out/'cycle76_matrix.tsv','class bins estimator gene support fold omit_low omit_high',rows)
save(out/'cycle76_shared.tsv','bins estimator comparator gene support mice litters Pvalb alternative ratio usable q025 q975',paired)
