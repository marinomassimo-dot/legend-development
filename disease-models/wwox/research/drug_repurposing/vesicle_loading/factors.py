"""Mosaic assembly follow-up. Unit = descriptive guide by litter within shared strata."""
from assembly import new,targets
from common import *
from match import Screen
import sys
def folds(a):
    with np.errstate(divide='ignore',invalid='ignore'):
        return a[...,0,:]/a[...,1:,:].mean(-2)
def run(cache):
    p=cache/'mosaic/factors.npz'
    s=Screen(p)
    z=np.load(p)
    reads=targets+['Wwox','Gad2','Gad1','Synj1','Dnm1','Syt2']
    cols=np.column_stack([z[k] for k in reads])
    s.cols=np.c_[cols*1e6/s.dep[:,None],cols>0,cols]
    out=[];audit=[];age=[];signals=[]
    for site in ('PV','SST','all'):
     for state in ([0,1] if site=='PV' else [0]):
        s.strata(site,5,state)
        n=len(s.names)
        lit=np.unique(s.lit)
        l=len(lit)
        m=len(reads)
        assert np.all(lit==np.arange(2,10))
        a=np.zeros((n,l,3,3*m))
        u=np.zeros((n,l))
        for i in range(4,n):
            ix,w=s.matched(s.names[i])
            sub,wt=s.by_litter(ix,w)
            a[i]=sub.transpose(1,0,2)
            u[i]=wt[0]
            assert np.allclose(wt,u[i])
        with np.errstate(invalid='ignore',divide='ignore'):
            v=a/u[:,:,None,None]
            full=np.nansum(v,1)
            fc=folds(full)
            depth=folds(a.sum(1))
            L=np.sum(u>0,1)
            U=u.sum(1)
        np.savez_compressed(cache/(site+str(state)+'_factors.npz'),labels=s.names,genes=reads,a=a,u=u)
        for tag in ('Wwox','Dmxl2'):
            j=s.names.index(tag)
            ref=(U>=U[j]/2)&(U<=U[j]*2)&(L>=6)&(np.arange(n)!=j)
            lov=np.array([folds(np.nansum(np.delete(v[j],q,0),0)) for q in range(l)])
            e=folds(np.nansum(v[:,:3],1));b=folds(np.nansum(v[:,3:],1))
            ranks=[];first=[]
            for h,g in enumerate(reads):
                col=fc[ref,h]
                col=col[np.isfinite(col)]
                y=fc[j,h]
                pl=np.mean(col<=y)
                raw=a[j].sum(0)
                c=full[j,:,h]
                out.append([site,state,tag,g,U[j],L[j],y,depth[j,h],c[0]/c[1] if c[1] else np.nan,c[0]/c[2] if c[2] else np.nan,
                            np.nanmin(lov[:,h]),np.nanmax(lov[:,h]),e[j,h],b[j,h],len(col),pl,
                            *raw[:,2*m+h],fc[j,m+h],y/fc[j,m+h] if fc[j,m+h]>0 else np.nan])
                if g in new:
                    f=fc[ref,h]
                    ranks.append(np.where(np.isfinite(f),np.searchsorted(np.sort(col),f,side='right')/len(col),np.nan))
                    first.append(pl)
                if g in new+['Wwox']:
                    for k in range(l):
                        signals.append([site,state,tag,g,lit[k],u[j,k],*a[j,k,:,h+2*m],folds(a[j,k])[h]])
            i,jj=map(new.index,('Wdr7','Vma21'))
            q=np.stack(ranks,axis=1)
            q=q[np.isfinite(q).all(1)]
            pair=np.sort(q[:,[i,jj]],axis=1)
            anypair=np.sort(q,axis=1)[:,:2]
            obs=np.sort([first[i],first[jj]])
            audit.append([site,state,tag,*obs,len(q),np.sum((pair<=obs).all(1)),np.sum((anypair<=obs).all(1)),np.sum((anypair<=.1).all(1))])
    save('factors.tsv','site state guide gene support litters fold pooled non safe omitted_min omitted_max early late ref at_or_below target_weighted_umi non_weighted_umi safe_weighted_umi detection conditional',out)
    save('factors_audit.tsv','site state guide lower_rank other_rank complete comparable_fixed comparable_any any_pair_low_tenth',audit)
    save('factors_litters.tsv','site state guide gene litter support target_weighted_umi non_weighted_umi safe_weighted_umi fold',signals)
if __name__=='__main__':run(Path(sys.argv[1]))
