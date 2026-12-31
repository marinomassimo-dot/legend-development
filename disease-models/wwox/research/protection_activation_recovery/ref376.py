"""Public P17 held-out abundance and marker selection with no shared division."""
from unscaled376 import errors,design,pinned,Path,np,sys,dump
from collections import defaultdict
class All:
    def __contains__(self,name):return True
def run(out):
    _,paths=pinned()
    info=[]
    for st,c,x in design(paths,All()):
        y=defaultdict(lambda:np.zeros(len(c)))
        for g,k,_,v in x.values():
            if k=='protein_coding':y[g]+=v
        info.append((y,c,x['ENSMUST00000025202'][3],x['ENSMUST00000160433'][3]))
    keep=sorted(set.intersection(*[{g for g,v in y.items() if min(v)>=1 and g!='KCNC1'}for y,*_ in info]))
    tr=['PVALB','KCNC2','SYT2','GAD1','MBP','ACAN','NPTX2','KCNQ5','GPX1','ABCC8','KCNJ11','NPTN','KCNC4','GAD2','SLC12A5','SST']
    res=[];training=[]
    for reg,ds in [('hippo',info[:3]),('cortex',info[3:])]:
        l,s=[np.concatenate([q[t] for q in ds])for t in (3,2)]
        model=np.concatenate([np.repeat(i,len(q[1]))for i,q in enumerate(ds)])
        rec=np.arange(len(s))
        a=np.array([np.concatenate([u[0][g]for u in ds])for g in keep])
        for method,fold in [('single',rec)]+([('model',model)] if reg=='hippo' else []):
            base,err=errors(fold,l,s,a)
            mae=np.abs(err).mean(1)
            ii=np.argsort(mae,kind='stable')
            for ix in list(dict.fromkeys([keep.index(k)for k in tr if k in keep]+list(ii[:10]))):
                res.append([reg,method,keep[ix],len(keep),np.mean(abs(base)),mae[ix],int((mae<mae[ix]-1e-10).sum()),int((mae<mae[ix]+1e-10).sum()),int((mae<np.mean(abs(base))).sum())])
            if method=='model':
                for i in np.unique(model):
                    train=model!=i
                    _,e=errors(model[train],l[train],s[train],a[:,train])
                    inner=np.mean(abs(e),axis=1)
                    top=int(np.argmin(inner))
                    test=np.mean(abs(err[:,~train]),axis=1)
                    pv=keep.index('PVALB')
                    training.append([i,keep[top],inner[top],test[top],np.mean(abs(base[~train])),inner[pv],test[pv],int((inner<inner[pv]).sum())+1])
    dump(out/'ref376.tsv','region split marker eligible baseline mae better at_least better_than_base',res)
    dump(out/'select376.tsv','omitted_model selected inner outer baseline pv_inner pv_outer pv_rank',training)
if __name__=='__main__':run(Path(sys.argv[1]))
