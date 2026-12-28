"""Interrogate secretory candidates using previously supported mouse units and pinned bulk data."""
from identity150 import profiles,bysource,sys,Path,save,np
from public_features import expand
from multi157 import readtissue,contrasts

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    plus=dict(expand(cache,'glyco159.sha256',d))
    a.update(plus)
    panel=['Wwox']+list(plus)
    pairs=[('Gmppb','Gmppa'),('Gmppb','Pmm2'),('Vps50','Vps54'),('Cog6','otherCOG'),
           ('Cog4','otherCOG'),('Sec23ip','Scamp3'),('Cog6','Copb2'),('Mgat2','Mgat1')]
    others=['Cog'+str(i) for i in [1,2,3,5,7,8]]
    data=np.column_stack([a[g]*1.e6/d for g in panel])
    rows=[]
    from statecell import load_arms
    hip=load_arms(cache)[9]
    for group,mask in [('pv',ctx&inh&pv),('fast',groups['annotation']&groups['two']),('exc',ctx&exc),('hip',hip&exc)]:
        ix,t=bysource(mask,u,d,state,src,data)
        target=ix[u[ix]==0]
        ss=sorted(t)
        ll=np.array([lit[ix[src[ix]==s][0]] for s in ss])
        v=np.stack([t[s] for s in ss])
        def stat(sel):
            r=dict(zip(panel,v[sel].mean(axis=0).T))
            r['otherCOG']=np.prod([r[g] for g in others],axis=0)**(1/len(others))
            for x,y in pairs:
                r[x+'/'+y]=np.divide(r[x],r[y],out=np.full(3,np.nan),where=r[y]>0)
            return {k:x[0]/x[1:].mean() if x[1:].mean()>0 else np.nan for k,x in r.items()}
        pt=stat(ll==ll)
        omit=[stat(ll!=v0) for v0 in np.unique(ll)]
        for k,r in pt.items():
            z=[f[k] for f in omit]
            rows.append([group,len(target),len(t),len(set(ll)),k,int(a[k][target].sum()) if k in panel else '-',
                         *[x if np.isfinite(x) else 'NA' for x in (r,np.min(z),np.max(z))]])
    save(out/'glyco159.tsv','gate units mice litters feature target_UMI ratio omit_low omit_high',rows)
    rows=[]
    for study,method,t,ctrl in readtissue([g.upper() for g in panel]):
        t={g:t[g.upper()] for g in panel}
        t['otherCOG']=np.prod([t[g] for g in others],axis=0)**(1/len(others))
        for x,y in pairs:
            z=contrasts(t[x]/t[y],ctrl) if min(t[y])>0 else ['NA']*4
            rows.append([study,method,x,y,ctrl.sum(),len(ctrl)-ctrl.sum(),*z])
    save(out/'glyco159bulk.tsv','series scope numerator denominator ctrl loss ratio omit_low omit_high pairwise_lower',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
