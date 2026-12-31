"""Public M1. Run with the scratch input of intensity377.py and output directory."""
from intensity377 import common,marks,defs,grid,resid,np,Path,sys,dump
from late357 import fit
def run(b,out):
    r,x,n,g,w,arr,z=common(b)
    loss=[];sgn=[]
    rng=np.random.default_rng(20261231)
    draws=rng.multinomial(len(w),w/len(w),size=5000)/len(w)
    for k,t in enumerate(grid):
        if t==500:continue
        if t in (300,800):
            for f,name in enumerate(defs):
                common_hit=(z[:,[0,-1],0,f]>=1).all(1)
                for scale in ['binary','count']:
                    y=z[:,k,1,f].astype(float)
                    if scale=='binary':y=(y>=3).astype(float)
                    for tag,keep in [('all',np.ones(len(g),bool)),('both',common_hit)]:
                        ids,grp=np.unique(g[keep],return_inverse=True)
                        a=resid(x[keep],grp)
                        for m in range(2):
                            u=arr[m,marks.index('Abcc8'),keep]
                            p=a@u
                            sgn.append([t,name,scale,tag,m,len(u),len(ids),y[keep].mean(),((a@y[keep])@p)/(p@p)*np.std(u)])
        if t==300:continue
        early=z[:,k,0,0]
        for j,name in enumerate(defs):
            y=(z[:,k,1,j]>=3).astype(float)
            for m in range(2):
                vec=[]
                for genes in [[],['Acan'],['Ethe1'],['Acan','Ethe1']]:
                    v=np.column_stack([x[:,:n],np.log1p(early),*[arr[m,marks.index(i)]for i in genes],early>=1,x[:,n:]])
                    err=[]
                    for i in range(len(w)):
                        p=fit(v,n+1+len(genes),y,(g!=i).astype(float))
                        test=g==i
                        err.append(np.mean((p[test]-y[test])**2))
                    vec.append(err)
                u=np.array(vec)
                means=u.mean(1)
                a=means[:3]-means[3]
                q=u[:3]-u[3]
                omit=(q.sum(1,keepdims=True)-q)/(len(w)-1)
                bs=draws@q.T
                pct=np.percentile(bs.min(1),[2.5,50,97.5])
                loss.append([t,name,m,*means,*a,a.min(),omit.min(),*pct,np.mean(bs.min(1)>0),int((q.min(0)>0).sum())])
    dump(out/'added378.tsv','pA rule mode baseline acan ethe1 both gain0 gainA gainE worst omit_min p025 median p975 fraction_above mice_above_all',loss)
    dump(out/'sign378.tsv','pA rule endpoint entry mode cells mice mean adjusted_slope',sgn)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
