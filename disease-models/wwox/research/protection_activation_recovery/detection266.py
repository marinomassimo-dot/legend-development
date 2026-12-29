"""Decompose matched expression into detection and positive signal for selected genes.
Same weighted estimand and inputs as wtransfer265.py. python3 detection266.py MOSAIC AUX OUT.
"""
from wtransfer265 import *
def decompose(cache,aux,out):
    gs,arm,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=matrix(cache)
    t=np.load(aux/'context249.npz')
    for k,j in [('source',src),('depth',d),('arm',a)]:assert np.array_equal(t[k],j)
    tab=[]
    for group,mask,cols,bins in [('PV',ctx&pv,cat,5),('PV',ctx&pv,cat,10),
         ('within',ctx&pv&t['passes'],np.c_[cat[:,:3],t['subtype']],5),
         ('otherI',ctx&inh&~pv,cat,5),('E',ctx&exc,cat,5)]:
        sets=support(mask,cols,a,d,bins)
        w=np.array([min(map(len,z))for z in sets])
        lt=np.unique([lit[s[0][0]]for s in sets])
        u=np.zeros((len(lt),3,len(gs),3))
        for wt,h in zip(w,sets):
            for j,sub in enumerate(h):
                ind=np.where(lt==lit[sub[0]])[0][0]
                u[ind,j]+=wt*np.stack([np.ones(len(gs)),(x[sub]>0).mean(0),(1e6*x[sub]/d[sub,None]).mean(0)],1)
        def ratio(z):
            hits=z[...,1]/z[...,0]
            vals=z[...,2]/z[...,0]
            pos=np.divide(vals,hits,out=np.full_like(vals,np.nan),where=hits>0)
            return np.stack([hits,pos,vals],-1)
        st=u.sum(0);pred=ratio(st)
        for i,k in enumerate(gs):
            for j,name in [(1,'non'),(2,'safe')]:
                c=pred[0,i];ref=pred[j,i];rel=c/ref
                om=ratio(st-u)[:,[0,j],i,:]
                r=om[:,0]/om[:,1]
                if np.isfinite(rel).all():assert np.isclose(rel[0]*rel[1],rel[2])
                tab.append([group,bins,k,name,w.sum(),*c,*ref,*rel,*r.min(0),*r.max(0)])
    dump(out/'detection266.tsv','group bins feature control support f_guide pos_guide avg_guide f_ctrl pos_ctrl avg_ctrl f_ratio pos_ratio average_ratio f_min pos_min avg_min f_max pos_max avg_max',tab)
if __name__=='__main__':decompose(*map(Path,sys.argv[1:]))
