"""Classes are paired by source. Reassign profiles within matched sets, preserving observed correlations.
Conditional diagnostics only. A null of no label dependence is stronger than equal class effects.
"""
from paired import *
from relabel import permute
names=['Clcn3','Clcn4','Slc9a9','Slc6a17',*modules['gates'].split(),*modules['assembly'].split(),*modules['cycle'].split(),*panels,'loader']
ratios=[('Clcn3','Clcn4'),('Atp6v1g2','Atp6v1g1'),('V1','V0'),('Atp6v1f','Atp6v1d'),('RAVE','V1'),('remove','RAVE')]+[(a,'ves')for a in names if a!='ves']
def sets(pool,c,spec):
    i=pool.ix(c);a=pool.d;tags=a['t'][i]
    cols=[a[k][i]for k in ['source','batch','group','sub']]
    def band(x,n):return np.searchsorted(np.quantile(x,np.arange(1,n)/n),x)
    dep=a['dep'][i]
    cols.append(band(dep,5))
    if spec in ['guide','quality']:cols.append(band(a['gu'][i],3))
    if spec=='quality':
        for v in [a['mt'][i],a['genes'][i]/dep]:cols.append(band(v,2))
    if spec=='state':
        mk='Kcnc1 Kcnc2 Pvalb' if c=='PV' else 'Snap25 Syt1 Stxbp1' if c=='E' else 'Gad1 Gad2'
        mm=np.sum(np.log1p(pool.y[i][:,[features.index(g) for g in mk.split()]]/10),axis=1)
        cols.append(band(mm,3))
    arms=[pool.g,2,3]
    si=np.flatnonzero(np.isin(tags,arms));mm=np.column_stack(cols)[si]
    sub=defaultdict(lambda:[[],[],[]])
    for s,k in zip(si,mm):sub[tuple(k)][arms.index(tags[s])].append(i[s])
    groups=defaultdict(list)
    for k,j in sorted(sub.items()):
        w=min(map(len,j))
        if w:groups[k[0]].append((w,[np.array(x)for x in j]))
    return dict(groups)
def labeldiff(pool,site,spec,side,controls,n,rng):
    ix=[sets(pool,c,spec) for c in (site,'E')]
    use=sorted(set(ix[0])&set(ix[1]))
    def ok(w,j):return not controls or min(len(j[1]),len(j[2]))>len(j[0])
    def size(z,m):return sum(w for w,j in ix[z][m] if ok(w,j))
    shared=[min(size(0,m),size(1,m))for m in use]
    mass=sum(shared);sim=np.zeros((n,len(names)+len(ratios)))
    counts=[];cpm=[];observed=np.zeros(sim.shape[1])
    a,b=np.array([[names.index(x),names.index(y)]for x,y in ratios]).T
    for z in range(2):
        pts=[]
        for m,t in zip(use,shared):
            if t==0:continue
            for w,j in ix[z][m]:
                if ok(w,j):pts.append((t*w/size(z,m)/mass,j[0],j[side]))
        inds=np.unique(np.concatenate([np.r_[j,k]for w,j,k in pts]))
        y=pool.y[inds]
        def add(group):return y[:,[features.index(k) for k in group.split()]].sum(1)
        ys=np.column_stack([add(panels.get(k,k)if k!='loader' else ('Slc17a7 Slc17a6' if z else 'Slc32a1')) for k in names])
        dm=np.zeros((2,len(names)));ref=np.zeros(len(names));ds=np.zeros((n,len(names)))
        for w,j,k in pts:
            h=ys[np.searchsorted(inds,j)];u=ys[np.searchsorted(inds,k)]
            bg=u if controls else np.concatenate([h,u])
            dm+=w*np.stack((h.mean(0),u.mean(0)))
            mean=bg.mean(0);ref+=w*mean
            ds+=w*(permute(bg,len(h),n,rng)-mean)*len(bg)/(len(bg)-len(h))
        active=ref>0;ref[~active]=1
        e=(dm[0]-dm[1])/ref
        ds/=ref
        observed+=(-1)**z*np.r_[e,e[a]-e[b]]
        sim[:,:len(names)]+=(-1)**z*ds
        sim[:,len(names):]+=(-1)**z*(ds[:,a]-ds[:,b])
        counts.append(sum(len(j)for w,j,k in pts))
        cpm.append(dm)
    return mass,np.count_nonzero(shared),counts,np.array(cpm),observed,sim
def main(cache,n):
    pool=Collection(cache/'mix.npz')
    out=[];qc=[]
    source=load('paired.tsv','subset spec weight readout ref')
    keys=names+[a+'/'+b for a,b in ratios]
    for j,(site,mode,ref,ct) in enumerate(product(['PV','I','nonPV','SST'],['guide','depth','quality','state'],['NT','ST'],[False,True])):
        cfg=[site,mode,ref,int(ct)]
        seed=745120+j
        w,m,counts,avg,e,s=labeldiff(pool,site,mode,1 if ref=='NT' else 2,ct,n,np.random.default_rng(seed))
        if not ct:
            for i,k in enumerate(names):
                v=source[site,mode,'mass',k,ref]
                assert w==int(v['pair_mass']) and m==int(v['mice'])
                if v['I_over_E']!='NA':
                    assert np.isclose(float(v['I_over_E']),avg[0,0,i]*avg[1,1,i]/(avg[0,1,i]*avg[1,0,i]))
        sd=s.std(0)
        valid=sd>0
        hi=np.max(abs(s[:,valid]/sd[valid]),axis=1)
        qc.append([*cfg,seed,n,m,w,*counts,valid.sum(),np.quantile(hi,.95)])
        for k,r,p,q in zip(keys,e,s.T,sd):
            if q==0:continue
            high=(hi>=abs(r/q)-1e-10).sum()
            cnt=(np.abs(p)>=abs(r)-1e-10).sum()
            out.append([*cfg,k,r,r/q,int(cnt),int(high),n,(cnt+1)/(n+1),(high+1)/(n+1)])
        print(*qc[-1],flush=True)
    write('conditional','subset spec ref controls_only feature linear z hits max_hits draws tail max_tail',out)
    write('conditional_qc','subset spec ref controls_only seed draws mice mass Iprofiles Eprofiles tests max95',qc)
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]))
