"""Mechanism challenge on a selected signature. Prefixes group symbols and do not verify protein function."""
from v1a import *
def family(d):
    a=loadsum(d)
    row=[r for r in tsv('v1a_features.tsv')if r['size']=='100']
    up=np.array([float(t['diff'])>0 for t in row])
    g=[t['symbol']for t in row]
    source=np.array([[float(r[x])for r in row]for x in ['diff','stress']])
    def rib(s):return s.startswith(('RPL','RPS'))
    def syn(s):return s.startswith(('RPL','RPS','MRP','EEF','EIF','MT-'))
    with h5py.File(d/'tian'/'tian_2021_crispri.h5ad','r')as h:
        names=h['var/_index'][:].astype(str)
        x=mat(h['X'],tuple(h['X'].attrs['shape'][::-1]))
        idx={s:j for j,s in enumerate(names)}
        cnt=x[[idx[k]for k in g]].toarray().astype(float)
        rc=x[[j for j,k in enumerate(names)if rib(k)]].sum(0).A1
    assert min(a['UMI']-rc)>0
    values=dict(standard=np.log2(1+cnt*1e4/a['UMI']),CPM=cnt*1e6/a['UMI'],alternative=np.log2(1+cnt*1e4/(a['UMI']-rc)))
    rem=dict(all=np.zeros(len(g),bool),rib=np.array(list(map(rib,g))),broad=np.array(list(map(syn,g))))
    rows=[];stats=[];drivers=[]
    for gene in ['WWOX']+[r['target']for r in tsv('corrected_benchmark.tsv')]:
        mask=np.isin(a['group'],['control',gene])
        lab=sorted(set(a['guide'][a['group']==gene]));v=a['guide'][mask]
        b=np.select([v==k for k in lab],[0,1],2)
        for tag in ['lane','state']:
            m=cuts(a)[tag][mask]
            groups=[[np.flatnonzero((m==j)&(b==l))for l in range(3)] for j in np.unique(m)]
            groups=[u for u in groups if all(len(l)for l in u)]
            for label,X in values.items():
                if gene!='WWOX' and label!='standard':continue
                for rule,drop in rem.items():
                    good=~drop & (np.array(g)!=gene)
                    pos=good&up;neg=good&~up
                    Z=X[:,mask]
                    diff=Z[pos].mean(0)-Z[neg].mean(0)
                    A=np.stack([diff,rc[mask]/a['UMI'][mask],Z[pos].mean(0),Z[neg].mean(0)],1).astype(float)
                    w,parts,sd=setup(A,groups)
                    e=w@A;z=e/sd
                    held=source[:,pos].mean(1)-source[:,neg].mean(1)
                    rows.append([gene,tag,label,rule,pos.sum(),neg.sum(),*held,*e[:,0],*z[:,0],*e[:,1],e[2,2],e[2,3]])
                    if gene!='WWOX' or label!='standard':continue
                    target=w@Z.T
                    j=np.vstack([source,target])
                    if rule=='all':
                        for ix,s in enumerate(g):
                            drivers.append([tag,s,int(up[ix]),int(rib(s)),int(syn(s)),*j[:,ix]])
                        continue
                    rng=np.random.default_rng(5351733);samples=[]
                    for t in range(40):
                        def draw(p,n):
                            return rng.random((1000,p.sum())).argsort(axis=1)[:,:n]
                        h=draw(up,pos.sum());l=draw(~up,neg.sum())
                        samples.append(j[:,up][:,h].mean(2)-j[:,~up][:,l].mean(2))
                    sm=np.hstack(samples)
                    for i,k in enumerate(['source','challenge','i3','i4','pooled']):
                        score=j[i,pos].mean()-j[i,neg].mean()
                        stats.append([tag,rule,k,score,sm.shape[1],(sm[i]<=score+1e-10).sum(),*np.quantile(sm[i],[.025,.5,.975])])
    write('v1a_family','target spec scale exclusion up down source challenge i3 i4 pooled z1 z2 zpool rib1 rib2 ribpool upEffect downEffect',rows)
    write('v1a_subset','spec exclusion group score n asLow q025 median q975',stats)
    write('v1a_contribution','spec symbol up rib broad source challenge i3 i4 pooled',drivers)
    summary=[]
    for r in rows:
        if r[0]!='WWOX' or r[2]!='standard':continue
        comp=np.array([k[11:]for k in rows if k[0]!='WWOX' and k[1:4]==r[1:4]])
        summary.append(r[1:4]+[len(comp),sum(comp[:,2]>=r[13]),sum(np.minimum(comp[:,0],comp[:,1])>=min(r[11:13])),sum(comp[:,5]>=r[16]),np.corrcoef(comp[:,5],comp[:,2])[0,1]])
    write('v1a_peers','spec scale exclusion n poolAsHigh weakerAsHigh ribAsHigh corr',summary)
if __name__=='__main__':family(Path(sys.argv[1]))
