"""Empirical background for Slc38a1 to Slc38a2. Tightly matched animals, fixed control-defined depth strata."""
from route import *
def matched(args,region,bins):
    guides,names,cat,lit,u,tx,regs=args
    use=np.flatnonzero(regs[region])
    code=guides[use];dep=u[use]
    bands=np.searchsorted(np.quantile(dep[code<4],np.arange(1,bins)/bins),dep)
    xs=tx[use][:,[panel.index(g) for g in ['Slc38a1','Slc38a2']]].astype(float)
    val=xs*1e6/dep[:,None]
    keys,grp=np.unique(np.column_stack([cat[use],bands]),axis=0,return_inverse=True)
    ref=np.zeros((len(keys),2))
    summ=np.zeros((len(keys),2,2))
    for j in range(2):
        ii=code==j+2
        np.add.at(ref[:,j],grp[ii],1)
        np.add.at(summ[:,j],grp[ii],val[ii])
    avg=summ/np.maximum(ref[:,:,None],1)
    avail=np.flatnonzero((ref.min(1)[grp]>0)&(code>=4))
    ordered=avail[np.argsort(code[avail])]
    ans={}
    for sl in np.split(ordered,np.flatnonzero(np.diff(code[ordered]))+1):
        if not len(sl):continue
        label=names[code[sl[0]]]
        _,key,num=np.unique(grp[sl],return_inverse=True,return_counts=True)
        w=np.minimum(num[key],ref[grp[sl]].min(1))/num[key]
        if w.sum()<30:continue
        data=np.column_stack([val[sl],avg[grp[sl]].reshape(len(sl),-1)])
        animals,idx=np.unique(cat[use[sl],0],return_inverse=True)
        count=np.bincount(idx,weights=w)
        a=np.zeros((len(count),6))
        np.add.at(a,idx,w[:,None]*data)
        ans[label]={i:(m,tuple(row.reshape(3,2)/m),l) for i,m,row,l in zip(animals,count,a,[lit[use[sl[t]]] for t in np.unique(idx,return_index=True)[1]])}
    return ans
def report(args,n):
    a=matched(args,'CTX_PV',n)
    b=matched(args,'CTX_Glut',n)
    for name in sorted(a.keys()&b.keys()):
        mice=sorted(a[name].keys()&b[name].keys())
        if len(mice)<10:continue
        support=[sum(m[name][i][0] for i in mice) for m in [a,b]]
        if min(support)<30-1e-6:continue
        y=np.array([[m[name][i][1] for i in mice] for m in [a,b]])
        lit=np.array([a[name][i][2] for i in mice])
        if y.mean(1).min()<=0:continue
        def stat(v):
            f=v[:,:,0]/v[:,:,1]
            score=f[:,0]/f[:,1:].mean(1)
            y=f[:,0,None]/f[:,1:]
            d=v[:,0,:]/v[:,1:,:].mean(1)
            return [*score,score[0]/score[1],*y[0],*(y[0]/y[1]),*d[0],*d[1]]
        yield [n,name,len(mice),len(set(lit)),*support,*stat(y.mean(1))]
def main(d,out):
    prepare(d);args=data(d)
    rows=[];summary=[]
    for n in (3,5,10):
        r=list(report(args,n));rows+=r
        w=next(t for t in r if t[1]=='Wwox')
        for floor in [30,60]:
            if min(w[4:6])<floor:continue
            for near in [0,1]:
                peers=[t for t in r if t[1]!='Wwox' and min(t[4:6])>=floor and (not near or all(abs(np.log2(t[i]/w[i]))<=.5 for i in [4,5]))]
                summary.append([n,floor,near,len(peers),*[sum(t[j]>=w[j] for t in peers) for j in [6,8,9,10,11,12]],sum(t[13]>=w[13] and t[14]<=w[14] for t in peers)])
    tab(out/'route_guides.tsv','bins assignment mice litters PV_weight Glut_weight PV Glut relative PV_N PV_S relative_N relative_S PV_a1 PV_a2 Glut_a1 Glut_a2',rows)
    tab(out/'route_background.tsv','bins floor near n as_PV as_relative as_PV_N as_PV_S as_relative_N as_relative_S as_both_terms',summary)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
