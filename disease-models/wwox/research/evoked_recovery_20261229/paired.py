"""Cross-cell-class sensitivity in the UCSC mosaic. Regions are linked only at animal level."""
from mosaic_contrast import data,download,np,sys,Path,tab,bands
from orthogonal import targets
import csv
def source_means(args,sel,n=5,names=('Slc4a10','Slc4a8','Wwox'),counts=False):
    group,lookup,cat,lit,u,tx,regs=args
    use=sel&np.isin(group,[lookup.index("Wwox"),2,3])
    a=group[use].copy()
    a[a>3]=0
    a[a==2]=1
    a[a==3]=2
    _,code=np.unique(np.column_stack((cat[use],bands(u[use],n))),axis=0,return_inverse=True)
    sizes=np.bincount(3*code+a,minlength=3*(code.max()+1)).reshape(-1,3)
    w=sizes.min(1)[code]/sizes[code,a]
    res={}
    src=cat[use,0]
    values=tx[use][:,[targets.index(i) for i in names]]*1e6/u[use,None]
    if counts:
        measured=tx[use][:,[targets.index(i) for i in names]]
        C=np.stack([((w>0)&(a==h)).astype(int) for h in range(3)])
        return (C@measured).astype(int),C@(measured>0)
    for j in np.unique(src[w>0]):
        ids=src==j
        z=np.stack([w*ids*(a==h) for h in range(3)])
        assert np.allclose(z.sum(1),z.sum()/3)
        res[j]=(lit[use][ids][0],z.sum()/3,(z@values)/(z.sum()/3))
    return res
def ratio(y):
    val=y[:,0]/y[:,1]
    return np.array([val[0]/val[1:].mean(),val[0]/val[1],val[0]/val[2],y[0,2]/y[1:,2].mean()])
def compare(args):
    results=[]
    for n in [3,5,10]:
        m={k:source_means(args,v,n) for k,v in args[-1].items()}
        for s,t in [('CTX_Glut','CTX_PV'),('HIP_Glut','CTX_PV'),('CTX_Glut','CTX_GABA'),('HIP_Glut','CTX_Glut')]:
            shared=sorted(m[s].keys()&m[t].keys())
            l=np.array([m[s][k][0] for k in shared])
            count=np.array([min(m[s][k][1],m[t][k][1]) for k in shared])
            ys=np.array([[m[g][k][2] for k in shared] for g in [s,t]])
            for mode,w in [('mouse',np.ones_like(count)),('minimum',count),('litter',1/np.bincount(l)[l])]:
                def score(weights):
                    means=np.average(ys,axis=1,weights=weights)
                    p,q=map(ratio,means)
                    return [p[0],q[0],p[0]/q[0],p[1]/q[1],p[2]/q[2],p[3],q[3]]
                omissions=np.array([score(w*(l!=li)) for li in np.unique(l)])
                results.append([s,t,n,mode,len(l),len(np.unique(l)),count.sum(),*score(w),
                                omissions[:,2].min(),omissions[:,2].max(),int(((omissions[:,0]>1)&(omissions[:,1]<1)).sum())])
    return results
def peers(out):
    rows=list(csv.DictReader((out/'background.tsv').open(),delimiter='\t'))
    def use(r):
        return float(r['weight'])>=30 and int(r['mice'])>=10 and min(int(r['raw10']),int(r['raw8']))>0 and all(r[k]!='NA' and float(r[k])>0 for k in ('ratio','ratio_N','ratio_S'))
    names=['HIP_Glut','CTX_Glut','CTX_GABA','CTX_PV']
    sets={k:{r['assignment']:r for r in rows if r['region']==k and use(r)} for k in names}
    for a,b in [('CTX_Glut','CTX_PV'),('HIP_Glut','CTX_PV')]:
        x,y=sets[a],sets[b]
        same=(x.keys()&y.keys())-{'Wwox'}
        for mode in ['all','similar']:
            def near(k,d):return abs(np.log2(float(d[k]['weight'])/float(d['Wwox']['weight'])))<=0.5
            ids=[k for k in same if mode=='all' or (near(k,x) and near(k,y))]
            for col in ['ratio','ratio_N','ratio_S']:
                def g(d,k):return float(d[k][col])
                h,j=g(x,'Wwox'),g(y,'Wwox')
                yield [a,b,mode,col,h,j,h/j,len(ids),sum(g(x,k)/g(y,k)>=h/j for k in ids),sum(g(x,k)>=h and g(y,k)<=j for k in ids)]
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    download(cache)
    tab(out/'paired.tsv','first second bins weighting mice litters minimum_weight fold1 fold2 relative vs_N vs_S Wwox1 Wwox2 omit_low omit_high opposed_omissions',compare(data(cache)))
    tab(out/'cross.tsv','first second coverage control fold1 fold2 relative peers as_far_relative as_far_both',peers(out))
