"""Descriptive specificity of a post hoc difference between two cortical subclasses."""
import sys,zlib
from pathlib import Path
import numpy as np
from density250 import meta_reader
from exchange269 import load,statecell,dump


def collect(cache):
    # All included genes chosen before this comparison. Omit Wwox from other readouts.
    g=load(cache,cache)
    g.remove('Wwox')
    meta,names=meta_reader(cache)
    table=names('gene_target')
    ref=[table.index(v)for v in ['Non_target','Safe_target']]
    target=[table.index('Wwox')]+sorted(set(range(len(table)))-set(ref)-
                                        {table.index(v)for v in ('Unassigned','Multiple','Wwox')})
    keep=meta('region_level2')==names('region_level2').index('Isocortex')
    sid=np.array([v[:3]for v in names('predicted_subclass')])
    sub=meta('predicted_subclass')
    keep&=np.isin(sub,np.flatnonzero(np.isin(sid,['052','049','053'])))
    x=[]
    depth=meta('numRNAUMIs')[keep].astype(float)
    for gene in g:
        b=zlib.decompress((cache/(gene+'.bin')).read_bytes())
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==gene
        raw=np.expm1(np.frombuffer(b,'<f4',offset=pos)[keep].astype(float))*depth/10000
        assert np.min(raw)>=0 and np.abs(raw-np.rint(raw)).max()<.001
        x.append(np.rint(raw)*1e6/depth)
    src=meta('source')[keep]
    families=statecell.animals(cache/'media-3.xlsx')
    lit=np.array([families[k][0]for k in names('source')])
    return g,target,ref,meta('gene_target')[keep],np.column_stack(x),depth,src,lit,meta('batch')[keep],sid[sub[keep]]


def reduce_class(arm,x,d,src,batch,mask,ref,targets,bins):
    ind=np.flatnonzero(mask&np.isin(arm,ref+targets))
    ctrl=d[mask&np.isin(arm,ref)]
    depth=np.searchsorted(np.quantile(ctrl,np.arange(1,bins)/bins),d[ind])
    _,group=np.unique(np.c_[src[ind],batch[ind],depth],axis=0,return_inverse=True)
    stats={}
    for i,k in zip(ind,group.ravel()):
        stats.setdefault(k,{}).setdefault(arm[i],[]).append(i)
    out={}
    for parts in stats.values():
        if not all(j in parts for j in ref):continue
        c=[x[parts[j]].mean(0) for j in ref]
        for tag,idx in parts.items():
            if tag in ref:continue
            w=min(len(idx),*(len(parts[j])for j in ref))
            mouse=src[idx[0]]
            r=out.setdefault(tag,{}).setdefault(mouse,[0,np.zeros((3,x.shape[1]))])
            r[0]+=w
            r[1]+=w*np.array([x[idx].mean(0),*c])
    return {k:{m:vec/n for m,(n,vec)in p.items()}for k,p in out.items()}


def run(cache,out):
    g,targets,ref,arm,x,d,src,lit,batch,sub=collect(cache)
    j=g.index('Slc9a1')
    rows=[];scope=[]
    for bins in [5,1,10]:
        blocks={s:reduce_class(arm,x,d,src,batch,sub==s,ref,targets,bins)for s in ('052','049','053')}
        for l,r in [('052','049'),('052','053'),('053','049')]:
            counts=[];results=[];hits=[]
            for tag in targets:
                u,v=blocks[l].get(tag,{}),blocks[r].get(tag,{})
                ids=sorted(u.keys()&v.keys())
                which=lit[ids]
                counts.append([len(ids),len(set(which))])
                if len(set(which))<2:
                    results.append(np.full((4,2,len(g)),np.nan))
                    hits.append([0,0])
                    continue
                a,b=(np.stack([z[k]for k in ids])for z in [u,v])
                dif=a-b
                dif=dif[:,0:1]-dif[:,1:]
                hits.append((dif[:,:,j]>0).sum(0))
                omitted=np.stack([dif[which!=h].mean(0)for h in set(which)])
                with np.errstate(divide='ignore',invalid='ignore'):
                    ratios=[z[:,0:1].sum(0)/z[:,1:].sum(0)for z in (a,b)]
                results.append(np.stack([*ratios,dif.mean(0),omitted.min(0)]))
            n=np.array(counts)
            cube=np.stack(results)
            scope.append([bins,l,r,*n[0],*cube[0,:,:,j].ravel(),*hits[0]])
            if l!='052' or r!='049':continue
            for metric,num in [('difference',2),('omit_litter_min',3)]:
                effect=cube[:,num]
                threshold=effect[0,:,j]
                # Compare same-gene contrasts. Other magnitudes are not comparable
                # across expression scales. No cross-gene ranking.
                assert np.all(threshold>0)
                hit=(effect[:,:,j]>=threshold).all(axis=1)
                opposite=(cube[:,0,:,j]>1).all(axis=1)&(cube[:,1,:,j]<1).all(axis=1)
                for low,high in [(2,200),(max(2,n[0,0]-5),n[0,0]+5),(n[0,0],200)]:
                    m=(n[:,0]>=low)&(n[:,0]<=high)&(n[:,1]>=2)
                    m[0]=False
                    rows.append([bins,metric,low,high,*threshold,m.sum(),sum(m&hit),sum(m&hit&opposite),sum(m&opposite)])
    dump(out/'breadth269.tsv','bins first second sources litters L_N L_S R_N R_S dN dS lowN lowS n_posN n_posS',scope)
    dump(out/'reference269.tsv','bins metric sources_min sources_max thresholdN thresholdS comparisons as_large as_large_and_opposed opposed',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
