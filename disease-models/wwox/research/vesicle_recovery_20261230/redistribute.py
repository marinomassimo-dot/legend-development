"""Descriptive stratified reassignment of guide labels, including actual targets.
Run with processed UCSC cache in argv[1]. This is a noise scale only, not a significance test.
The pseudo-assigned cells are not new independent units. Selectivity assessed post hoc."""
from compare_guides import genes,load,np,Path,pump,retrieve,sv,m,metrics,score,writer
import sys
def contrasts(args,region,rank=None):
    group,lookup,cat,lit,u,tx,regs=args
    sel=regs['CTX_GABA']&~regs['CTX_PV'] if region=='other_CTX_GABA' else regs[region]
    use=sel&np.isin(group,[lookup.index("Wwox"),2,3])
    arm=group[use].copy()
    arm[arm>3]=1
    arm-=1
    ids,code=np.unique(np.column_stack((cat[use],m.bands(u[use],5))),axis=0,return_inverse=True)
    count=np.bincount(3*code+arm,minlength=len(ids)*3).reshape(-1,3)
    w=count.min(1)
    n=w.sum()
    src=ids[:,0]
    mouse=np.bincount(src,weights=w)
    ll=dict(zip(cat[use,0],lit[use]))
    nl=np.bincount([ll[h] for h in np.flatnonzero(mouse)])
    weight=np.zeros_like(w,dtype=float)
    for k in np.flatnonzero(w):
        weight[k]=w[k]/mouse[src[k]]/nl[ll[src[k]]]/(nl>0).sum()
    assert abs(weight.sum()-1)<1e-8
    raw=tx[use].astype(float)
    arr=raw*1e6/u[use,None]
    z=np.zeros((4,3,len(genes)))
    for i,v in enumerate([arr,raw>0,raw,raw>0]):
        weights=weight[code]/count[code,arm] if i<2 else (w[code]>0).astype(float)
        for a in range(3):z[i,a]=weights[arm==a]@v[arm==a]
    for g in genes:
        k=genes.index(g)
        rate=score(z[0,:,k])
        det=score(z[1,:,k])
        if not (np.isfinite(rate) and det>0):continue
        obs([region,n,(mouse>0).sum(),(nl>0).sum(),g,*np.round([rate,det,rate/det,*z[1,:,k]],6),*z[2,:,k].astype(int),*z[3,:,k].astype(int)])
    if region!='CTX_PV':return
    # In each stratum sample the arm of interest, then the smaller control group.
    # Matrix includes conditional on control counts and all profiles in the original comparator.
    rng=np.random.default_rng(20261230)
    R=5000
    Y=np.zeros((R,3,len(genes)))
    for k in np.flatnonzero(w):
        idx=np.flatnonzero(code==k)
        x=arr[idx]
        order=np.argsort(count[k])
        a,b,c=order
        i,j=count[k,a],count[k,a]+count[k,b]
        tot=x.sum(0)
        for start in range(0,R,100):
            sl=slice(start,start+100)
            shuffle=np.argpartition(rng.random((100,len(idx))),[i-1,j-1],axis=1)
            sa=x[shuffle[:,:i]].sum(1)
            sb=x[shuffle[:,i:j]].sum(1)
            for h,y in ((a,sa),(b,sb),(c,tot-sa-sb)):Y[sl,h]+=weight[k]*y/count[k,h]
    mat=metrics(np.concatenate((z[0][None],Y)))
    mat['Sh3gl2/vesicle']=mat['Sh3gl2']/mat['vesicle']
    rates={h:score(v) for h,v in mat.items()}
    if rank is not None:
        # Calibrate each feature against its own first half, then take the minimum.
        selected=pump+retrieve+["Slc32a1"]
        assert len(selected)==30 and len(set(selected))==30
        for direction in ["low","two-sided"]:
            def standardized(z):
                refs=np.sort(z[1:2501])
                a=np.concatenate((z[:1],z[2501:]))
                lo=np.searchsorted(refs,a,side="right")
                hi=len(refs)-np.searchsorted(refs,a,side="left")
                return lo if direction=="low" else np.minimum(lo,hi)
            calib=np.stack([standardized(rates[g]) for g in selected])
            best=calib.min(0)
            for h,z in zip(selected,calib):
                rank([h,direction,2500,z[0],sum(z[1:]<=z[0]),sum(best[1:]<=z[0]),sum(best[1:]<z[0])])
    for h,v in rates.items():
        tail=v[1:]
        peers=None
        if h in pump+retrieve+['Slc32a1']:
            peers=np.min([rates[g][1:] for g in pump+retrieve+['Slc32a1']],axis=0)
        perm([region,R,n,h,round(v[0],6),int((tail<=v[0]).sum()),int((tail>=v[0]).sum()),int((peers<=v[0]).sum()) if peers is not None else '-',*np.quantile(tail,[.025,.5,.975]).round(6)])
if __name__=='__main__':
    args=load(Path(sys.argv[1]))
    obs=writer('detection','region weight mice litters feature relative detect_ratio positive_ratio W_detection N_detection S_detection W_sum N_sum S_sum W_cells N_cells S_cells')
    perm=writer('reassignment','region draws weight feature ratio le ge any10_le q025 median q975')
    for region in ['CTX_PV','other_CTX_GABA','CTX_GABA','HIP_GABA','CTX_Glut','HIP_Glut']:contrasts(args,region)
