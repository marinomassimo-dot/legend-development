"""Public mosaic. Restrict changes of control to fixed target cells. Run fixed301.py CACHE OUT."""
from mature284 import load,band,weighted,dump,Path,np,sys
def run(cache,out):
    x,d,mice,lit,tg,gg,pv,col=load(cache,'refine301.sha256')
    y=(x['Syt7']*1e6/d)[:,None]
    ctr=[gg.index(k)for k in ('Non_target','Safe_target')]
    target=gg.index('Wwox');data=[]
    for group,mask in [('PV',pv),('SST',~pv)]:
        def q(a,n):
            b=np.zeros(len(d),int)
            b[mask]=band(a[mask],n)
            return b
        keys=[mice,col('batch'),q(d,5)]
        means=[]
        for k in (keys,keys+[q(col('guideUMIs'),3)]):
            code=np.unique(np.column_stack(k),axis=0,return_inverse=True)[1].ravel()
            ids,w,v=weighted(y,mask&(np.isin(tg,[*ctr,target])),tg,ctr,code)
            z=np.zeros((len(d),4));z[ids]=np.column_stack([w,v[:,:,0]])
            means.append(z)
        both=np.stack(means)
        valid=both[:,:,0].min(axis=0)>0
        z=both[:,valid,:]
        assert np.allclose(z[0,:,1],z[1,:,1])
        a=np.zeros((2,int(mice.max())+1,4))
        for i in [0,1]:
            np.add.at(a[i],mice[valid],np.column_stack([z[:,:,0].min(0),z[:,:,0].min(0)[:,None]*z[i,:,1:]]))
        data.append(a)
    h=np.stack(data);assert np.allclose(h[:,0,:,[0,1]],h[:,1,:,[0,1]])
    keep=h[:,:,:,0].min((0,1))>0
    idx=np.flatnonzero(keep);reader=dict(zip(mice,lit))
    block=np.array([reader[j]for j in idx])
    z=h[:,:,keep,1:]/h[:,:,keep,:1]
    result=[]
    for j,key in [(1,'N'),(2,'S')]:
        def stat(p):
            x=z[:,:,p,:].sum(2)
            v=x[:,:,0]/x[:,:,j]
            return v[0]/v[1]
        point=stat(np.ones(len(block),bool))
        series=np.array([stat(block!=k)for k in np.unique(block)])
        delta=series[:,1]/series[:,0]
        result.append([key,len(idx),len(np.unique(block)),*point,point[1]/point[0],min(delta),max(delta)])
    dump(out/'fixed301.tsv','reference animals litters depth depth_guide quotient low high',result)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
