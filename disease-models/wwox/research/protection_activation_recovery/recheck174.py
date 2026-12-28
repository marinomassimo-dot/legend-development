"""Challenge the SST Kcna1 lead with alternative labels, guides and reference arms."""
from identity150 import profiles,bysource,sys,Path,save,np,guide_meta,expand

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    a.update(expand(cache,'convergence.sha256',d))
    a.update(expand(cache,'field171.sha256',d))
    labels=guide_meta(cache)[0]['predicted_subclass']['valCounts']
    sst=np.isin(cat[:,3],[i for i,(l,_) in enumerate(labels) if l.startswith('053 ')])
    core=ctx&inh
    genes='Wwox Sst Pvalb Lhx6 Kcna1 Kcna2 Kcna6 Gabrd Gabra5 Gabra1 Gabrb2 Gabrb3 Gabra4 Gabrg2'.split()
    values=np.column_stack([a[g]*1.e6/d for g in genes])
    rows=[]
    for tag,m,meta in [('pv',core&pv,state),('sst',core&sst,state),
                       ('sstBase',core&sst,cat),('pvBase',core&pv,cat),
                       ('SstDetected',groups['other'],state[:,[0,1,4,5]]),
                       ('SstLhx6',groups['other']&(a['Lhx6']>0),state[:,[0,1,4,5]]),
                       ('fast',groups['two'],state[:,[0,1,4,5]]),
                       ('pyramidal',groups['pyr'],state[:,[0,1,4,5]])]:
        for rule in ['all','drop1','drop2','drop3','drop4','only1','only2','only3','only4']:
            mask=m.copy()
            if rule!='all':mask &= (u!=0)|((ids==int(rule[-1])) if rule.startswith('only') else ids!=int(rule[-1]))
            ix,t=bysource(mask,u,d,meta,src,values)
            sources=sorted(t)
            target=ix[u[ix]==0]
            if len(sources)<2:continue
            val=np.stack([t[s] for s in sources]).mean(axis=0).T
            for k,g in enumerate(genes):
                b=val[k]
                q=lambda x:b[0]/x if x>0 else 'NA'
                rows.append([tag,rule,len(target),len(sources),len(set(lit[target])),g,int(a[g][target].sum()),
                    int((a[g][target]>0).sum()),*b,q(b[1:].mean()),q(b[1]),q(b[2])])
    save(out/'recheck174.tsv','selection rule profiles mice litters marker umi detected target non safe ratio vs_non vs_safe',rows)

if __name__=='__main__':run(*map(Path,sys.argv[1:]))
