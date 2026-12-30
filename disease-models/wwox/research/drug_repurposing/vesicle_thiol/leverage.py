"""Denominator checks and maximum influence of a profile at fixed selection, not bootstrap inference."""
from perturb import *
from nuclear_balance import gate
def support(k,c,dep,w,labels,metrics,links):
    assert np.allclose(w.sum(0),1) and np.all((w>0).sum(1)<=1)
    g=sum(c[x]for x in ('Gclc','Gclm','Gss'))
    p=c['Gpx1']
    for gene,x in {**c,'synthesis':g}.items():
        for j in range(w.shape[1]):
            use=w[:,j]>0
            f=w[use,j];a=x[use];d=dep[use]
            events=f*(a>0)
            comp=f*a*1e6/d
            alt=1e6*(f@a)/(f@d)
            per=comp.sum()
            z=(per-comp)/(1-f)
            metrics.append([*k,gene,labels[j],len(a),int(a.sum()),int((a>0).sum()),f@d,d[a>0].min()if a.sum() else None,events.sum(),per,alt,comp.max()/per if per else None,z.min(),z.max()])
    for j in range(w.shape[1]):
        pick=w[:,j]>0;f=w[pick,j];a=g[pick]>0;b=p[pick]>0;d=dep[pick]
        joint=f@(a&b);product=(f@a)*(f@b)
        strat=np.searchsorted(np.quantile(d,np.arange(1,6)/6),d)
        emp=0
        for h in np.unique(strat):
            q=strat==h
            emp+=(f[q]@a[q])*(f[q]@b[q])/f[q].sum()
        links.append([*k,labels[j],len(f),a.sum(),b.sum(),(a&b).sum(),f@a,f@b,joint,product,emp,joint-emp])
def main(cache,p17):
 m=[];l=[]
 a=np.load(p17/'nuclear.npz')
 z,d,names,arm,span=(a[g]for g in ('z','d','names','arm','span'));names=list(names)
 genes=['Gclc','Gclm','Gss','Gpx1','Gsr','Wwox','Syp','Atp6v1a','Atp6v0a1']
 c={g:z[names.index(g.upper())].astype(float) for g in genes}
 opts={}
 for info,w in gate(z,d,names,arm):
    name,floor,how=info[:3]
    if name not in ('exc','astro','GAD','DLX'):continue
    support(['P17',name,floor,how],c,d,w,['control','KO'],m,l)
    if how=='depth' and name in ('exc','astro'):opts[name,floor]=w
 p=Perturb(cache)
 c={g:p.raw[:,p.genes.index(g)].astype(float) for g in genes}
 for site in ('PV','SST','cortex_I','cortex_E'):
    for bins,state in [(5,False),(10,False),(5,True)]:
        if state and site!='PV':continue
        w=np.zeros((len(p.dep),3))
        for _,n,ix in p.pairs(site,bins,state):
            for j,h in enumerate(ix):w[h,j]=n/len(h)
        support(['P37_42',site,bins,'state'if state else 'depth'],c,p.dep,w/w.sum(0),['Wwox','NT','ST'],m,l)
 write('leverage','sample gate floor_or_bins match gene label profiles raw positive mean_depth shallowest_positive detection mean_cpm aggregate_cpm largest_share drop_low drop_high',m)
 write('joint','sample gate floor_or_bins match label profiles syn_pos gpx_pos both syn_rate gpx_rate joint product depth_product excess',l)
 rows=[];peers=[]
 for floor in (500,2000):
    w=np.column_stack([opts[n,floor]for n in ('exc','astro')])
    cov=np.zeros((len(names),4));agg=cov.copy();cpm=cov.copy()
    for lo in range(0,len(names),500):
        sl=slice(lo,lo+500);chunk=z[sl].astype(float)
        cov[sl]=(chunk>0)@w
        agg[sl]=1e6*(chunk@w)/(d@w)
        cpm[sl]=1e6*chunk@(w/d[:,None])
    v=np.column_stack((np.log2(1+span),np.log2(1+1e4*cov.reshape(len(names),2,2).mean(2))))
    ok=span>0
    idx=np.array([names.index(g.upper()) for g in genes])
    ok[idx]=False
    ok&=np.array([Counter0==1 for Counter0 in map(Counter(names).get,names)])
    for i,g in zip(idx,genes):
        dist=((v-v[i])**2).sum(1)
        js=np.flatnonzero(ok);js=js[np.argsort(dist[js],kind='stable')[:200]]
        for x,t in enumerate(js):
            peers.append([floor,g,x+1,names[t],dist[t]**.5,span[t],*cov[t],*agg[t]])
        for label,arr in [('positive',cov),('aggregate',agg),('mean_cpm',cpm)]:
            E=ratio(arr[:,1],arr[:,0]);A=ratio(arr[:,3],arr[:,2])
            # Bounded interaction of symmetric changes retains zero counts in a single arm.
            DE=ratio(arr[:,1]-arr[:,0],arr[:,1]+arr[:,0])
            DA=ratio(arr[:,3]-arr[:,2],arr[:,3]+arr[:,2])
            for k,query in [('exc',E),('astro',A),('astro_minus_exc',DA-DE)]:
                for size in (30,100,200):
                    comp=query[js[:size]];comp=comp[np.isfinite(comp)]
                    f=query[i]
                    rows.append([floor,g,label,k,span[i],size,float(np.sqrt(dist[js[size-1]])),len(comp),*clear([f]),int((comp<=f).sum()) if np.isfinite(f) else None,int((comp>=f).sum()) if np.isfinite(f) else None,np.median(comp)if len(comp)else None])
 write('juv_matched','floor gene metric contrast span neighbors max_dist usable value below above median',rows)
 write('juv_peers','floor gene rank neighbor distance span detect_EC detect_EK detect_AC detect_AK cpm_EC cpm_EK cpm_AC cpm_AK',peers)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
