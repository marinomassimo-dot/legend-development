"""Cross-preparation check of glycolytic, mitochondrial and reserve routes. Not a flux estimator."""
from identity150 import profiles,bysource,sys,Path,save,np
from statecell import load_arms
from public_features import expand
from multi157 import readtissue,contrasts
from position import guide_meta

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    a.update(expand(cache,'anchor160.sha256',d))
    plus=dict(expand(cache,'fuel164.sha256',d))
    a.update(plus)
    panel=['Wwox']+list(plus)
    hip=load_arms(cache)[9]
    labels=[s[:3] for s,n in guide_meta(cache)[0]['predicted_subclass']['valCounts']]
    pop={'ctx':ctx&exc,'hip':hip&exc,'pv':ctx&inh&pv,'other':ctx&inh&~pv,
         'CA3':hip&exc&np.isin(cat[:,3],[i for i,c in enumerate(labels) if c=='017'])}
    data=np.column_stack([a[g]*1.e6/d for g in panel])
    pairs=[('Ldha','Ldhb'),('Mpc1','Mpc2'),('Slc16a7','Mpc1'),('Ckmt1','Ckb'),('Pdk1','Pdha1'),('Gclm','Gclc'),('Ckmt1','Slc6a8')]
    rows=[]
    for group,mask in pop.items():
        for mode,meta in [('state',state),('base',cat)]:
            for omit in range(5 if group in ('hip','ctx','pv') and mode=='state' else 1):
                ix,t=bysource(mask if not omit else mask&(ids!=omit),u,d,meta,src,data)
                target=ix[u[ix]==0]
                ss=sorted(t)
                ll=np.array([lit[ix[src[ix]==s][0]] for s in ss])
                v=np.stack([t[s] for s in ss])
                def stat(sel):
                    r=dict(zip(panel,v[sel].mean(axis=0).T))
                    for x,y in pairs:
                        r[x+'/'+y]=np.divide(r[x],r[y],out=np.full(3,np.nan),where=r[y]>0)
                    return {k:x[0]/x[1:].mean() if x[1:].mean()>0 else np.nan for k,x in r.items()}
                pt=stat(ll==ll)
                leave=[stat(ll!=v0) for v0 in np.unique(ll)]
                for k,r in pt.items():
                    z=[f[k] for f in leave]
                    rows.append([group,mode,omit,len(target),len(t),len(set(ll)),k,int(a[k][target].sum()) if k in panel else '-',
                                 *[x if np.isfinite(x) else 'NA' for x in (r,np.min(z),np.max(z))]])
    save(out/'fuel164.tsv','gate method omitted_guide units mice litters feature target_UMI ratio omit_low omit_high',rows)
    rows=[]
    for study,method,t,ctrl in readtissue([g.upper() for g in panel]+['SYN1','SNAP25','SYT1','MAP2']):
        t['NEUR']=np.prod([t[g] for g in 'SYN1 SNAP25 SYT1 MAP2'.split()],axis=0)**.25
        for x,y in pairs+[(g,'NEUR') for g in panel]:
            x,y=x.upper(),y.upper()
            z=contrasts(t[x]/t[y],ctrl) if min(t[y])>0 else ['NA']*4
            rows.append([study,method,x,y,ctrl.sum(),len(ctrl)-ctrl.sum(),*z])
    save(out/'fuel164bulk.tsv','series scope numerator denominator ctrl loss ratio omit_low omit_high pairwise_lower',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
