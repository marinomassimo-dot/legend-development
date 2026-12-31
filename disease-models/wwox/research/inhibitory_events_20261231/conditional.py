"""Decompose the response after an omission. No biological direction assumed."""
from describe import *
def matched(c,j):
 x={k:v for k,v in zip(labels,(c[:,j]>0).transpose(1,0,2))}
 g,n,pg,pn=[x[k] for k in ('G','N','BG','BN')]
 change=g.astype(int)-n
 out=[];dec=[]
 for s,r in ((0,0),(1,1),(0,1),(1,0)):
    m=(pg==s)&(pn==r)
    ok=m.sum(axis=1)>0
    z=np.sum(change*m,axis=1)[ok]/m.sum(axis=1)[ok]
    out.append(dict(status=str(s)+str(r),slots=int(m.sum()),n_units=int(ok.sum()),n_pos_G=int(g[m].sum()),n_pos_N=int(n[m].sum()),impact=round(change[m].sum()/change.size,8),matched=round(np.mean(z),8)if len(z) else ''))
 assert abs(sum(v['impact'] for v in out)-change.mean())<1e-6
 # Defined within each unit whenever both post-omission and repeat antecedents are represented.
 for s in (0,1):
    a=pg==s;b=pn==s;wa=a.mean(axis=1);wb=b.mean(axis=1)
    ya=(g&a).sum(axis=1);yb=(n&b).sum(axis=1)
    ra=ya/np.maximum(a.sum(axis=1),1);rb=yb/np.maximum(b.sum(axis=1),1)
    supported=(wa>0)&(wb>0)
    # any single-supported cell-state contribution remains unassigned
    dec.append((supported*(wa+wb)*(ra-rb)/2,supported*(wa-wb)*(ra+rb)/2,(~supported)*(ra*wa-rb*wb),(~supported)*(wa+wb)/2))
 total=np.array(dec).sum(axis=0).mean(axis=-1)
 assert abs(sum(total[:3])-change.mean())<1e-8
 return out,dict(zip(('raw','within','prevalence','unassigned','missing_weight'),np.round([change.mean(),*total],8)))
def run(folder):
 d=[];k=[]
 for r in roster():
    f=root/('slots_'+r['file']+'.npz')
    if not f.exists():continue
    with np.load(f) as z:
        for reg in areas:
            c=z[reg]
            for j,b in enumerate(blocks):
                key=dict(file=r['file'],mouse=r['mouse'],first=r['first'],area=reg,block=b)
                a,info=matched(c,j);d.extend([dict(**key,**t)for t in a]);k.append(dict(**key,**info))
 dump(folder/'conditional.tsv',d);dump(folder/'decomposition.tsv',k)
 for n,g in [('1','VISp'),('0','VISp'),('1','CA1')]:
    for b in blocks:
        sel=lambda x:x['first']==n and x['area']==g and x['block']==b
        v=[r for r in k if sel(r)]
        t=[r for r in d if sel(r) and r['status']=='00']
        print(n,g,b,len(v),'quiet',sum(x['slots']for x in t),summary([x['matched'] for x in t])['median'],sum(x['matched']>0 for x in t),[round(np.mean([x[j] for x in v]),6)for j in info])
if __name__=='__main__':run(Path(sys.argv[1]))
