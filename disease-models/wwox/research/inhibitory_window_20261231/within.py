"""Rank by late voltage within experiment and nominal gap, preserving sweep pairing."""
from decay import history,dataset,match,valid,defaultdict,save,stats,np,Path,sys
features='late shift first last offset absolute relative'.split()
def contrast(rows):
    by=defaultdict(list)
    def vec(x):
        return np.array([x[k]for k in features])
    def neg(b):
        return vec(b[0])-np.mean([vec(v)for v in b[1:]],axis=0)
    for i,s,a,b in match(rows,'main','relative'):
        gap=a['gap']
        z=vec(a)-np.mean([vec(v)for v in b],axis=0)
        by['difference',i,gap].append((s,z))
        by['connected',i,gap].append((s,vec(a)))
        if len(b)>1 and i>32 and all("onset" in v for v in b):
            by['shared',i,gap].append((s,z))
            by['same_control',i,gap].append((s,neg(sorted(b,key=lambda v:v['onset']))))
    controls=defaultdict(list)
    for v in rows:
        if v['arm']!=1 and valid(v,'main','relative'):
            controls[v['idx'],v['sweep'],v['gap']].append(v)
    for (i,s,gap),b in controls.items():
        if len(b)>1 and i>32 and all("onset" in v for v in b):
            by['all_control',i,gap].append((s,neg(sorted(b,key=lambda v:v['onset']))))
    return by

def run(folder,out):
    rows=dataset(folder,1,100)
    history(rows,folder,1,100)
    by=contrast(rows)
    results=[];flow=[]
    for group,lo,hi in [('first',1,32),('second',33,64),('third',65,100),('all',1,100)]:
        for arm in ['difference','connected','shared','same_control','all_control']:
            for gap in sorted(set(k[2]for k in by)):
                subset={i:a for (kind,i,g),a in by.items()if lo<=i<=hi and kind==arm and g==gap}
                blocks=[np.array([v for s,v in sorted(a)])for i,a in sorted(subset.items())if len(a)>=4]
                used=sum(2*(len(b)//2)for b in blocks)
                flow.append([group,arm,gap,len(subset),sum(map(len,subset.values())),len(blocks),used])
                if not blocks:continue
                for pred in ['late','shift','rotate']:
                    changes=[]
                    for v in blocks:
                        x=np.roll(v[:,0],1) if pred=='rotate'else v[:,features.index(pred)]
                        n=len(v)//2
                        order=np.argsort(x,kind='stable')
                        changes.append(v[order[-n:]].mean(0)-v[order[:n]].mean(0))
                    a=np.stack(changes)
                    assert np.max(abs(a[:,4]+a[:,6]-a[:,5]))<1e-10
                    for feature,x in zip(features,a.T,strict=True):
                        results.append([group,arm,gap,pred,feature,len(blocks),used,*stats(x)])
    save(out/'within.tsv','block arm gap_ms predictor endpoint experiments used positive q25 median q75 mean omit_low omit_high',results)
    save(out/'within_flow.tsv','block arm gap_ms available sweeps enough used',flow)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
