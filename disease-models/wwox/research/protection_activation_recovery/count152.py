"""Partition PV RNA at frozen weights, separately for guide and controls."""
from identity150 import profiles,bysource,GENES,sys,Path,save,np,match

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    assay=np.column_stack([a[g]*1.e6/d for g in GENES])
    masks=[groups['annotation'],groups['two'],groups['annotation']&groups['two'],ctx&exc,groups['pyr']]
    keys=set.intersection(*(set(bysource(sel,u,d,m,src,assay)[1])
                            for sel in masks for m in (state,state[:,[0,1,4,5]])))
    assert len(keys)==29
    ix,w,_=match(masks[0],5,u,d,state)
    keep=np.isin(src[ix],list(keys))
    ix,w=ix[keep],w[keep]
    for s in keys:
        for j in range(3):
            use=(src[ix]==s)&(u[ix]==j)
            w[use]/=w[use].sum()*len(keys)
    assert np.allclose(np.bincount(u[ix],weights=w),1)
    rows=[]
    for i,g in enumerate(GENES):
        z=assay[ix,i]*w
        byarm=np.bincount(u[ix],weights=z)
        fold=byarm[0]/byarm[1:].mean()
        group=masks[1][ix]
        for j,arm in enumerate(['guide','non','safe']):
            for label,flag in [('included',group),('excluded',~group)]:
                t=(u[ix]==j)&flag
                raw=a[g][ix[t]]
                rows.append([g,arm,label,int(t.sum()),len(set(src[ix[t]])),int(raw.sum()),int((raw>0).sum()),
                             w[t].sum(),z[t].sum(),z[t].sum()/byarm[j],z[t].max()/byarm[j],
                             len(set(lit[ix[t&(z>0)]])),fold])
    save(out/'count152.tsv','gene arm rule profiles animals umi detected weight contribution share largest litters_detected total_fold',rows)

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
