"""Check preexisting bulk and pooled WWOX datasets against a neuronal transport comparator."""
from identity150 import profiles,bysource,sys,Path,save,np
from statecell import load_arms
from public_features import expand
import astrostate
from collections import defaultdict

def nuclei(out):
    genes='WWOX SLC1A2 SLC1A3 SLC1A1 SLC2A1 SLC2A3 LDHA LDHB MPC1 MPC2 PDHA1 PDHB PDK1 PDK2 PDK3 PDK4 PDP1 PDP2 PDHX GYS1 PYGB GBE1 GCLC GSR SLC38A3 GLUL'.split()
    labels='DCX SOX11 CALB1 PROX1 WFS1 GRIK4 LHX6 SST VIP'.split()
    astrostate.PANEL=sorted(set(genes+labels+astrostate.PANEL))
    r,paths,d,x,a=astrostate.read()
    assert all(g in x for g in labels+["SLC1A2","PDHA1","LDHA","LDHB"])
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
    save(out/'carbon168nuc.tsv','class required strata weight ctrl ko gene umi_c umi_k mean_c_cpm mean_k_cpm relative',rows)
if __name__=='__main__':
    out=Path(sys.argv[1])
    from multi157 import readtissue,contrasts
    rows=[]
    panel='SLC1A2 SLC1A3 SLC2A1 SLC2A3 LDHA LDHB MPC1 MPC2 PDHA1 PDHB PDK1 PDK2 PDK3 PDK4 PDP1 PDP2 PDHX GYS1 PYGB GLUL SLC38A3 SLC1A1 NDUFS1 SDHA UQCRC2 SYN1 SNAP25 MAP2 SYT1'.split()
    for study,method,t,ctrl in readtissue(panel):
        t['NEUR']=np.prod([t[g] for g in 'SYN1 SNAP25 SYT1 MAP2'.split()],axis=0)**.25
        t['OX']=np.prod([t[g] for g in 'NDUFS1 SDHA UQCRC2'.split()],axis=0)**(1/3)
        for x,y in [('SLC1A2','SLC1A3'),('SLC2A3','SLC2A1'),('GYS1','PYGB'),('PDK1','PDP1'),('PDK2','PDP1'),('PDK1','PDHA1'),('PDK2','PDHA1')]+[(g,k) for k in ['NEUR','OX'] for g in panel[:22]]:
            z=contrasts(t[x]/t[y],ctrl) if min(t[x])>0 and min(t[y])>0 else ['NA']*4
            rows.append([study,method,x,y,ctrl.sum(),len(ctrl)-ctrl.sum(),*z])
    save(out/'carbon168bulk.tsv','series scope numerator denominator ctrl loss ratio omit_low omit_high pairwise_lower',rows)
    nuclei(out)
