"""Disjoint half-panel reproducibility within the same two public pools.
No sample or gene split constitutes a biological replicate.
"""
from subfield import *
from lineage import controls
from collections import defaultdict
def decide(matrix,eligible,take):
    hit=np.stack([m[idx].sum(0) for m,idx in zip(matrix,take)])
    second,first=np.sort(hit,axis=0)[-2:]
    return np.where(eligible&(first>=2)&(first>second),hit.argmax(0),-1)
def common(mask1,mask2,g,d,state,v):
    # one alignment shared by all four arms
    ok=mask1|mask2
    if not mask1.any() or not mask2.any():return 0,[np.nan]*4
    h=np.searchsorted(np.quantile(d[ok],[.2,.4,.6,.8]),d)+5*state
    cat=(~mask1).astype(int)*2+g
    y=h[ok]*4+cat[ok]
    tab=np.bincount(y,minlength=80).reshape(-1,4)
    matching=tab.min(1)
    w=ok*matching[h]/tab[h,cat].clip(1)
    if w.sum()==0:return 0,[np.nan]*4
    assert np.allclose(np.bincount(cat,w),matching.sum())
    return matching.sum(),np.bincount(cat,w*v)/matching.sum()
def run(src,nuc,out,repeats):
    genes,z,g=load(nuc);d,X,h=arrays(genes,z)
    eligible=dict(assign(h))['AB3']=='Exc'
    gd,panels,ref=external(src,nuc,genes)
    matrix=[(z[[genes.index(u)for u in gd[c]]]>0).toarray() for c in group]
    assert all(len(k)==60 for k in matrix)
    X['CALB1']=z[genes.index('CALB1')].toarray().ravel()
    state=code(h('Dcx Sox11'),h('Calb1'))
    a1=X['ADORA1']*1e6/d
    rng=np.random.default_rng(31122026)
    rows=[];align=[];conf=[];ctr=[]
    for j in range(repeats+2):
        sets=([np.r_[np.arange(0,60,2),np.arange(1,60,2)]]*5 if j==0 else [np.arange(60)]*5 if j==1 else [rng.permutation(60) for _ in group])
        l=decide(matrix,eligible,[s[:30]for s in sets]);r=decide(matrix,eligible,[s[30:]for s in sets])
        same=(l==r)&(l>=0)
        if j<2:
            for a in range(-1,len(group)):
                for b in range(-1,len(group)):
                    t=eligible&(l==a)&(r==b)
                    conf.append(dict(split=j,left=(group+['other'])[a],right=(group+['other'])[b],ctrl=(t&~g).sum(),ko=(t&g).sum()))
        raw=[eligible,eligible&~same,same,same&(l==0),same&(l==2),same&(l==4)]
        for label,ok in zip(['all','rest','same','DG','CA3','CA1'],raw):
            if not ok.any():continue
            _,w,t=weights(ok,d,g,5,state)
            if not t:continue
            st=[stats(X['ADORA1'],d,(w>0)&(g==i),w) for i in [0,1]]
            rows.append(dict(split=j,cls=label,nc=(ok&~g).sum(),nk=(ok&g).sum(),weight=t,**combine(*st,['cpm'])))
            if j==0 and label in ('all','DG','CA3','CA1'):
                # Use comparators for Adora1, excluding the label genes and all tested genes.
                import lineage
                old=lineage.extras
                try:
                    lineage.extras=' '.join([old,*test,*validation,*sorted(set().union(*gd.values()))])
                    cg=controls(genes,z,g,d,w,label,queries=['ADORA1'])
                    ctr.extend(cg)
                finally:lineage.extras=old
        for other,m in [('CA1',raw[5]),('DG',raw[3])]:
            wt,s=common(raw[4],m,g,d,state,a1)
            u=ratio(s[1],s[0]);v=ratio(s[3],s[2])
            align.append(dict(split=j,vs=other,weight=wt,ca3c=s[0],ca3k=s[1],otherc=s[2],otherk=s[3],ca3_fold=u,ref_fold=v,relative=ratio(u,v)))
    for k,data in [('agreements',conf),('A1',rows),('shared',align),('background',ctr)]:
        dump(out/('regions_'+k+'.tsv'),[serial(r)for r in data])
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]),512)
