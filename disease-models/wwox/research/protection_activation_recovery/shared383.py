"""Public UCSC mosaic. Same primary labels as glucose383.py. CACHE OUT."""
import numpy as np
from glucose383 import *
from balance227 import support
import csv
def blocks(sets,src,lit,mat):
    out={}
    for s in sets:
        ids=np.concatenate(s);i=src[ids[0]]
        assert (src[ids]==i).all() and (lit[ids]==lit[ids[0]]).all()
        w=min(map(len,s))
        if i not in out:out[i]=[lit[ids[0]],np.zeros((3,mat.shape[1])),0,np.zeros(3)]
        out[i][1]+=w*np.array([mat[a].mean(0)for a in s])
        out[i][2]+=w;out[i][3]+=np.array(list(map(len,s)))
    return out
def run(c,out):
    gs,lab,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=fetch(c)
    assert np.all(inh[pv&ctx])
    ix=lambda g:x[:,gs.index(g)]
    genes=['Mpc2','Mpc1','Slc2a3','Slc16a7','Syt2','Gad2','Gad1','Slc32a1','Kcnb1','Kcnc1']
    mat=np.column_stack([*[ix(g)for g in genes],d,ix('Mpc1'),ix('Gad1')+ix('Gad2')])
    res=[]
    for bins in [5,1,10]:
        p=blocks(support(ctx&pv,cat,a,d,bins),src,lit,mat)
        for tag,mask in zip(('otherI','E'),(ctx&inh&~pv,ctx&exc)):
            o=blocks(support(mask,cat,a,d,bins),src,lit,mat)
            ids=sorted(set(p)&set(o))
            assert all(p[i][0]==o[i][0]for i in ids)
            names,group=np.unique([p[i][0]for i in ids],return_inverse=True)
            L=len(names)
            assert L>1
            keep=np.vstack([np.ones(L),np.ones((L,L))-np.eye(L)])
            rng=np.random.default_rng(383150)
            keep=np.vstack([keep,rng.multinomial(L,np.full(L,1/L),20000)])
            for policy in ['overlap','mouse','litter']:
                details=[];counts=[];sizes=[]
                for b in [p,o]:
                    z=np.stack([b[i][1] for i in ids])
                    counts.append(int(sum(b[i][3][0]for i in ids)))
                    sizes.append(sum(b[i][2]for i in ids))
                    if policy!='overlap':
                        z=z/np.array([b[i][2]for i in ids])[:,None,None]
                    if policy=='litter':z=z/np.bincount(group)[group,None,None]
                    tot=np.zeros((L,3,mat.shape[1]))
                    np.add.at(tot,group,z)
                    details.append((keep @ tot.reshape(L,-1)).reshape(-1,3,mat.shape[1]))
                for k,den in enumerate(['depth','Mpc1','Gad1+Gad2']):
                    if den=='Gad1+Gad2' and tag=='E':continue
                    for j,g in enumerate(genes):
                        if k>0 and g!='Mpc2':continue
                        if tag=='E'and g in ['Gad1','Gad2','Slc32a1']:continue
                        for comp,u,v in [('W/N',0,1),('W/S',0,2),('S/N',2,1)]:
                            with np.errstate(divide='ignore',invalid='ignore'):
                                r=[]
                                for arr in details:
                                    f=arr[:,:,j]/arr[:,:,len(genes)+k]
                                    r.append(f[:,u]/f[:,v])
                                f1,f2=r
                                q=f1/f2
                            valid=lambda u:u[np.isfinite(u)&(u>0)]
                            bs=valid(q[L+1:]);loo=valid(q[1:L+1])
                            metric=[f1[0],f2[0],q[0],min(loo,default=np.nan),max(loo,default=np.nan)]
                            metric.extend(np.quantile(bs,[.025,.975])if len(bs)else [np.nan,np.nan])
                            # Litter-specific ratios. Zero-support strata are excluded and counted.
                            vals=[]
                            for l in range(1,L+1):
                                vv=[t[0]-t[l]for t in details]
                                with np.errstate(divide='ignore',invalid='ignore'):
                                    f=[s[:,j]/s[:,len(genes)+k]for s in vv]
                                    vals.append((f[0][u]/f[0][v])/(f[1][u]/f[1][v]))
                            vals=valid(np.array(vals))
                            res.append([tag,bins,policy,g,den,comp,len(ids),L,*counts,*sizes,*[round(t,6)if np.isfinite(t)else 'NA'for t in metric],len(loo),len(bs),len(vals),int(sum(vals<1))])
    with (out/'shared383.tsv').open('w')as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('vs bins weight gene scale comparison mice litters taggedPV taggedOther supportPV supportOther ratioPV ratioOther relative loo_min loo_max low high valid_loo valid_draws valid_litters below_one'.split())
        w.writerows(res)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
