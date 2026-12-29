"""Does the age hypothesis survive choices of library and reference?
python3 joint193.py IG1_CACHE OUTPUT
"""
from dpanel193 import *
from itertools import combinations
def values(path):
    sets={}
    sets['Kcnc1']=({'ENSMUST00000160433'},{'ENSMUST00000025202'})
    for r in read('ig1_paths.tsv'):
        if r['gene'] in ['Gabrg2','Nptn']:
            sets[r['gene']]=(set(r['in_ids'].split(',')),set(r['skip_ids'].split(',')))
    ts=read('iso181_paths.tsv')
    for f,k in [('N1','N1_or_U'),('C1','C1_or_A')]:
        sets[f]=tuple({r['transcript'] for r in ts if r['gene']=='Grin1' and r[k]==z}for z in ('1','0'))
    allids=set.union(*(g for pair in sets.values()for g in pair))
    with gzip.open(next(path.glob('GSE158682*TPM*gz')),'rt')as f:
        rd=csv.reader(f,delimiter='\t')
        names=next(rd)[3:]
        a={r[0].split('.')[0]:np.array(r[1:],float) for r in rd if r[0].split('.')[0] in allids}
    assert len(names)==7 and ['KO'in s for s in names]==[False]*4+[True]*3
    keys=['Kcnc1','Gabrg2','Nptn','N1','C1']
    for mode in ('TPM','mass_proxy'):
        def value(t):
            return a[t][2:]*(a[t][1] if mode=='mass_proxy' else 1)
        def share(p,q):
            v=sum(value(t)for t in sorted(p))
            return v/(v+sum(value(t)for t in sorted(q)))
        yield keys,names,mode,np.stack([share(*sets[k])for k in keys],axis=1)
def run(path,out):
    check(path,'ig1.sha256')
    rows=[];obs=[]
    for keys,names,mode,x in values(path):
        sign=np.array([-1,-1,-1,1,-1])
        mut=np.array(['KO'in s for s in names])
        for omit in [-1,*range(7)]:
            use=np.arange(7)!=omit
            delta=x[mut&use].mean(0)-x[~mut&use].mean(0)
            obs.append([mode,'none' if omit<0 else names[omit],*delta,*[sum(delta[:i]*sign[:i]>0) for i in [3,5]]])
        for goal in ['3age','5age','5observed']:
            n=3 if goal[0]=='3' else 5
            z=x[:,:n]
            # Both N1 and C1 point in opposite directions between P7->15 delay and cortex S.
            s=sign[:n] if n==3 or goal=='5observed' else sign*np.array([1,1,1,-1,-1])
            for agg in ['mean','least']:
                def res(v):
                    w=v*s
                    return w.mean(-1) if agg=='mean' else w.min(-1)
                def diff(arm):
                    return z[arm].mean(0)-z[~arm].mean(0)
                all_d=np.stack([diff(np.isin(np.arange(7),list(j))) for j in combinations(range(7),3)])
                d=diff(mut)
                margins=res(all_d)
                rows.append([mode,goal,agg,len(all_d),res(d),sum((all_d*s>0).all(1)),
                    int(sum(margins>=res(d)-1e-10)),int(sum((all_d*s>=d*s-1e-10).all(1)))])
    write_table(out/'cross193.tsv','scale omit '+' '.join(keys)+' first3 all5',obs)
    write_table(out/'allocation193.tsv','scale pattern margin assignments observed same_sign as_large dominate',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
