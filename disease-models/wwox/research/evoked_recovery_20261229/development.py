"""Exploratory opposing-trend checks after the rat protein reference. Public aggregates only."""
from region import np,sys,nu,Path,tab,hashlib
import hnoca,json
names='SLC38A1 SLC38A2 SLC12A5 SYN1 SNAP25 SYT1 GAD1 GAD2 SLC32A1'.split()
def ratios(f):
    a,b=f
    sa,sb=[np.prod(x[3:6])**(1/3) for x in f]
    def safe(x,y):return x/y if y>0 else np.nan
    return [*a[:3],*b[:3],*[safe(x,y) for x,y in zip(a[:3],b[:3])],
            *[safe(x*sb,y*sa) for x,y in zip(a[:3],b[:3])],
            *[safe(a[i]*b[j],b[i]*a[j]) for j in (6,7,8) for i in [0,1]]]
fields='a1 a2 aK b1 b2 bK r1 r2 rK syn1ref syn2ref synKref gad1ref1 gad1ref2 gad2ref1 gad2ref2 vgref1 vgref2'
def mouse(z,out):
    d=np.load(z)
    a,ko=d['counts'],d['ko']
    assert a.shape==(31017,6102) and ko.sum()==2920
    idx={s:j for j,s in enumerate(d['genes'].tolist())}
    tx=a[[idx[s] for s in names]].T.astype(float)
    rows=[]
    for key,pick,code,w,u in nu.selections(a,idx,ko):
        if not key.startswith(('E_','I_')):continue
        weights=np.stack([w*ko,w*(~ko)])
        sums=weights.sum(1)
        if min(sums)<=0:continue
        supports=(weights>0).astype(int)
        f=(weights@(tx*1e6/u[:,None]))/sums[:,None]
        rows.append([key,*supports.sum(1),*sums,*(supports@tx[:,:2]).flatten(),*ratios(f)])
    tab(out/'p17_uptake.tsv','selection k c weight_k weight_c k1UMI k2UMI c1UMI c2UMI '+fields,rows)
def human(d,out):
    ix=json.loads((d/'index.json').read_text())
    hashes=[]
    for g in names+['DCX']:
        tag=[a for a in ix if a.split('|')[-1]==g]
        assert len(tag)==1
        f=hnoca.get(d,g+'.bin',hnoca.root+'exprMatrix.bin',ix[tag[0]])
        hashes.append(hashlib.sha256(f.read_bytes()).hexdigest()+' '+g+'.bin\n')
    path=out/'development.sha256'
    if path.exists():assert ''.join(hashes)==path.read_text()
    else:path.write_text(''.join(hashes))
    a=hnoca.load(d)
    use=lambda k,name:a['@'+k]==a[k].index(name)
    age=a['@organoid_age_days']
    keep=(age>=75)&(age<=135)&use('disease','healthy')&use('suspension_type','cell')&use('annot_level_1','Neuron')
    ids=np.flatnonzero(keep)
    x=np.expm1(np.stack([hnoca.gene(d,k)[ids] for k in names],axis=1).astype(float))
    u=a['@total_counts'][ids]
    rec=x*u[:,None]/1e6
    dc=hnoca.gene(d,'DCX')[ids]>0
    cols='publication bio_sample cell_line assay_differentiation assay_type_differentiation assay_sc organoid_age_days'.split()
    design=np.column_stack([a['@'+k][ids] for k in cols])
    keys,grp=np.unique(design,axis=0,return_inverse=True)
    order=np.argsort(grp)
    rows=[]
    for h in np.split(order,np.flatnonzero(np.diff(grp[order]))+1):
        p,s,l,pr,kind,tech,t=keys[grp[h[0]]].astype(int)
        ds=a['publication'][p].replace(' ','_')
        for cls in ['NT-GABA','NT-VGLUT']:
            cl=use('annot_ntt_rev2',cls)[ids[h]]
            dor=use('annot_region_rev2','Dorsal telencephalon')[ids[h]]
            ven=use('annot_region_rev2','Ventral telencephalon')[ids[h]]
            for label,region in [('all',dor|ven),('dorsal',dor),('ventral',ven)]:
                z=h[cl&region]
                if len(z)<60:continue
                q=np.searchsorted(np.quantile(u[z],[.2,.4,.6,.8]),u[z])
                gi=dc[z].astype(int)
                sizes=np.bincount(2*q+gi,minlength=10).reshape(-1,2)
                n=sizes.min(1).sum()
                if n<30:continue
                w=sizes.min(1)[q]/sizes[q,gi]
                weights=np.stack([w*gi,w*(1-gi)])
                r=rec[z][w>0]
                r=r[r>0]
                if not len(r) or (np.abs(r-np.round(r))<.002).mean()<=.99:continue
                f=weights@x[z]/n
                rows.append([ds,grp[h[0]],l,t,cls,label,n,*(weights>0).sum(1),*ratios(f)])
    tab(out/'development.tsv','study stratum line age class region weight pos neg '+fields,rows)
if __name__=='__main__':
    d,z,out=map(Path,sys.argv[1:])
    mouse(z,out)
    human(d,out)
