"""Allen public N33 cache. SYN OUT. Nominal gap and paired opportunity screen."""
from spike383 import *
from voltage import dataset
def select(z,rule):
    b=collections.defaultdict(list)
    for i,_,a,v in match(z,rule,'relative'):
        g=a['gap']; assert all(u['gap']==g for u in v)
        b[i,g].append([a[k]-np.mean([u[k] for u in v])for k in ('relative','absolute','first','offset')])
    return b
def go(s,out):
    log=[];r=[];zs=dataset(s,1,100)
    for rule in ['main','stable','prior']:
        b=select(zs,rule)
        for gap in (125,250,500,1000,2000,4000):
            a=[v for v in zs if v['arm']==1 and v['gap']==gap]
            c=[v for v in a if valid(v,rule,'relative')]
            p=[(i,x)for (i,g),x in b.items() if g==gap]
            log.append([rule,gap,len(a),len(c),sum(len(x)for i,x in p),len(p),sum(len(x)>=4 for i,x in p)])
        for k in (1,4):
            for l in [125,250,500,1000,2000]:
                for t in (250,500,1000,2000,4000):
                    if t<=l:continue
                    ids=[i for (i,g),x in list(b.items()) if g==l and len(x)>=k and len(b.get((i,t),[]))>=k]
                    if not ids:continue
                    z=np.asarray([[np.mean(b[i,g],axis=0)for g in (l,t)] for i in ids])
                    for j,metric in enumerate(['local','absolute','first','baseline']):
                        v=z[:,1,j]-z[:,0,j]
                        r.append([rule,l,t,k,metric,len(ids),*z[:,:,j].mean(0),v.mean(),np.median(v),sum(v<0)])
    dump(out,'gaps386.tsv','rule gap connected eligible paired labels four',log)
    dump(out,'later386.tsv','rule gap1 gap2 repeats metric labels earlier later change median lower',r)
if __name__=='__main__':go(*map(Path,sys.argv[1:]))
