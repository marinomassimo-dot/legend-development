"""Re-estimate both directions against the same set of controls."""
from reciprocal import np,sys,json,save,readfile,Path,defaultdict,stats
from mates import read
def build(p,i,low):
    idx=defaultdict(dict)
    for v,_,_ in readfile(p,i):
        if v['target'] or not(v['train'] and v['probe']and low<=v['ref']<=-45):continue
        d=v['driver']if v['arm']!=1 else -1
        g=idx[v['sweep'],v['gap']]
        assert d not in g
        g[d]=np.array([v[k]for k in ('first','late','relative','absolute')])
    return {k:v for k,v in idx.items()if -1 in v and len(v)>1}
def run(folder,out):
    records=defaultdict(list)
    for row in read(Path(__file__).parent/'reverse_files.tsv'):
        if row['status']!='pass':continue
        ex=row['experiment']+'.npz';i=int(row['draw'])
        a=build(folder/ex,i,-65)
        b=build(folder/'reverse'/ex,i,-85)
        keep=sorted(set(a)&set(b))
        assert len(keep)==int(row['joint'])
        for key in keep:
            u=a[key];v=b[key]
            common=sorted(set(u)&set(v)-{-1})
            assert -1 not in common
            for tag in ['all','support','same']:
                if tag!='all'and not common:continue
                both=[]
                for x,pol in ((u,1),(v,-1)):
                    controls=common if tag=='same'else sorted(set(x)-{-1})
                    raw=pol*(x[-1]-np.mean([x[t]for t in controls],0))
                    both.append(np.r_[raw[0],raw[1],raw[2]-raw[0],raw[3]-raw[0]])
                for gap in (0,key[1]):records[tag,gap,i].append(both)
    results=[]
    for tag in ['all','support','same']:
        for gap in [0,125,250,500]:
            subset=[v for (k,g,i),v in records.items()if k==tag and g==gap]
            if not subset:continue
            val=np.stack([np.mean(v,0)for v in subset])
            for j,label in enumerate(['first','late','local_change','absolute_change']):
                for z,arm in enumerate(['pv_to_ex','ex_to_pv']):
                    results.append([tag,gap,label,arm,len(subset),sum(map(len,subset)),*stats(val[:,z,j])])
    save(out/'common.tsv','selection gap endpoint direction experiments sweeps positive q25 median q75 mean omit_low omit_high',results)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
