"""Separate relative cell identity from peptide content and Kv1 support. Same public sources as cycle 150."""
from identity150 import profiles,bysource,sys,Path,save,np,guide_meta,expand
from multi157 import readtissue,contrasts

def bulk(out):
    panel='SST PVALB GAD1 GAD2 SLC32A1 LHX6 KCNC1 KCNC2 SYT2 KCNA1 KCNA2 KCNA6 VIP'.split()
    rows=[]
    for study,method,t,ctrl in readtissue(panel):
        t['GAD']=t['GAD1']+t['GAD2']
        t['FAST']=t['KCNC1']+t['KCNC2']+t['SYT2']
        t['KV1']=t['KCNA1']+t['KCNA2']+t['KCNA6']
        for g,b in [('SST','PVALB'),('SST','GAD'),('PVALB','GAD'),('SST','LHX6'),('PVALB','LHX6'),
                    ('SST','FAST'),('PVALB','FAST'),('KV1','FAST'),('KCNA1','KCNA2'),('VIP','SST')]:
            z=contrasts(t[g]/t[b],ctrl) if min(t[b])>0 and min(t[g])>0 else ['NA']*4
            rows.append([study,method,g,b,ctrl.sum(),len(ctrl)-ctrl.sum(),*z])
    save(out/'pause173bulk.tsv','study scope numerator denominator ctrl loss ratio omit_lo omit_hi pairwise_lower',rows)

def run(cache,aux,out):
    bulk(out)
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    a.update(expand(cache,'convergence.sha256',d))
    labels=guide_meta(cache)[0]['predicted_subclass']['valCounts']
    sst=np.isin(cat[:,3],[i for i,(l,_) in enumerate(labels) if l.startswith('053 ')])
    core=ctx&inh
    a['GAD']=a['Gad1']+a['Gad2']
    a['FAST']=a['Kcnc1']+a['Kcnc2']+a['Syt2']
    a['KV1']=a['Kcna1']+a['Kcna2']+a['Kcna6']
    genes='Wwox Sst Pvalb Lhx6 GAD FAST Kcna1 Kcna2 Kcna6 KV1 Kcnc1 Kcnc2 Syt2'.split()
    values=np.column_stack([a[g]*1.e6/d for g in genes]+[pv.astype(float),sst.astype(float)])
    rows=[]
    for tag,m,meta in [('unfixed',core,state[:,[0,1,4,5]]),('fixed',core,state),
                       ('annotationPV',core&pv,state),('annotationSST',core&sst,state),
                       ('fast',groups['broad'],state[:,[0,1,4,5]])]:
        ix,t=bysource(m,u,d,meta,src,values)
        sources=sorted(t)
        target=ix[u[ix]==0]
        if len(sources)<3:continue
        family=np.array([lit[target[src[target]==s][0]] for s in sources])
        block=np.stack([t[s] for s in sources])
        def rates(b):
            z=b.mean(axis=0)
            with np.errstate(divide='ignore',invalid='ignore'):
                return z[0]/z[1:].mean(axis=0)
        ref=rates(block)
        parts=np.stack([rates(block[family!=f]) for f in np.unique(family)])
        for k,g in enumerate(genes+['PVclass','SSTclass']):
            lo,hi=(parts[:,k].min(),parts[:,k].max()) if np.isfinite(parts[:,k]).all() else ('NA','NA')
            count=int(a[g][target].sum()) if g in genes else int(values[target,k].sum())
            z=block.mean(axis=0)[:,k]
            rows.append([tag,len(target),len(sources),len(set(family)),g,count,*z,ref[k] if np.isfinite(ref[k]) else 'NA',lo,hi])
    save(out/'pause173.tsv','selection profiles mice litters marker n_or_umi target non safe ratio omit_litter_lo omit_litter_hi',rows)

if __name__=='__main__':run(*map(Path,sys.argv[1:]))
