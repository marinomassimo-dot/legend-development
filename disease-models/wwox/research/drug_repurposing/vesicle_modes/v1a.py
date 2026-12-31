"""Independent perturbation transfer. No inference of drug action or rescue."""
from tian_all import *
import carrier,csv,gzip
from collections import Counter
from itertools import combinations
from scipy.stats import rankdata
def src(d,genes):
    with gzip.open(d/'v1a.mat.gz','rt') as f:
        m=[l for l in csv.reader(f,delimiter='\t') if l and l[0].startswith('!Sample_')]
    def field(name,i=0):return [z[1:]for z in m if z[0]=='!Sample_'+name][i]
    with gzip.open(d/'v1a.tsv.gz','rt')as f:
        it=csv.reader(f,delimiter='\t');labs=next(it)[2:];t=list(it)
    assert labs==field('title')
    b=np.array(['i1' in x for x in labs]);r=np.array([x.endswith('-Ab')for x in labs])
    assert np.array_equal(b,['knock down'in v for v in field('characteristics_ch1',1)])
    assert np.array_equal(r,['amyloid' in v for v in field('characteristics_ch1',2)])
    h=Counter(a[1] for a in t)
    u=[z for z in t if h[z[1]]==1 and z[1]]
    g=np.array([z[1]for z in u]);q=np.array([z[2:]for z in u],float)
    assert np.isfinite(q).all()
    ok=np.isin(g,genes)&(q[:,~b&~r].mean(1)>=0)&~np.isin(g,['ATP6V1A','WWOX'])
    def arm(j):
        a=q[:,b&j];c=q[:,~b&j];assert c.shape[1]==a.shape[1]==5
        t=a.mean(1)-c.mean(1)
        den=np.sqrt((a.var(axis=1,ddof=1)+c.var(axis=1,ddof=1))/5)
        return t,t/np.maximum(den,1e-8),c.mean(1)
    v,s,c=arm(~r);w,k,e=arm(r)
    use=np.flatnonzero(ok);order=use[np.argsort(s[use],kind='stable')]
    rows=[]
    for gene in ['ATP6V1A','ATP6V0D1','ATP6V0A1','WWOX','SLC17A7','SLC17A6','SYN1','SLC32A1','TBC1D24','OXR1','HCN1','GSR','GAD1','GAD2']:
        for i in np.flatnonzero(g==gene):
            for st in [False,True]:
                z=q[i,r==st];tr=b[r==st]
                def diff(x):return z[x&tr].mean()-z[x&~tr].mean()
                jk=[diff(np.arange(len(z))!=j)for j in range(len(z))]
                ref=diff(np.ones(len(z),bool))
                ds=[z[list(sel)].mean()-z[~np.isin(np.arange(10),sel)].mean() for sel in combinations(range(10),5)]
                rows.append([gene,int(st),*map(lambda a:z[a].mean(),[~tr,tr]),ref,2**ref,min(jk),max(jk),sum(abs(y)>=abs(ref)-1e-8 for y in ds)])
    write('v1a_source','symbol stress controlLog KDLog log2diff ratio minOmit maxOmit tails252',rows)
    info=[];sets={};components=[]
    for size in (25,100,250):
        j=order[-size:];l=order[:size]
        sets[size]=(g[j],g[l])
        y=q[j].mean(0)-q[l].mean(0)
        for i in np.r_[j,l]:
            components.append([size,g[i],v[i],s[i],w[i],k[i],c[i],e[i]])
        for st in [False,True]:
            z=y[r==st];tr=b[r==st]
            ds=[z[list(sel)].mean()-z[~np.isin(np.arange(10),sel)].mean() for sel in combinations(range(10),5)]
            diff=z[tr].mean()-z[~tr].mean()
            info.append([size,len(t),len(u),len(order),int(st),diff,sum(abs(i)>=abs(diff)-1e-8 for i in ds),sum((w if st else v)[j]>0),sum((w if st else v)[l]<0),np.median((w if st else v)[j]),np.median((w if st else v)[l])])
    write('v1a_pattern','size rows unique eligible stress delta tail252 pos neg medianUp medianDown',info)
    write('v1a_features','size symbol diff t stress stressT ref stressRef',components)
    write('v1a_input','filename sha256',[(p.name,sha(p))for p in (d/'v1a.mat.gz',d/'v1a.tsv.gz')])
    return sets
def run(d,base,c):
    a=loadsum(d)
    with h5py.File(d/'tian'/'tian_2021_crispri.h5ad','r')as h:
        names=h['var/_index'][:].astype(str)
        x=mat(h['X'],tuple(h['X'].attrs['shape'][::-1]))
    sets=src(c,names[x.getnnz(axis=1)>=100])
    if not base:return
    guide_cross(a,x,names,sets)
    tissue(sets,Path(base))
