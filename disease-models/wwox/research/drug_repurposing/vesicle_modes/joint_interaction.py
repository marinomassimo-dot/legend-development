"""Conditional joint count contrast. Compute the common-odds null exactly given the total number of doubles."""
from joint_marker import *
def check(path):
    f=np.load(path); z,d,nm,arm=[f[i]for i in ('z','d','names','arm')]
    nm=list(nm)
    idx=lambda s:[nm.index(g) for g in s.split()if g in nm]
    i,j=idx('PPARA ATP6V0E')
    complexity=(z>0).sum(0)-(z[i]>0)-(z[j]>0)
    dep=d-z[i]-z[j]
    L=[]
    for b,w in gate(z,d,nm,arm):
        if b[0]!='astro':continue
        use=np.flatnonzero(w.sum(1)>0)
        for nb in (6,12,24):
            for mode in ('depth','depth2','features','home','response','independent','hybrid'):
                marks=mods.get(mode,'')
                v=dict(depth=d,features=complexity).get(mode,dep)
                band=np.searchsorted(np.quantile(v[use],np.arange(1,nb)/nb),v)
                second=np.zeros(len(d))
                if mode=='hybrid':
                    for r in range(nb):
                        q=use[band[use]==r]
                        second[q]=complexity[q]>=np.median(complexity[q])
                bins=defaultdict(list)
                for u in use:
                    bins[arm[u],band[u],second[u],tuple(z[idx(marks),u]>0)].append(u)
                pm=[np.ones(1),np.ones(1)];joint=[0,0];nn=[0,0]
                for key,sel in bins.items():
                    a=key[0];r=z[i,sel]>0;t=z[j,sel]>0
                    joint[a]+=int((r&t).sum())
                    if r.any() and t.any():
                        pm[a]=np.convolve(pm[a],hypergeom.pmf(np.arange(min(r.sum(),t.sum())+1),len(r),r.sum(),t.sum()))
                        if not r.all()and not t.all():nn[a]+=1
                def conditional(total):
                    k=np.arange(len(pm[1]));ok=(total>=k)&(total-k<len(pm[0]));k=k[ok]
                    w=pm[1][k]*pm[0][total-k]
                    assert w.sum()>0
                    return k,w/w.sum()
                k,p=conditional(sum(joint));obs=joint[1]
                upper=lambda x:p[k>=x].sum()
                lo,hi=-20.,20.
                for _ in range(80):
                    mid=(lo+hi)/2
                    f=p*np.exp(mid*(k-obs))
                    if (k-obs)@f>0:hi=mid
                    else:lo=mid
                L.append([b[1],nb,mode,*nn,*joint,k@p,obs-k@p,np.exp(mid) if abs(mid)<19.99 else None,upper(obs),upper(obs-1),upper(obs-2)])
    write('glial_interaction','depth bins method varyingCtrl varyingLoss ctrl loss expectedLoss excess conditionalOddsRatio upperTail switchOne switchTwo',L)
if __name__=='__main__':check(Path(sys.argv[1]))
