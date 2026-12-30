"""Public aggregate only. Run balance330.py CACHE OUT with source329.sha256."""
from conditional329 import setup,observed,compute,tags,mosaic,defaultdict,np,HERE,csv,sys,dump,Path,baseline,coverage
def groups(sides,animals,restricted=None,guides=None,cuts=None):
    ans=[defaultdict(list),defaultdict(list)]
    for s,db in enumerate(sides):
        for j in animals:
            for _,c,idx in db[j]:
                parts=np.split(idx,c.cumsum()[:-1])
                if restricted:
                    ok=set(np.concatenate([ix for _,_,ix in restricted[s][j]]))
                    parts=[v[np.isin(v,list(ok))]for v in parts]
                if guides is None:
                    counts=np.array(list(map(len,parts)))
                    if min(counts):ans[s][j].append((int(min(counts)),counts,np.concatenate(parts)))
                else:
                    z=np.searchsorted(cuts,guides[idx]) if cuts is not None else guides[idx]
                    for code in np.unique(z):
                        vs=[v[v2==code]for v,v2 in zip(parts,np.split(z,c.cumsum()[:-1]))]
                        counts=np.array(list(map(len,vs)))
                        if min(counts):ans[s][j].append((int(min(counts)),counts,np.concatenate(vs)))
    return sorted(set(ans[0])&set(ans[1])),ans
def run(cache,out):
    data={a[0]:a[1:]for a in setup(cache)if a[0]in ('guide','dual')}
    allm,lm,coarse,y,d=data['guide'];common,ll,fine,_,_=data['dual']
    assert set(common)<=set(allm)
    lmap=dict(zip(allm,lm))
    _,_,_,_,_,_,_,col=mosaic(cache,'source329.sha256')
    guide=col('guideUMIs').astype(float)
    ref={(v['rule'],v['target'],v['control'],v['gene']):v for v in csv.DictReader(open(HERE/'conditional329.tsv'),delimiter='\t') if v['rule']in data}
    checks=[];rows=[]
    def record(label,a,sides):
        if not a:
            print(label,'zero common support')
            return
        mat,u,n=observed(a,sides,y,d)
        cf=compute(mat.mean(0))
        v,_,_=observed(a,sides,np.repeat(guide[:,None],len(tags),axis=1),np.ones_like(d))
        v=compute(v.mean(0))
        for i,k in enumerate(['PV','SST','relative']):
            for j,c in enumerate('NS'):
                for z,g in enumerate(tags+['NKCC_over_KCC','guideUMIs']):
                    m=cf[i,j,z]if g!='guideUMIs' else v[i,j,0]
                    if label in data and g!='guideUMIs':
                        key=label,k,c,g;checks.append(key)
                        baseline('fold',m,float(ref[key]['fold']),axes=[('mice',len(a))],reference_axes=[('mice',int(ref[key]['mice']))],settings=key,reference_settings=key,atol=1.1e-6)
                    rows.append([label,k,c,len(a),len(set(lmap[m]for m in a)),g,int(n[i,0])if i<2 else 'NA',int(n[i,j+1])if i<2 else 'NA',m])
    record('guide',allm,coarse);record('coarse_common',common,coarse)
    sub,sel=groups(coarse,common,fine)
    assert sub==common
    get=lambda db,j:sorted(np.concatenate([ix for _,_,ix in db[j]]))
    assert all(get(sel[s],j)==get(fine[s],j)for s in (0,1)for j in common)
    record('coarse_selected',sub,sel);record('dual',common,fine)
    for k in [6,12,None]:
        a,ss=groups(coarse,allm,guides=guide,cuts=None if k is None else np.quantile(guide,np.arange(1,k)/k))
        record('exact' if k is None else 'bins'+str(k),a,ss)
        if a:record('parent_'+('exact' if k is None else 'bins'+str(k)),a,coarse)
    assert coverage('anchor329',ref,checks,required=ref,available=checks)['status']=='complete'
    dump(out/'balance330.tsv','rule target control mice litters gene guide_profiles ctrl_profiles fold',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
