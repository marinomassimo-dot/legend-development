"""Descriptive coverage for cycle 126. RT-ZI is a mixed annotation."""
from asc import load,match,guide_meta,np,save,sys,Path


def run(cache,out):
    a,arms,depth,litter,cat,ctx,exc,inh,pv,sst,th,nn=load(cache,'skpanel.sha256')
    labels=guide_meta(cache)[0]
    rtcode=[i for i,(l,_) in enumerate(labels['predicted_subclass']['valCounts'])
            if l.startswith('093 RT-ZI')]
    assert len(rtcode)==1
    rt=th&inh&(cat[:,3]==rtcode[0])
    rows=[]
    for group,sel in [('RT_ZI',rt),('TH_inh',th&inh),('TH_exc',th&exc),
                      ('CTX_PV',ctx&inh&pv),('CTX_SST',ctx&inh&sst)]:
        for bins in ((5,3,10) if group=='RT_ZI' else (5,)):
            ix,w,_=match(sel,bins,arms,depth,cat)
            arm=arms[ix]
            if sum(w[arm==0])<5:continue
            local={k:y[ix]*1e6/depth[ix] for k,y in a.items()}
            local['Gad']=local['Gad1']+local['Gad2']
            def calc(use):
                vals={}
                for k,r in local.items():
                    y=np.array([np.average(r[q],weights=w[q])
                             for j in range(3) for q in [use&(arm==j)]])
                    vals[k]=np.append(y,y[1:].mean())
                for num,den in [('Kcnn2','Cacna1i'),('Kcnn2','Cacna1h'),('Pvalb','Gad')]:
                    if min(vals[den])>0:vals[num+'/'+den]=vals[num]/vals[den]
                return vals
            m=calc(arm>=0)
            om=[calc(litter[ix]!=l) for l in set(litter[ix]) if len(set(litter[ix]))>1]
            for k,y in m.items():
                pos=local[k.split('/')[0]]>0
                lo=[z[k][0]/z[k][-1] for z in om if k in z and z[k][-1]>0]
                ratio=[y[0]/v if v>0 else 'NA' for v in y[1:]]
                rows.append([group,bins,k,*np.bincount(arm),len(set(litter[ix])),w[arm==0].sum(),
                             *[sum(pos[arm==j]) for j in range(3)],*y,*ratio,
                             min(lo,default='NA'),max(lo,default='NA')])
    save(out/'sk.tsv','group bins gene W_n N_n S_n litters weight W_detect N_detect S_detect W N S combined vs_N vs_S fold min max',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