def guide_cross(a,x,names,sets):
    rows=[];obs=[]
    chosen=sorted(set(np.concatenate([g for pair in sets.values() for g in pair])))
    pos={name:i for i,name in enumerate(chosen)}
    iv={name:i for i,name in enumerate(names)}
    col=x[[iv[g]for g in chosen]].toarray().astype(float)
    log=np.log2(1+col*1e4/a['UMI'][None,:])
    blocks=cuts(a)
    for size,(up,dn) in sets.items():
        def ids(l):return np.array([pos[g]for g in l])
        p=log[ids(up)].mean(0);q=log[ids(dn)].mean(0)
        for t in [dict(target='WWOX',target_zpool=None),*tsv('corrected_benchmark.tsv')]:
            gene=t['target']
            mask=np.isin(a['group'],['control',gene])
            labels=sorted(set(a['guide'][a['group']==gene]))
            assert len(labels)==2
            g=a['guide'][mask];r=np.select([g==v for v in labels],[0,1],2)
            v=p if gene not in up else (p*size-log[pos[gene]])/(size-1)
            u=q if gene not in dn else (q*size-log[pos[gene]])/(size-1)
            X=np.stack([v,u,v-u],axis=1)[mask]
            for spec in (['lane','depth','state','quality']if gene=='WWOX' else ['lane','state']):
                b=blocks[spec][mask]
                groups=[[np.flatnonzero((b==m)&(r==z))for z in range(3)]for m in np.unique(b)]
                groups=[s for s in groups if all(len(l)>0 for l in s)]
                if not groups:continue
                w,parts,sd=setup(X,groups)
                delta=w@X;z=delta[:,2]/sd[:,2];ns=[sum(len(x[i])for x in groups)for i in range(3)]
                rows.append([size,gene,spec,*ns,*z,min(z[:2]),*delta[:,2],delta[2,0],delta[2,1],t['target_zpool']])
                if gene!='WWOX':continue
                rng=np.random.default_rng(100540)
                tail=np.zeros(4);n=65536
                for it in range(n//512):
                    ww=np.zeros((3,512,len(X)))
                    for sel,l in parts:
                        idx=rng.random((512,len(sel))).argsort(axis=1)
                        ww[:,:,sel]=l[:,idx]
                    zz=(ww.reshape(-1,len(X))@X[:,2]).reshape(3,512)/sd[:,2,None]
                    tail+=np.r_[(zz>=z[:,None]-1e-8).sum(1),(zz[:2].min(0)>=min(z[:2])-1e-8).sum()]
                obs.append([size,spec,*ns,*z,min(z[:2]),*((1+tail)/(n+1))])
    write('v1a_references','size gene spec guide1 guide2 controls z1 z2 pooled weaker delta1 delta2 effect up down targetZ',rows)
    results=[]
    for o in obs:
        s=[k for k in rows if k[:3]==[o[0],'WWOX',o[1]]]
        rest=[k for k in rows if k[0]==o[0] and k[1]!='WWOX' and k[2]==o[1]]
        results.append(o+[len(rest),sum(i[8]>=o[7] for i in rest)if rest else None,sum(i[9]>=o[8] for i in rest)if rest else None])
    assert len(obs)==12 and len(rows)==1098
    write('v1a_wwox','size spec guide1 guide2 controls z1 z2 pooled weaker tail1 tail2 tailPool tailWeak others poolAsHigh weakAsHigh',results)
def tissue(sets,base):
    rows=[]
    for name,labs,z,tr,wt,loss in carrier.data(base):
        a=[i for i,k in enumerate(labs)if k.startswith(wt)]
        b=[i for i,k in enumerate(labs)if k.startswith(loss)]
        for size,(up,dn) in sets.items():
            for kind in ['log','rank']:
                def side(gs):
                    y=[g for g in gs if g in z and min(z[g][a+b])>0]
                    return np.log2(np.array([z[g][a+b] for g in y]))
                h=side(up);l=side(dn)
                if kind=='rank':
                    v=rankdata(np.r_[h,l],axis=0)/(len(h)+len(l))
                    h,l=v[:len(h)],v[len(h):]
                t=h.mean(0)-l.mean(0)
                c=np.arange(len(t));ref=c<len(a)
                def diff(s):return t[~ref&s].mean()-t[ref&s].mean()
                effect=diff(c>=0)
                jk=[diff(c!=i)for i in c]if min(len(a),len(b))>=2 else [None]
                dm=np.array([t[i]-t[j] for i in c[~ref] for j in c[ref]])
                rows.append([name,len(a),len(b),size,kind,len(h),len(l),effect,min(jk),max(jk),sum(dm>0),len(dm)])
    write('v1a_bulk','model ref loss size kind up down effect low high positive pairs',rows)
if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2],Path(sys.argv[3]))
