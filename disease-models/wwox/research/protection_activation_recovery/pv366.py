"""Public mosaic. Reusable context extraction for 366+ following context365. CACHE OUT."""
import sys, gzip, json, zlib, hashlib, itertools
from pathlib import Path
import numpy as np
from opposed import get,save

def context(cache,manifest,regions):
    for line in Path(__file__).with_name('opposed.sha256').read_text().splitlines():
        h,name=line.split()
        if name.endswith(('.bin','.xlsx')):continue
        assert hashlib.sha256((cache/name).read_bytes()).hexdigest()==h
    idx=json.load(open(cache/'index.json'))
    fields={v['name']:v for v in json.load(open(cache/'dataset.json'))['metaFields']}
    def meta(k):
        return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
    def names(k):return [s for s,n in fields[k]['valCounts']]
    targets=names('gene_target')
    assert targets[2:4]==['Non_target','Safe_target']
    tag=meta('gene_target')
    def select(k,v):return meta(k)==names(k).index(v)
    allsets={'HIP_Glut':select('region_level2','HIP')&select('neuron_type','Glut'),
             'CTX_PV': select('region_level2','Isocortex')&select('neuron_type','GABA')&
                       select('predicted_subclass','052 Pvalb Gaba'),
             'CTX_Glut':select('region_level2','Isocortex')&select('neuron_type','Glut')}
    manifest=[s.split()for s in Path(__file__).with_name(manifest).read_text().splitlines()]
    genes=[name[:-4] for h,name in manifest]
    for region in regions:
        keep=allsets[region]&(tag>=2)
        depth=meta('numRNAUMIs')[keep].astype(float)
        columns=[]
        for h,name in manifest:
            if not (cache/name).exists():get(cache,name,'exprMatrix.bin',idx[name[:-4]])
            blob=(cache/name).read_bytes()
            assert hashlib.sha256(blob).hexdigest()==h
            v=zlib.decompress(blob)
            start=2+int.from_bytes(v[:2],'little')
            assert v[2:start].decode()==name[:-4]
            cnt=np.expm1(np.frombuffer(v,'<f4',offset=start)[keep].astype(float))*depth/10000
            assert np.max(np.abs(cnt-np.rint(cnt)))<.001
            columns.append(np.rint(cnt)*1e6/depth)
        y=np.column_stack(columns)
        cat=np.column_stack([meta(k)[keep]for k in ('source','batch','predicted_group','predicted_subclass')])
        codes=tag[keep]
        keys=np.unique(cat,axis=0,return_inverse=True)[1].ravel()
        ctrl=np.flatnonzero(codes<=3)
        pools=np.split(np.argsort(codes,kind='stable'),np.cumsum(np.bincount(codes,minlength=len(targets)))[:-1])
        yield region,targets,genes,depth,y,codes,keys,ctrl,pools

def aligned(ctx,bins):
    region,targets,genes,depth,y,codes,keys,ctrl,pools=ctx
    for t in range(4,len(targets)):
        if not len(pools[t]):continue
        ix=np.concatenate((pools[t],ctrl))
        cuts=np.quantile(depth[ix],np.arange(1,bins)/bins)
        where=np.zeros(keys.max()+1,dtype=bool)
        where[keys[pools[t]]]=True
        ix=ix[where[keys[ix]]]
        a=np.where(codes[ix]==t,0,codes[ix]-1)
        q=np.searchsorted(cuts,depth[ix])
        s=np.unique(keys[ix]*bins+q,return_inverse=True)[1].ravel()
        z=np.bincount(s*3+a,minlength=3*(s.max()+1)).reshape(-1,3)
        w=z.min(1)[s]/z[s,a]
        if w.sum()>0:yield t,ix,a,w

def run(cache,out):
    result=[]
    for ctx in context(cache,'pv366.sha256',['CTX_PV']):
        region,targets,genes,depth,y,*_=ctx
        for bins in [5,3,10]:
            estimates={}
            for t,ix,a,w in aligned(ctx,bins):
                v=np.stack([(w[a==j,None]*y[ix[a==j]]).sum(0) for j in range(3)])
                estimates[t]=(w.sum()/3,v)
            wt=targets.index('Wwox')
            m=estimates[wt][0]
            for factor in [1.5,2]:
                vr=[v for t,(r,v) in estimates.items() if t!=wt and m/factor<=r<=m*factor]
                raw=np.stack([estimates[wt][1]]+vr)
                for tag,ref in [('N',raw[:,1]),('S',raw[:,2]),('NS',raw[:,1:].mean(1))]:
                    valid=(raw[:,0]>0)&(ref>0)
                    assert valid[0,:2].all()
                    for size in [2,4,7]:
                        mask=valid[:,:size].all(1)
                        if not mask[0]or mask.sum()<30:continue
                        values=np.log2(raw[mask,0,:size]/ref[mask,:size])
                        diff=np.column_stack([values[:,a]-values[:,b]for a,b in itertools.combinations(range(size),2)])
                        obs,peers=diff[0],diff[1:]
                        center=np.median(peers,0)
                        scale=np.median(abs(peers-center),0)
                        assert np.all(scale>0)
                        cut=(obs-center)/scale
                        z=(peers-center)/scale
                        result.append([region,bins,factor,tag,size,m,len(vr),len(peers),*2**values[0,:2],2**obs[0],
                                       sum((values[1:,0]>=values[0,0])&(values[1:,1]<=values[0,1])),
                                       sum(peers[:,0]>=obs[0]),sum(abs(z[:,0])>=abs(cut[0])),
                                       sum(abs(z).max(1)>=abs(cut[0])),sum(abs(z).max(1)>=abs(cut).max())])
    save(out/'pv366.tsv','group bins support_factor control panel weight eligible complete Kcnq5 Gpx1 quotient orthant ratio_tail two_sided any_pair both_choose',result)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
