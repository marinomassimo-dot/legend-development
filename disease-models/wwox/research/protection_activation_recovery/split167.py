"""Assess oxidative balance, guide heterogeneity and cross-model transportability."""
from identity150 import profiles,bysource,sys,Path,save,np
from statecell import load_arms
from public_features import expand
import astrostate
from collections import defaultdict

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    a.update(expand(cache,'split167.sha256',d))
    a.update(expand(cache,'shared166.sha256',d))
    hip=load_arms(cache)[9]
    names='Wwox Gpd2 Pgd Gpd1 Ldha Ldhb Mdh1 Mdh2 Idh1 Idh2 Me1 G6pdx Sdha Ndufs1 Aifm2 H6pd Nnt Tkt Taldo1 Gsr Gclm Gclc'.split()
    data=np.column_stack([a[g]*1.e6/d for g in names])
    rows=[]
    for rule in ['all','only1','only2','only3','only4','drop1','drop2','drop3','drop4']:
        m=hip&exc
        if rule!='all':m=m&((u!=0)|((ids==int(rule[-1])) if rule.startswith('only') else ids!=int(rule[-1])))
        for method,meta in [('state',state),('base',cat),('subset',np.c_[state,(a['Prox1']+a['Wfs1']+a['Grik4'])>0])]:
            ix,t=bysource(m,u,d,meta,src,data)
            target=ix[u[ix]==0]
            vals=np.stack([t[s] for s in sorted(t)]).mean(axis=0).T
            for g,v in zip(names,vals):
                rows.append([rule,method,len(target),len(t),len(set(lit[ix])),g,int(a[g][target].sum()),
                             int(sum(a[g][target]>0)),v[0]/v[1:].mean(),v[0]/v[1],v[0]/v[2]])
    save(out/'split167.tsv','guide method units mice litters feature umi detected ratio vs_non vs_safe',rows)

def nuclei(out):
    genes='WWOX GPD2 PGD GPD1 LDHA LDHB MDH1 MDH2 IDH1 IDH2 ME1 SDHA NDUFS1 AIFM2 H6PD NNT TKT TALDO1 GSR GCLM GCLC'.split()
    labels='DCX SOX11 CALB1 PROX1 WFS1 GRIK4 LHX6 SST VIP'.split()
    astrostate.PANEL=sorted(set(genes+labels+astrostate.PANEL))
    r,paths,d,x,a=astrostate.read()
    assert all(g in x for g in labels+["PGD","GPD2","LDHA","LDHB"])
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
    save(out/'split167nuc.tsv','class required strata weight ctrl ko gene umi_c umi_k mean_c_cpm mean_k_cpm relative',rows)
if __name__=='__main__':
    cache,aux,out=map(Path,sys.argv[1:])
    from multi157 import readtissue,contrasts
    rows=[]
    panel='GPD2 PGD GPD1 LDHA LDHB MDH1 MDH2 IDH1 IDH2 ME1 NDUFS1 SDHA UQCRC2 SYN1 SNAP25 MAP2 SYT1'.split()
    for study,method,t,ctrl in readtissue(panel):
        t['NEUR']=np.prod([t[g] for g in 'SYN1 SNAP25 SYT1 MAP2'.split()],axis=0)**.25
        t['OX']=np.prod([t[g] for g in 'NDUFS1 SDHA UQCRC2'.split()],axis=0)**(1/3)
        for x,y in [('GPD2','PGD'),('GPD2','GPD1'),('LDHA','LDHB'),('MDH1','MDH2')]+[(g,k) for k in ['NEUR','OX'] for g in ['PGD','GPD2','ME1','IDH1']]:
            z=contrasts(t[x]/t[y],ctrl) if min(t[y])>0 else ['NA']*4
            rows.append([study,method,x,y,ctrl.sum(),len(ctrl)-ctrl.sum(),*z])
    save(out/'split167bulk.tsv','series scope numerator denominator ctrl loss ratio omit_low omit_high pairwise_lower',rows)
    nuclei(out)
    run(cache,aux,out)
