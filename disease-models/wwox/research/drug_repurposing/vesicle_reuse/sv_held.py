"""Post hoc localization, not biological replication. No individual identifiers exported."""
from adaptor import np,sys,Path,band,save,root
from paired_summary import read
from collections import defaultdict
sys.path.insert(0,str(root.parent/'vesicle_loading'))
import nuclear_balance as nb
def hip(path):
    z=np.load(path/'mix.npz')
    t=z['t'];b=~z['I']&~z['cx'];u=np.flatnonzero(b)
    wk=list(z['labels']).index('Wwox');d=z['dep'][u];g=z['gu'][u]
    code=[z[k][u]for k in ('source','batch','group','sub')]+[band(d,5),band(g,3)]
    use=(code[3]==list(z['subnames']).index('016 CA1-ProS Glut'))&np.isin(t[u],[wk,2,3])
    ix=u[use]
    y=1e6*np.stack([z['Wwox'][ix],z['Sv2a'][ix],z['Syp'][ix].astype(float)+z['Vamp2'][ix]+z['Syn1'][ix],z['Syt1'][ix].astype(float)+z['Stxbp1'][ix]+z['Snap25'][ix]],1)/d[use,None]
    out=[]
    for nc in [6,5,4]:
        j=np.unique(np.stack(code[:nc],1)[use],axis=0,return_inverse=True)[1].ravel()
        tab=defaultdict(lambda:defaultdict(list));p=[wk,2,3]
        for i,k in enumerate(j):tab[k][t[ix[i]]].append(i)
        h=[k for k in tab if all(v in tab[k]for v in p)]
        q=np.array([[y[tab[k][v]].mean(0) for v in p]for k in h]);w=np.array([min(len(tab[k][v]) for v in p)for k in h])
        f=ix[[tab[k][wk][0]for k in h]];fam=z['lit'][f];age=z['age'][f]
        tests={'all':w}
        for n,k in enumerate(np.unique(fam)):tests['omit'+str(n)]=w*(fam!=k)
        for k in np.unique(age):tests['age'+str(k)]=w*(age==k)
        for test,weight in tests.items():
            a,r,s=np.average(q,axis=0,weights=weight);m=a/np.sqrt(r*s)
            out.append(dict(nkeys=nc,test=test,mass=sum(weight),wwox=m[0],sv=m[1],relative=m[1]/m[2],release=m[1]/m[3]))
    save('sv_local.tsv',out)
def p17(path):
    a=np.load(path/'nuclear.npz');z,d,names,arm=(a[k]for k in ('z','d','names','arm'));names=list(names)
    idx=lambda s:[names.index(g) for g in s.upper().split()]
    def pos(s):return (z[idx(s)]>0).sum(0)>=2
    get=lambda s:z[idx(s)].astype(float).sum(0)
    exc=pos(nb.groups['exc'])&~np.any([pos(u) for k,u in nb.groups.items()if k!='exc'],axis=0)&(d>=500)
    w,g,p=[get(k)>0 for k in ['WFS1','GRIK4','PROX1']]
    out=[]
    for name,b in [('narrow',w&~g&~p),('Wfs1',w),('rest',~w),('DGproxy',p&~w&~g),('all',exc)]:
        u=np.flatnonzero(b&exc)
        state=[get('Dcx Sox11')[u]>0,get('Calb1')[u]>0,p[u],g[u]]
        for mode,code in [('depth',[band(d[u],6)]),('state',[band(d[u],6),*state]),('mature',[band(d[u],6),*state,band(get('Syn1 Syt1 Snap25 Stxbp1')[u]/d[u],3)])]:
            h=np.unique(np.stack(code,1),axis=0,return_inverse=True)[1].ravel()
            n=np.array([np.bincount(h[arm[u]==v],minlength=h.max()+1) for v in (0,1)])
            wt=n.min(0);assert wt.sum()
            q=[];det=[];obs=[];counts=[];maxw=[]
            k=names.index('SV2A')
            for v in [0,1]:
                j=(wt[h]>0)&(arm[u]==v);t=u[j];a=wt[h[j]]/n[v,h[j]];a/=a.sum()
                y=z[:,t];q.append(y@(1e6*a/d[t]));det.append((y>0)@a)
                obs.append(len(t));counts.append(int(y[k].sum()))
                maxw.append(max(y[k]*a/d[t])/sum(y[k]*a/d[t]) if sum(y[k])else None)
            assert q[0][k]>0
            ref=lambda s:q[1][idx(s)].sum()/q[0][idx(s)].sum()if q[0][idx(s)].sum()else None
            ratio=ref('Sv2a')
            for match in [1.5,2]:
                keep=(q[0]>=q[0][k]/match)&(q[0]<=q[0][k]*match)&(det[0]>=det[0][k]/match)&(det[0]<=det[0][k]*match);keep[k]=False
                out.append(dict(group=name,mode=mode,window=match,ctrl=obs[0],loss=obs[1],mass=sum(wt),ctrlUMI=counts[0],lossUMI=counts[1],largestC=maxw[0],largestK=maxw[1],sv=ratio,wwox=ref('Wwox'),relative=ratio/ref('Syp Syn1 Vamp2'),release=ratio/ref('Syt1 Snap25 Stxbp1'),peers=keep.sum(),atOrBelow=sum(q[1][keep]<=q[0][keep]*ratio)))
    save('sv_transfer.tsv',out)
if __name__=='__main__':hip(Path(sys.argv[1]));p17(Path(sys.argv[2]))
