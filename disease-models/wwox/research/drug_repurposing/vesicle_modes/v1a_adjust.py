"""Refute a state inference, separate statistical support, weight and outcome change."""
from v1a import *
def main(d):
    a=loadsum(d);mask=np.isin(a['group'],['WWOX','control'])
    with h5py.File(d/'tian'/'tian_2021_crispri.h5ad','r')as h:
        names=h['var/_index'][:].astype(str)
        x=mat(h['X'],tuple(h['X'].attrs['shape'][::-1]))
        y=x[:,mask].toarray().astype(float)
    names=list(names);out=[]
    for size in [25,100,250]:
        z=[r for r in tsv('v1a_features.tsv')if int(r['size'])==size]
        log=np.log2(1+y*1e4/a['UMI'][mask])
        def side(s):return log[[names.index(r['symbol'])for r in z if (float(r['t'])>0)==s]].mean(0)
        sig=side(True)-side(False)
        ww=y[names.index('WWOX')]*1e6/a['UMI'][mask]
        va=y[names.index('ATP6V1A')]*1e6/a['UMI'][mask]
        X=np.stack([sig,ww,va],axis=1)
        for tag in ['depth','state','quality']:
            b=cuts(a);keep=strat(a,mask,b[tag]);good=np.zeros(len(y.T),bool)
            for part in keep:
                for v in part:good[v]=True
            allb=strat(a,mask,b['lane'])
            inter=[[v[good[v]] for v in bb]for bb in allb]
            inter=[bb for bb in inter if all(len(i)>0 for i in bb)]
            for arm,group in [('full',allb),('restricted',inter),('balanced',keep)]:
                w,parts,sd=setup(X,group)
                ns=[sum(len(x[i])for x in group)for i in range(3)]
                deltas=w@X
                ctrl=-np.minimum(w[2],0)@X
                out.append([size,tag,arm,*ns,*deltas[:,0],deltas[2,0]/sd[2,0],ctrl[1],deltas[2,1],1+deltas[2,1]/ctrl[1],ctrl[2],deltas[2,2],1+deltas[2,2]/ctrl[2]])
    write('v1a_support','size spec arm n1 n2 ctrl d1 d2 pooled z WWOXref WWOXdiff WWOXratio V1Aref V1Adiff V1Aratio',out)
if __name__=='__main__':main(Path(sys.argv[1]))
