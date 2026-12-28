"""Subgroups and pseudobulk sensitivity for potential dystroglycan cargo and glycan steps."""
from identity150 import profiles,bysource,sys,Path,save,np
from public_features import expand
from multi157 import readtissue,contrasts
from statecell import load_arms
from position import guide_meta

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    a.update(expand(cache,'glyco159.sha256',d))
    plus=dict(expand(cache,'anchor160.sha256',d))
    a.update(plus)
    panel=['Wwox','Gmppb','Gmppa','Cog6']+list(plus)
    hip=load_arms(cache)[9]
    labels=[s[:3] for s,n in guide_meta(cache)[0]['predicted_subclass']['valCounts']]
    pop={'ctx':ctx&exc,'hip':hip&exc,'pv':ctx&inh&pv}
    for reg,codes in [('CA1-ProS',['016']),('CA3',['017']),('DG',['037']),('L23',['007']),('L5IT',['005'])]:
        pop[reg]=(hip if reg[:1]!='L' else ctx)&exc&np.isin(cat[:,3],[i for i,c in enumerate(labels) if c in codes])
    data=np.column_stack([a[g]*1.e6/d for g in panel])
    rows=[]
    for group,mask in pop.items():
        for mode,meta in [('state',state),('base',cat)]:
            ix,t=bysource(mask,u,d,meta,src,data)
            if len(t)<3:continue
            target=ix[u[ix]==0]
            ss=sorted(t)
            ll=np.array([lit[ix[src[ix]==s][0]] for s in ss])
            if len(set(ll))<3:continue
            v=np.stack([t[s] for s in ss])
            def stat(sel):
                r=dict(zip(panel,v[sel].mean(axis=0).T))
                for x,y in [('Gmppb','Gmppa'),('Dag1','Gphn'),('Gabra2','Gabra1'),('Gmppb','Dag1'),('Fkrp','Dag1')]:
                    if x in r and y in r:
                        r[x+'/'+y]=np.divide(r[x],r[y],out=np.full(3,np.nan),where=r[y]>0)
                return {k:x[0]/x[1:].mean() if x[1:].mean()>0 else np.nan for k,x in r.items()}
            pt=stat(ll==ll)
            omit=[stat(ll!=v0) for v0 in np.unique(ll)]
            for k,r in pt.items():
                z=[f[k] for f in omit]
                rows.append([group,mode,len(target),len(t),len(set(ll)),k,int(a[k][target].sum()) if k in panel else '-',
                             *[x if np.isfinite(x) else 'NA' for x in (r,np.min(z),np.max(z))]])
    save(out/'anchor160.tsv','gate method units mice litters feature target_UMI ratio omit_low omit_high',rows)
    rows=[]
    for study,method,t,ctrl in readtissue([g.upper() for g in panel]+['SYN1','SNAP25','SYT1','MAP2','GPHN','ISPD','LARGE']):
        t['NEUR']=np.prod([t[g] for g in 'SYN1 SNAP25 SYT1 MAP2'.split()],axis=0)**.25
        for g in panel+['ISPD','LARGE']:
            for y in ['NEUR','DAG1']:
                x=g.upper()
                if x==y:continue
                z=contrasts(t[x]/t[y],ctrl) if min(t[y])>0 else ['NA']*4
                rows.append([study,method,x,y,ctrl.sum(),len(ctrl)-ctrl.sum(),*z])
    save(out/'anchor160bulk.tsv','series scope numerator denominator ctrl loss ratio omit_low omit_high pairwise_lower',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
