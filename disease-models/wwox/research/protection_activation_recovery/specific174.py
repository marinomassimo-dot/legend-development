"""Cross-check Gabrd across sources shared by competing cell labels (post hoc)."""
from identity150 import profiles,bysource,sys,Path,save,np,guide_meta,expand

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    a.update(expand(cache,'field171.sha256',d))
    labels=guide_meta(cache)[0]['predicted_subclass']['valCounts']
    sst=np.isin(cat[:,3],[i for i,(l,_) in enumerate(labels) if l.startswith('053 ')])
    core=ctx&inh
    genes='Wwox Gabrd Gabra1 Gabrb2 Gabrg2'.split()
    dat=np.column_stack([a[g]*1.e6/d for g in genes])
    rows=[]
    for arm,mask in [('all',u>=0),('omit2',(u!=0)|(ids!=2))]:
        for label,base,ref,meta in [('pv_vs_pyr',core&pv,ctx&exc,state),
                                   ('pv_vs_sst',core&pv,core&sst,state),
                                   ('fast_vs_pyr',groups['two'],groups['pyr'],state[:,[0,1,4,5]])]:
            ij,m=bysource(base&mask,u,d,meta,src,dat)
            jk,t=bysource(ref&mask,u,d,meta,src,dat)
            common=sorted(set(m)&set(t))
            if len(common)<3:continue
            families=np.array([lit[ij[src[ij]==s][0]] for s in common])
            cube=np.stack([[m[s],t[s]] for s in common])
            def contrast(z):
                av=z.mean(0)
                with np.errstate(divide='ignore',invalid='ignore'):
                    f=av[:,0]/av[:,1:].mean(1)
                    return np.vstack([f,f[0]/f[1]])
            lo=np.stack([contrast(cube[families!=l])[2] for l in set(families)])
            vals=contrast(cube)
            for i,g in enumerate(genes):
                if np.isfinite(vals[:,i]).all() and np.isfinite(lo[:,i]).all():
                    rows.append([arm,label,len(common),len(set(families)),g,*vals[:,i],lo[:,i].min(),lo[:,i].max()])
    save(out/'specific174.tsv','guides comparison sources litters gene pv comparison_fold ratio omit_litter_lo omit_litter_hi',rows)

if __name__=='__main__':run(*map(Path,sys.argv[1:]))
