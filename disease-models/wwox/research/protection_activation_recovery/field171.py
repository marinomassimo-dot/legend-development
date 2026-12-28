"""Audit receptor contrasts in hippocampal annotations. No physiologic selectivity is assumed."""
from identity150 import profiles,bysource,sys,Path,save,np
from statecell import load_arms
from public_features import expand
import astrostate
from collections import defaultdict

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    a.update(expand(cache,'field171.sha256',d))
    from position import guide_meta
    labels=[s[:3] for s,n in guide_meta(cache)[0]['predicted_subclass']['valCounts']]
    hip=load_arms(cache)[9]
    names='Wwox Gabra5 Gabra1 Gabra4 Gabrd Gabrb2 Gabrb3 Gabrg2 Slc6a1 Slc6a11 Slc12a5 Hcn1 Hcn2 Prox1 Wfs1'.split()
    data=np.column_stack([a[g]*1.e6/d for g in names])
    rows=[]
    for part in ('all','017','016','037','023','025'):
        tag=np.isin(cat[:,3],[i for i,c in enumerate(labels) if c==part])
        for rule in ['all','only1','only2','only3','only4','drop1','drop2','drop3','drop4']:
            m=hip&exc if part=="all" else hip&exc&tag
            if rule!='all':m=m&((u!=0)|((ids==int(rule[-1])) if rule.startswith('only') else ids!=int(rule[-1])))
            for method,meta in [('state',state),('base',cat),('subset',np.c_[state,(a['Prox1']+a['Wfs1']+a['Grik4'])>0])]:
                if np.sum(m&(u==0))<3:continue
                ix,t=bysource(m,u,d,meta,src,data)
                if not t:continue
                target=ix[u[ix]==0]
                vals=np.stack([t[s] for s in sorted(t)]).mean(axis=0).T
                for g,v in zip(names,vals):
                    q=lambda x: v[0]/x if x>0 else 'NA'
                    rows.append([part,rule,method,len(target),len(t),len(set(lit[ix])),g,int(a[g][target].sum()),
                                 int(sum(a[g][target]>0)),*v,q(v[1:].mean()),q(v[1]),q(v[2])])
    save(out/'field171.tsv','subclass guide method units mice litters feature umi detected target_cpm non_cpm safe_cpm fold vs_non vs_safe',rows)

def nuclei(out):
    genes='WWOX GABRA5 GABRA4 GABRA1 GABRD GABRB2 GABRB3 GABRG2 SLC6A1 SLC6A11 HCN1 HCN2 SLC12A5 SLC12A2'.split()
    labels='DCX SOX11 CALB1 PROX1 WFS1 GRIK4 LHX6 SST VIP'.split()
    astrostate.PANEL=sorted(set(genes+labels+astrostate.PANEL))
    r,paths,d,x,a=astrostate.read()
    assert all(g in x for g in labels+["GABRA5","GABRD"])
    print("Not indexed",sorted(set(genes)-set(x)),flush=True)
    genes=[g for g in genes if g in x]
    def marks(s):return np.stack([x[g]>0 for g in s.split()],1)
    bits={k:marks(v) for k,v in r.CLASSES.items()}
    multi=sum((b.sum(1)>=2).astype(int) for b in bits.values())>1
    rows=[]
    for k in ['exc','inh','astro','oligo']:
        b=bits[k]
        state=np.c_[marks('DCX SOX11').any(1),marks('CALB1 PROX1 WFS1 GRIK4' if k=='exc' else 'LHX6 SST VIP')]
        if k=='astro':state=marks("VIM FABP7 HES5 SOX2")
        if k=='oligo':state=b
        for hits in [2,3]:
            valid=(b.sum(1)>=hits)&~multi&(d>=500)
            if not valid.any():continue
            depth=np.searchsorted(np.quantile(d[valid],np.arange(1,10)/10),d)
            for policy in ['all','depth','state']:
                bins=defaultdict(lambda:[[],[]])
                for i in np.flatnonzero(valid):
                    h=() if policy=='all' else (depth[i],) if policy=='depth' else (depth[i],*b[i],*state[i])
                    bins[h][a[i]].append(i)
                supp=[pair for pair in bins.values() if all(pair)]
                if not supp:continue
                w=np.array([min(map(len,pair)) for pair in supp])
                take=[np.concatenate([pair[arm] for pair in supp]) for arm in [0,1]]
                for g in genes:
                    v=x[g]*1e6/d
                    cc=[np.average([v[pair[j]].mean() for pair in supp],weights=w) for j in (0,1)]
                    rows.append([k,hits,policy,sum(w),*map(len,take),g,*[int(x[g][i].sum()) for i in take],
                                 *cc,cc[1]/cc[0] if cc[0]>0 else 'NA'])
    save(out/'field171nuc.tsv','class required strata weight ctrl ko gene umi_c umi_k mean_c_cpm mean_k_cpm relative',rows)
if __name__=='__main__':
    cache,aux,out=map(Path,sys.argv[1:])
    from multi157 import readtissue,contrasts
    rows=[]
    panel='GABRA5 GABRA4 GABRA1 GABRD GABRB2 GABRB3 GABRG2 SLC6A1 SLC6A11 HCN1 HCN2 NDUFS1 SDHA UQCRC2 SYN1 SNAP25 MAP2 SYT1'.split()
    for study,method,t,ctrl in readtissue(panel):
        t['NEUR']=np.prod([t[g] for g in 'SYN1 SNAP25 SYT1 MAP2'.split()],axis=0)**.25
        t['OX']=np.prod([t[g] for g in 'NDUFS1 SDHA UQCRC2'.split()],axis=0)**(1/3)
        for x,y in [('GABRA5','GABRD'),('GABRA5','GABRA1'),('GABRD','GABRG2'),('GABRA4','GABRD')]+[(g,'NEUR') for g in panel[:11]]:
            z=contrasts(t[x]/t[y],ctrl) if min(t[x])>0 and min(t[y])>0 else ['NA']*4
            rows.append([study,method,x,y,ctrl.sum(),len(ctrl)-ctrl.sum(),*z])
    save(out/'field171bulk.tsv','series scope numerator denominator ctrl loss ratio omit_low omit_high pairwise_lower',rows)
    nuclei(out)
    run(cache,aux,out)
