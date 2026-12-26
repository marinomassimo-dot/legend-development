"""Find a mixture witness or a separating inequality. Pure NumPy, no fitted biological fractions."""
from pooltransfer import *
import hashlib,gzip

GENES=['NNT','NADK2','PGD','SLC2A1']+SYN


def certify(profiles,goal,tol,free,loops=40000,line=None,collect=None):
    # Every pair of mixtures is a convex combination of the pairs of pure points.
    # Aspiration is A @ w <= 0. Upper and lower fold error are separate inequalities.
    p=profiles/profiles.mean(0)
    n=len(p)
    if free:
        # Positive scale allowed: x and y weights need only sum to one jointly.
        x,y=np.vstack((p,np.zeros_like(p))),np.vstack((np.zeros_like(p),p))
    else:
        x,y=np.repeat(p,n,axis=0),np.tile(p,(n,1))
    if line is not None:
        assert not free
        allowed=(line[:,None]==line[None,:]).ravel()
        x,y=x[allowed],y[allowed]
    a=np.column_stack([x-y*goal*tol,y*goal/tol-x]).T
    a/=np.abs(a).max(1)[:,None]
    # Frank-Wolfe on distance to the negative orthant. Report only certified results.
    w=np.ones(len(x))/len(x)
    for it in range(loops):
        z=a@w
        if z.max()<-1e-8:
            if free:
                wx,wy=w[:n],w[n:]
            else:
                if line is not None:
                    v=np.zeros(n*n)
                    v[allowed]=w
                    w=v
                wx,wy=w.reshape(n,n).sum(1),w.reshape(n,n).sum(0)
            if collect is not None:
                collect.append((wx.copy(),wy.copy()))
            fit=(wx@p)/(wy@p)/goal
            err=max(fit.max(),(1/fit).max())
            assert err<=tol and np.isclose(wx.sum()+wy.sum(),1 if free else 2)
            return ['possible',it,err,wx.sum()/wy.sum(),int((wx>1e-8).sum()),int((wy>1e-8).sum()),'NA']
        u=np.maximum(z+1e-6,0)
        if u.sum()==0:
            # Already within numerical tolerance but not strict enough.
            return ['boundary',it,*['NA']*5]
        u/=u.sum()
        cost=u@a
        j=np.argmin(cost)
        if cost[j]>1e-8:
            # Nonnegative combination of constraints violated at every vertex.
            return ['excluded',it,*['NA']*4,cost[j]]
        delta=z-a[:,j]
        alpha=np.clip((np.maximum(z+1e-6,0)@delta)/max(delta@delta,1e-18),0.,1.)
        w*=1-alpha
        w[j]+=alpha
    return ['undetermined',loops,*['NA']*5]


def main(cache,out):
    d=rows(out/'pooltransfer_reference.tsv')
    obs={r['target']:float(r['fold']) for r in rows(out/'pooltransfer_organoid.tsv')}
    refs=[]
    for mode in ('line1_early_Hepa_vs_Thy1','line1_mid_Hepa_vs_Thy1','line1_later_Hepa_vs_Thy1'):
        for c in ('median_A','median_B'):
            sub={r['gene']:float(r[c]) for r in d if r['comparison']==mode}
            refs.append([sub[RENAME.get(g,g)] for g in GENES])
    samples=[]
    check=[g for g in TARGETS if g not in GENES]
    extra=[]
    for line in Path(nrfwindow.__file__).with_suffix('.sha256').read_text().splitlines():
        sha,name=line.split()
        if not name.startswith('GSM'):continue
        path=cache/name
        assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
        with gzip.open(path,'rt')as f:
            rd=csv.reader(f)
            next(rd)
            sample={u:float(t) for u,t in rd}
        extra.append([sample[RENAME.get(g,g)] for g in check])
        samples.append((name,[sample[RENAME.get(g,g)] for g in GENES]))
    results=[]
    for label,group in [('six_medians',refs),('line1_individual',[r for s,r in samples if '_2242-1_' in s]),
                         ('all_individual',[r for s,r in samples])]:
        group=np.asarray(group)
        goal=np.array([obs[g] for g in GENES])
        for free in [False,True]:
            for n in [2,4,8]:
                for t in (1.1,1.2,1.3):
                    res=certify(group[:,:n],goal[:n],t,free)
                    if free and res[0] in ('boundary','undetermined'):
                        fixed=certify(group[:,:n],goal[:n],t,False)
                        if fixed[0]=='possible':res=fixed
                    results.append([label,int(free),n,t,*res])
    lines=np.array([s.split('_')[1] for s,_ in samples])
    assert len(set(lines))>1
    panel=np.array([s for _,s in samples])
    for n in [2,4,8]:
        for t in (1.1,1.2,1.3):
            results.append(['fixed_line_shares',0,n,t,*certify(panel[:,:n],goal[:n],t,False,line=lines)])
    # Independent aggregation of the pooled witness, using raw FPKM and no per-gene scaling.
    cert=[]
    assert certify(panel,goal,1.10,False,collect=cert)[0]=='possible'
    wx,wy=cert[0]
    fit=(wx@panel)/(wy@panel)
    assert np.all(np.maximum(fit/goal,goal/fit)<1.1)
    save(out/'pooltransfer_witness.tsv','gene observed fitted factor',[[g,v,z,max(z/v,v/z)] for g,v,z in zip(GENES,goal,fit)])
    projected=(wx@extra)/(wy@extra)
    save(out/'pooltransfer_additional.tsv','gene observed fitted factor',
         [[g,obs[g],v,max(obs[g]/v,v/obs[g])] for g,v in zip(check,projected)])
    save(out/'pooltransfer_shares.tsv','source_index profiles loss_mass control_mass',
         [[i+1,sum(lines==z),wx[lines==z].sum(),wy[lines==z].sum()] for i,z in enumerate(sorted(set(lines)))])
    # Post hoc refit adding poorly predicted genes. Search over all profiles again.
    ext=[]
    for added in [['CKB'],['PYCR1'],['CKB','PYCR1']]:
        f=np.column_stack([panel,*[np.array(extra)[:,check.index(g)] for g in added]])
        g=np.r_[goal,[obs[c] for c in added]]
        for free in [False,True]:
            for t in (1.1,1.2,1.3):
                r=certify(f,g,t,free)
                if free and r[0] in ('boundary','undetermined'):
                    fixed=certify(f,g,t,False)
                    if fixed[0]=='possible':r=fixed
                ext.append(['+'.join(added),int(free),t,*r])
    save(out/'pooltransfer_refit.tsv','added free_scale tolerance certificate iterations fit_error scale support_loss support_ctrl min_dual_margin',ext)
    save(out/'pooltransfer_hull.tsv','group free_scale targets tolerance certificate iterations fit_error scale support_loss support_ctrl min_dual_margin',results)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cache',type=Path)
    p.add_argument('out',type=Path)
    a=p.parse_args()
    main(a.cache,a.out)
