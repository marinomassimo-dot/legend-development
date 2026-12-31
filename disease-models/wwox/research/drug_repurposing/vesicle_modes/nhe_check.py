"""Audit conditionality of an exploratory endomembrane signal."""
from feature_null import *
import carrier
def cells(d):
    a=loadsum(d);u=a['UMI'];lab=a['guide'];g=a['group'];depth=cuts(a)['depth']%4
    rows=[]
    for f in ('SLC9A7','SLC9A6','SLC9A9','ATP6V1A','HCN1','GSR','WWOX','GLS'):
        x=a[f]
        for j in ('control','WWOX','WWOX_i3','WWOX_i4'):
            b=(g==j)|(lab==j)
            v=x*1e6/u
            for name,t in [('all',b),('qc15',b&(a['genes']>2000)&(a['mt']<15)),('no_low',b&(depth>0)),('trim_max',b&(np.arange(len(u))!=np.argmax(v*b)))]+[(str(k),b&(depth==k))for k in range(4)]:
                hit=t&(x>0)
                rows.append([f,j,name,t.sum(),hit.sum(),hit.sum()/t.sum(),x[t].sum(),u[t].sum(),v[t].mean(),v[hit].mean()if hit.any()else None,x[t].sum()*1e6/u[t].sum(),v[t].max()/v[t].sum()if hit.any()else None])
    write('nhe_cells','gene group subset n positives detection hits mass CPM_cell CPM_positive CPM_umi top_fraction',rows)
def cross(base):
    out=[]
    for name,labs,z,tr,wt,loss in carrier.data(base):
        a=[i for i,k in enumerate(labs)if k.startswith(wt)]
        b=[i for i,k in enumerate(labs)if k.startswith(loss)]
        features=[s for s in z if min(z[s][a+b])>0]
        arr=np.log2(np.array([z[s][a+b]for s in features]))
        dif=np.median(arr-arr.mean(1,keepdims=True),0)
        for f in ['SLC9A7','SLC9A6','SLC9A9','ATP6V1A','HCN1','WWOX','GLS','GSR']:
            if f not in features:continue
            t=arr[features.index(f)]-dif
            j=np.arange(len(t));w=j<len(a)
            def val(q):return 2**(t[~w&q].mean()-t[w&q].mean())
            e=[val(j!=r)for r in j]
            out.append([name,f,len(a),len(b),len(features),val(j>=0),min(e),max(e)])
    write('nhe_models','model gene ref loss measured fold low high',out)
def drop(d):
    genes,p,m,f=setup_features(d);peers=np.setdiff1d(np.arange(len(genes)),p)
    dist,ids=cKDTree(f[peers]).query(f[p],k=10)
    q=(dist[:,9]<=.5);out=[]
    for gene in list(genes[p[q]])+['none']:
        keep=q&(genes[p]!=gene)
        v,c=score(m[p[keep]].sum(0))
        out.append([gene,keep.sum(),v,c])
    write('nhe_omit','omitted retained cosine positive',out)
if __name__=='__main__':
    d=Path(sys.argv[1]);cells(d);cross(Path(sys.argv[2]));drop(d)
