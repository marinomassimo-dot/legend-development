"""Sensitivity after observing a first-bin shift. Same 24 labels as spike383. SYN OUT.
Does a fixed 2 ms shift explain a gain after re-anchoring? Keep the reference unchanged."""
from spike383 import *
def make(folder):
    bins=collections.defaultdict(list)
    for i,s,a,b in match(events(folder),'main','relative'):
        bins[i,int(a['gap'])].append((s,a,b))
    return {i:[bins[i,g]for g in GAPS] for i in sorted(set(i for i,g in bins)) if min(len(bins.get((i,g),[]))for g in GAPS)>=4}
def run(folder,out):
    base=make(folder)
    assert len(base)==24
    lookup={}
    for v,x,y in read(folder,1,100):
        if v['idx'] not in base or v['gap'] not in GAPS:continue
        ref=np.mean(y[425:490],dtype=float)
        lookup[v['idx'],v['sweep'],v['driver']]=np.asarray([ref-y[500+z+10:500+z+30].mean(dtype=float)for z in range(26)])
    rows=[]
    for j,g in enumerate(GAPS):
        values=[]
        for i,trials in base.items():
            w=trials[j]
            def comparison(item):
                def vec(v):
                    grid=lookup[i,v['sweep'],v['driver']]
                    z=(round((100+v['timing'][8])*5)-500)
                    assert 0<=z<=25 and np.isclose(grid[z],v['voltage'][2,1,1])
                    return np.r_[grid[0],grid[10],grid[z]]
                _,a,b=item
                return vec(a)-np.mean([vec(v) for v in b],0)
            x=np.stack([comparison(t) for t in w]).mean(0)
            # Replace only the connected driver latency with that of another sweep of this driver.
            perms=[]
            for k,(_,a,b) in enumerate(w):
                assert len(set(m['driver'] for _,m,_ in w))==1
                grid=lookup[i,a['sweep'],a['driver']]
                times=[(round((100+m['timing'][8])*5)-500)for l,(_,m,_) in enumerate(w)if l!=k]
                perms.append(grid[(round((100+a['timing'][8])*5)-500)]-np.mean(grid[times]))
            values.append(np.r_[x,x[2]-x[1],np.mean(perms)])
        rows.append(np.stack(values))
    draw=np.random.default_rng(383131).integers(24,size=(20000,24))
    raw=[]
    for title,v in zip(['125','250','500','250-125','500-125'],rows+[rows[1]-rows[0],rows[2]-rows[0]]):
        for name,y in zip(['command','fixed2','crossing','over_fixed','over_other_sweep'],v.T):
            raw.append([title,name,len(y),y.mean(),np.median(y),*np.quantile(y[draw].mean(1),[.025,.975]),sum(y>0)])
    dump(out,'offset383.tsv','gap method labels mean median low high positive',raw)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
