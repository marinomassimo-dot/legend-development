"""Audit gate overlap with the original cortical matching functions."""
from identity150 import profiles,bysource,GENES,sys,Path,save,np,match

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    assay=np.column_stack([a[g]*1.e6/d for g in GENES])
    masks=[groups['annotation'],groups['two'],groups['annotation']&groups['two'],ctx&exc,groups['pyr']]
    conflict=(masks[0]|masks[1])&(masks[3]|masks[4])
    rows=[]
    for rule in ['all','drop','agree','strict']:
        mm=list(masks)
        if rule!='all':mm=[sel&~conflict for sel in mm]
        if rule in ('agree','strict'):
            mm=[sel&(inh if i<3 else exc) for i,sel in enumerate(mm)]
        if rule=='strict':
            mm[0]=mm[0]&(a['Slc17a7']==0)&(a['Gad1']+a['Gad2']>0)
            mm[3]=mm[3]&(a['Gad1']+a['Gad2']==0)
        mm[2]=mm[0]&mm[1]
        assert rule=='all' or not ((mm[0]|mm[1])&(mm[3]|mm[4])).any()
        tables=[bysource(sel,u,d,m,src,assay)[1] for sel in mm for m in (state,state[:,[0,1,4,5]])]
        shared=sorted(set.intersection(*(set(tab) for tab in tables)))
        if rule=='all':
            ref=shared
            assert len(ref)==29
        overlap=sorted(set(ref)&set(shared))
        for mode,sources in [('own',shared),('shared',overlap)]:
            for j,name in enumerate(('pv','fast','both')):
                ix,w,_=match(mm[j],5,u,d,state)
                cut=np.isin(src[ix],sources)
                ix,w=ix[cut],w[cut]
                target=ix[u[ix]==0]
                z=np.stack([tables[2*j][s] for s in sources]).mean(axis=0)
                v=z[0]/z[1:].mean(axis=0)
                e=np.stack([tables[6][s] for s in sources]).mean(axis=0)
                r=e[0]/e[1:].mean(axis=0)
                assert np.isfinite(v/r).all()
                for i,g in enumerate(GENES):
                    rows.append([rule,mode,name,len(sources),len(set(lit[ix])),len(target),sum(conflict[ix]),
                                 sum(conflict[target]),g,v[i],r[i],v[i]/r[i]])
    save(out/'clean155.tsv','rule population gate animals litters target_units overlap_all overlap_target gene target_fold ref_fold relative',rows)

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
