"""Cross-fit the two control assignments. Mouse-level agreement is not cellular agreement."""
from guide_support import data,prepare,metadata,source_means,panel,tab,np,sys,Path
from mosaic_contrast import bands
def main(d,out):
    prepare(d)
    args=data(d)
    g,labels,cat,lit,u,tx,regs=args
    check,ng,gu=metadata(d)
    assert np.array_equal(check,g)
    ix=[panel.index(k) for k in ('Slc38a1','Slc38a2')]
    rows=[]
    for extra in [1,5]:
        regions={}
        for reg in ['CTX_PV','CTX_Glut']:
            sel=regs[reg]&np.isin(g,[2,3,labels.index('Wwox')])&(ng==1)
            sub=np.flatnonzero(sel)
            cut=np.quantile(gu[sel&(g<=3)],np.arange(1,extra)/extra)
            _,code=np.unique(np.column_stack([cat[sel],bands(u[sel],5),np.searchsorted(cut,gu[sel])]),axis=0,return_inverse=True)
            a=g[sel].copy()
            a[a>3]=1
            by=np.bincount(3*code+a-1,minlength=3*(code.max()+1)).reshape(-1,3)
            batch={}
            order=code.argsort()
            edge=np.r_[0,np.cumsum(by.sum(1))]
            for i in np.flatnonzero(by.min(1)>0):
                j=order[edge[i]:edge[i+1]]
                which=cat[sub[j[0]],0]
                assert np.all(cat[sub[j],0]==which)
                batch.setdefault(which,[]).append([sub[j[a[j]==arm]] for arm in [1,2,3]])
            regions[reg]=batch
        paired=sorted(set.intersection(*(set(b) for b in regions.values())))
        assert len(paired)==(45 if extra==1 else 41)
        for reg,batch in regions.items():
            for minimum in [1,5]:
                eligible=[(k,[s for s in batch[k] if min(map(len,s[1:]))>=minimum]) for k in paired]
                kept=[(k,b) for k,b in eligible if b]
                if not kept:continue
                l=np.array([lit[b[0][0][0]] for k,b in kept])
                sizes=np.array([[len(x) for x in s] for _,b in kept for s in b])
                n=sizes.min(1).sum()
                if reg=='CTX_PV' and minimum==1:assert n==(98 if extra==1 else 91)
                for unit in ('cpm','count'):
                    for ties in [0.,.5]:
                        for ref in [1,2]:
                            def block(s):
                                def pair(z):
                                    y=tx[z][:,ix].astype(float)*[1,-1]
                                    return y/u[z,None] if unit=='cpm' else y
                                med=np.median(pair(s[ref]),axis=0)
                                def score(h):
                                    y=pair(s[h])
                                    high=(y>med)+ties*(y==med)
                                    return [*high.mean(0),high.prod(1).mean()]
                                return [score(0),score(3-ref)]
                            def per_mouse(b):
                                m=np.average([block(s) for s in b],weights=[min(map(len,s)) for s in b],axis=0)
                                return np.c_[m,m[:,2]-m[:,0]*m[:,1]]
                            v=np.stack([per_mouse(b) for k,b in kept])
                            diff=v[:,0]-v[:,1]
                            om=np.array([diff[l!=x].mean(0) for x in np.unique(l)]) if len(set(l))>=2 else np.full((1,4),np.nan)
                            rows.append([reg,extra,minimum,unit,ties,'N' if ref==1 else 'S',len(l),len(set(l)),n,len(sizes),(sizes[:,0]>1).sum(),
                                         *v.mean(0).flatten(),*diff.mean(0),*om.min(0)[-2:],*om.max(0)[-2:]])
    tab(out/'within.tsv','class guide_bins min_per_control units half_tie reference mice litters weight strata multi_W W1 W2 W12 Wgap ctrl1 ctrl2 ctrl12 ctrlgap d1 d2 d12 dgap d12_min dgap_min d12_max dgap_max',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
