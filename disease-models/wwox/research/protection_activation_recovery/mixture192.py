"""Two-source composition sensitivity calibrated to Pvalb, never a cell count.
Run from the root with IG1_CACHE and OUT using the public tables pinned by 176 and 181.
"""
from ksplice192 import *
from tissue176 import readtissue
model={'GSE158681':('HPC','S',1),'GSE158681-nestin':('HPC','N',1),
       'GSE158681-null':('HPC','global',1),'GSE158682':('CTX','S',2)}
refs={'syn':['SYN1','SNAP25','MAP2','SYT1'],'inhibitory':['GAD1','GAD2','SLC32A1']}
def compare(cache,out):
    info=readpath(cache)
    ids=sorted(info,key=lambda x:len(info[x][0]))
    rows=[]
    for study,scale,t,ctrl,mat in readtissue(['PVALB','KCNC1',*sum(refs.values(),[])]):
        if study not in model or scale!='coding':continue
        region,fam,num=model[study]
        path,=list(cache.glob('GSE15868'+str(num)+'*TPM*gz'))
        with gzip.open(path,'rt')as f:
            rd=csv.reader(f,delimiter='\t')
            names=next(rd)[3:]
            keep=np.array([i for i,n in enumerate(names) if
                     (n.startswith(('S_Ctrl_','S_KO_','CRTX_S_Ctrl_','CRTX_S_KO_')) if fam=='S' else
                      n.startswith(('WT_','KO_') if fam=='global' else ('N_Ctrl_','N_KO_')))])
            values={r[0].split('.')[0]:np.array(r[3:],float)[keep] for r in rd if r[0].split('.')[0] in ids}
        x,y=[values[i] for i in ids]
        assert np.allclose(x+y,t['KCNC1'])
        assert all(('Ctrl' in names[i] or 'WT' in names[i])==c for i,c in zip(keep,ctrl))
        for omit in range(-1,len(ctrl)):
            sel=np.arange(len(ctrl))!=omit
            c=ctrl[sel]
            m=mat[:,sel]
            positive=m[np.all(m>0,axis=1)]
            norms={'center':np.median(positive/np.exp(np.log(positive).mean(1))[:,None],axis=0)}
            norms.update({lab:np.prod([t[k][sel] for k in keys],axis=0)**(1/len(keys)) for lab,keys in refs.items()})
            for ref,v in norms.items():
                profiles=np.stack([z[sel]/v for z in [t['PVALB'],x,y]])
                for func in ['arithmetic','geometric']:
                    agg=lambda a:a.mean(1) if func=='arithmetic' else np.exp(np.log(a).mean(1))
                    b=agg(profiles[:,c]);u=agg(profiles[:,~c])
                    p,short,long=u/b
                    # Affected source scales with Pvalb. Background is unchanged after normalization.
                    # Component weight w = (1 - observed ratio)/(1 - p).
                    weights=(1-u[1:]/b[1:])/(1-p)
                    feasible=int((weights>=0).all() and (weights<=1).all())
                    ctrl_share=b[2]/b[1:].sum();loss_share=u[2]/u[1:].sum()
                    bound=abs((1-np.sqrt(p))/(1+np.sqrt(p)))
                    if feasible:
                        fixed=b[1:]*(1-weights);affected=b[1:]*weights
                        assert np.allclose(fixed+p*affected,u[1:])
                        props=[affected[1]/sum(affected),fixed[1]/sum(fixed)]
                    else:props=['NA','NA']
                    rows.append([region,fam,ref,func,omit,p,short,long,ctrl_share,loss_share,bound,
                                  int(abs(loss_share-ctrl_share)<=bound),*weights,feasible,*props])
    write_table(out/'mixture192.tsv','region model ref mean omitted PV_proxy short_fold long_fold ctrl_share loss_share share_only_bound inside_bound short_affected long_affected fits required_PV_share required_other_share',rows)
if __name__=='__main__':compare(*map(Path,sys.argv[1:]))
