"""Public aggregate cortical mosaic. From project root, python3 density250.py CACHE AUX OUT
Re-use the verified local context from context249.py. Zero counts are retained.
"""
import numpy as np
from pathlib import Path
import gzip,hashlib,sys,json
from oxidant248 import load
from interaction249 import dump
from balance227 import support
from contrast228 import comparable
from collections import Counter
import statecell

def meta_reader(cache):
    fields={r['name']:r for r in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def meta(k):
        return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
    def names(k):return [z for z,n in fields[k]['valCounts']]
    return meta,names

def rawsex(cache,names,meta):
    if not (cache/'sex.gz').exists():statecell.get(cache,'sex.gz','metaFields/sex.bin.gz')
    assert hashlib.sha256((cache/'sex.gz').read_bytes()).hexdigest()=='bf21e1869bbe164fa1a5470a477432a8d56d31f4e851185c2589a13325bc95cc'
    flags=np.isin(meta('gene_target'),[names('gene_target').index(v) for v in ['Wwox','Non_target','Safe_target']])
    return np.array(names('sex'))[meta('sex')[flags]]

def weights(gs,src):
    cnt=Counter()
    for b in gs:cnt[src[b[0][0]]]+=min(map(len,b))
    return [(b,min(map(len,b))/cnt[src[b[0][0]]]) for b in gs]

def summarize(label,mode,ws,q,d,src,lit,output):
    if not ws:return
    mice=np.unique([src[b[0][0]]for b,w in ws])
    animals={s:i for i,s in enumerate(mice)}
    stack=np.zeros((len(mice),3,6))
    used=[]
    for b,w in ws:
        j=animals[src[b[0][0]]]
        used.extend(b[0])
        for r,v in enumerate(b):
            x,p=q[v],1e6/d[v]
            stack[j,r]+=w*np.array([np.mean(x>0),np.mean(x*p),np.mean(np.minimum(x,2)*p),
                                    np.mean(p*(x>0)),np.mean(np.maximum(x-2,0)*p),np.mean(d[v])])
    n=len(mice)
    z=stack.mean(0)
    assert np.allclose(z[:,1],z[:,2]+z[:,4])
    with np.errstate(divide='ignore',invalid='ignore'):
        for r in (1,2):
            c=z[0]/z[r]
            pos=(z[0,1]/z[0,0])/(z[r,1]/z[r,0])
            assert not np.isfinite(pos) or np.isclose(pos*c[0],c[1])
            leave=stack.sum(0)[None]-stack
            loo=leave[:,0,1]/leave[:,r,1]
            output.append([label,mode,r,len(used),n,len(set(lit[used])),int((q[used]>0).sum()),q[used].sum(),
                    z[0,0],z[r,0],z[0,1],z[r,1],c[1],c[0],pos,c[2],c[3],z[0,4],z[r,4],
                    c[5],np.min(loo),np.max(loo)])
def run(cache,aux,out):
    gs,a,d,x,src,lit,cat,m=load(cache)
    meta,names=meta_reader(cache)
    t=np.load(aux/'context249.npz')
    for k,j in [('source',src),('depth',d),('arm',a)]:assert np.array_equal(t[k],j)
    sex=rawsex(cache,names,meta)
    assert all(len(set(sex[src==v]))==1 for v in np.unique(src))
    sub=np.array(names('predicted_subclass'))[cat[:,3]]
    ctx=m['ctxOtherI']
    masks={'PV':m['ctxPV'],'Vip':ctx&(sub=='046 Vip Gaba'),'Sst':ctx&(sub=='053 Sst Gaba'),
          'Lamp5':ctx&np.isin(sub,['049 Lamp5 Gaba','050 Lamp5 Lhx6 Gaba']),
          'OtherI':ctx,'E':m['ctxE']}
    masks['ExceptVip']=ctx&~masks['Vip']
    table=[]
    base=np.ones(len(a),bool)
    modes=[('base',base,cat,5),('depth1',base,cat,1),('depth10',base,cat,10),
        ('QC',t['passes'],cat,5),('type',t['passes'],np.c_[cat[:,:3],t['subtype']],5),
        ('F',sex=='F',cat,5),('M',sex=='M',cat,5)]
    for gene in ['Kcnq5','Kcnq2','Gpx1']:
        q=x[:,gs.index(gene)]
        for label,mask in masks.items():
            for mode,keep,cc,bins in modes:
                parts=support(mask&keep,cc,a,d,bins)
                summarize(gene+'_'+label,mode,weights(parts,src),q,d,src,lit,table)
        for k in ['Vip','Sst','OtherI','ExceptVip','E']:
            both=comparable([support(masks[v],cat,a,d,5)for v in ('PV',k)],cat,'source')
            for j,label in enumerate(['PV',k]):
                summarize(gene+'_'+label,'PVvs'+k,both[j],q,d,src,lit,table)
    dump(out/'density250.tsv','endpoint mode control profiles mice litters detected molecules freq_W freq_C cpm_W cpm_C fold detection positive cap2 cap1 excess_W excess_C depth omit_min omit_max',table)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
