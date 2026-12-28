"""Separate a generic endosomal response from Rab11A and calcium cargo, by guide."""
from identity150 import profiles,bysource,sys,Path,save,np
from public_features import expand

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    a.update(expand(cache,'surface156.sha256',d))
    plus=dict(expand(cache,'cargo158.sha256',d))
    a.update(plus)
    names='Wwox Slc1a1 Arl6ip5 Rab11a Rab11b'.split()+list(plus)
    data=np.column_stack([a[g]*1.e6/d for g in names])
    rows=[]
    for group,mask in [('pv',ctx&inh&pv),('both',groups['annotation']&groups['two']),('exc',ctx&exc)]:
        for unit in ['all','quality','only1','only2','only3','only4','drop1','drop2','drop3','drop4']:
            if unit=='all':sel=mask
            elif unit=='quality':sel=mask&groups['confident'] if group!='exc' else mask
            else:
                q=int(unit[-1])
                sel=mask&((u!=0)|((ids==q) if unit.startswith('only') else (ids!=q)))
            if group=='exc' and unit=='quality':continue
            ix,t=bysource(sel,u,d,state,src,data)
            target=ix[u[ix]==0]
            vals=np.stack([t[s] for s in sorted(t)]).mean(axis=0).T
            raw={g:v for g,v in zip(names,vals)}
            ref=['Rab4a','Rab5a','Rab7','Rab8a','Rab10']
            raw['routing']=np.prod([raw[g] for g in ref],axis=0)**.2
            raw['vesicles']=np.prod([raw[g] for g in ['Syn1','Vamp2','Snap25']],axis=0)**(1/3)
            for x,y in [('Rab11a','routing'),('Rab11a','Rab11b'),('Rab11a','Slc1a1'),('Rab11a','vesicles'),
                        ('Cacna2d1','Cacna2d3'),('Cacna1a','Cacna1b'),('Cacna1a','vesicles'),('Cacna1b','vesicles')]:
                if min(raw[y])>0:raw[x+'/'+y]=raw[x]/raw[y]
            for g,v in raw.items():
                z=v[1:].mean()
                rows.append([group,unit,len(target),len(t),len(set(lit[ix])),g,int(a[g][target].sum()) if g in names else '-',
                             v[0]/z if z else '-',*[v[0]/k if k else '-' for k in v[1:]]])
    save(out/'cargo158.tsv','gate guide units mice litters gene raw_umi fold vs_non vs_safe',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
