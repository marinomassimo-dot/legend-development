"""Public cortical perturbation contrasts, descriptive outcome counts only. CACHE OUT."""
from pv366 import context,aligned,np,Path,sys
from scipy.stats import hypergeom
from work373 import dump
def run(cache,out):
    ctx=next(context(cache,'mosaic377.sha256',['CTX_PV']))
    _,targets,names,depth,y,code,keys,ctrl,pools=ctx
    w=targets.index('Wwox')
    group=[];overlap=[]
    for bins in [3,5,10]:
        val={}
        for t,ix,a,weight in aligned(ctx,bins):
            val[t]=(weight.sum()/3,np.stack([weight[a==i]@y[ix[a==i]] for i in range(3)]))
            if t==w:
                # The Wwox guides in overlap, one vote each.
                ids=ix[(a==0)&(weight>0)]
                assert np.all(weight[(a==0)&(weight>0)]==1)
                for g1,g2 in [('Ethe1','Acan'),('Ethe1','Kcnq5'),('Acan','Kcnq5'),('Ethe1','Gpx1')]:
                    x1,x2=y[ids][:,[names.index(g1),names.index(g2)]].T>0
                    for strata in [1,5,10]:
                        b=np.searchsorted(np.quantile(depth[ids],np.arange(1,strata)/strata),depth[ids])
                        mass=np.array([1.0])
                        for u in np.unique(b):
                            v=b==u
                            m,n,k=v.sum(),x1[v].sum(),x2[v].sum()
                            mass=np.convolve(mass,hypergeom.pmf(np.arange(min(n,k)+1),m,n,k))
                        assert np.isclose(mass.sum(),1)
                        j=int((x1&x2).sum())
                        overlap.append([bins,strata,g1,g2,len(ids),x1.sum(),x2.sum(),j,np.arange(len(mass))@mass,mass[:j+1].sum(),mass[j:].sum()])
        r,v=val[w]
        for factor in [1.5,2]:
            choose=[k for k,(m,_) in val.items() if k!=w and r/factor<=m<=r*factor]
            z=np.stack([v]+[val[k][1]for k in choose])
            for i,g in enumerate(['Ethe1','Acan','Gpx1','Kcnq5','Kcnc1']):
                x=z[:,:,names.index(g)]
                for label,den in [('nt',x[:,1]),('safe',x[:,2]),('avg',x[:,1:].mean(1))]:
                    mask=den>0
                    assert mask[0]
                    ratio=x[mask,0]/den[mask]
                    group.append([bins,factor,g,label,r,len(ratio)-1,ratio[0],int(sum(ratio[1:]>=ratio[0])),int(sum(ratio[1:]<=ratio[0])),*np.quantile(ratio[1:],[.1,.5,.9])])
    dump(out/'together378.tsv','depth overlap_depth first second n n1 n2 observed expected lower upper',overlap)
    dump(out/'background378.tsv','depth factor gene control support other ratio at_least at_most p10 p50 p90',group)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
