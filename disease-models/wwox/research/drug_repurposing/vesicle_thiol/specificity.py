"""Calibrate the selection rule by treating each outside comparator as a sham target in turn."""
from compare import score,extend,choose
from mouse_data import *
from features import glist
def main(cache):
 a=np.load(cache/'rna.npz')
 g=list(map(str,a['genes']));names=list(a['sample'])
 x=a['tpm'];dev=a['dev'];t=a['types'];d={z:i for i,z in enumerate(g)}
 covered=np.isfinite(t).all(1)&np.isfinite(dev).all(1)&(dev.min(1)>0)&(t.sum(1)>0)
 queries=np.isin(g,glist)
 actual=[];status={};meta=[];check={};bounds=[]
 for model in ('Syn_H','Syn_C'):
    c,k=[[i for i,n in enumerate(names)if n.startswith(p)]for p in models[model]]
    good=(x[:,c+k].min(1)>0)&covered
    q=np.zeros_like(x);np.log2(x,out=q,where=x>0)
    fc,n=choose(q,c,k);fc=fc[:,:n]
    inds=np.flatnonzero(good&~queries)
    b=np.flatnonzero(good);v=np.zeros((len(g),10))
    v[b]=np.c_[q[:,c+k].mean(1)[b],4*extend(t[b]),np.diff(np.log2(dev[b]),axis=1)]
    for num in (10,30,100):
        status[model,num]=np.zeros(len(g),dtype=np.int8)
    for start in range(0,len(b),64):
        block=b[start:start+64]
        D=(np.sum(v[block]**2,1)[:,None]+np.sum(v[inds]**2,1)[None,:]-2*v[block]@v[inds].T)
        D[block[:,None]==inds]=np.inf
        cand=np.argpartition(D,100,axis=1)[:,:100]
        ii=np.arange(len(block))[:,None]
        order=np.argsort(D[ii,cand],axis=1)
        pick=inds[cand[ii,order]]
        for num in (10,30,100):
            y=fc[block];x0=fc[pick[:,:num]]
            gap=y-np.median(x0,axis=1)
            frac=np.mean(x0[:,:,0]<y[:,None,0],1)
            hit_low=(frac<=.2)&(gap[:,1:].max(1)<0)
            hit_high=(frac>=.8)&(gap[:,1:].min(1)>0)
            status[model,num][block]=hit_high.astype(int)-hit_low.astype(int)
            if num==30:
                for i,j in enumerate(block):
                    if queries[j]:check[model,g[j]]=(frac[i],gap[i,0])
    actual.append(good)
 match=actual[0]&actual[1]
 details={(r['group'],r['gene']):r for r in tsv('gene_match.tsv')if r['mode']=='cell_age' and r['n']=='30'}
 for key,(f,m) in check.items():
    assert abs(float(details[key]['fraction_below'])-f)<1e-8
    assert abs(float(details[key]['relative_fraction'])-2**m)<1e-6
 for layer,m in [('panel',match&queries),('sham',match&~queries)]:
    for s in (-1,1):
        keep=m.copy()
        for size in (10,30,100):
            u,v=(status[h,size]==s for h in ('Syn_H','Syn_C'))
            keep&=u&v
            meta.append([layer,s,size,sum(m),sum(m&u),sum(m&v),sum(m&u&v),np.mean((u&v)[m]),None])
        meta.append([layer,s,'all',sum(m),None,None,sum(keep),np.mean(keep[m]),','.join(np.array(g)[keep])if layer=='panel' else None])
 write('calibration','set sign neighbors eligible hip cortex both fraction joint_names_if_panel_all_sizes',meta)
if __name__=='__main__':main(Path(sys.argv[1]))
