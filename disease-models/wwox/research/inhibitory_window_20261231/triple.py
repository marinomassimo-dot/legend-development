"""Common-support empty landmarks. Return per-experiment aggregates only."""
from quiet import rows,measure,match,Path,defaultdict,save,stats,np,sys
def run(folder,out):
    summary=[];coverage=[];rank=[]
    for delta in [0,1.5,3]:
        data=rows(folder,delta)
        for rule in ['all','fixed','stable']:
            pairs=defaultdict(list)
            for i,s,a,b in match(data,'stable'if rule=='stable' else 'main','relative'):
                tags=tuple(sorted(v['driver']for v in b)) if rule=='fixed'else ()
                vec=lambda v:np.array([v[t]for t in ('late','increment','first')])
                x=vec(a);y=np.mean([vec(v)for v in b],0)
                for k,v in [('difference',x-y),('connected',x),('other',y)]:
                    pairs[k,i,tags,a['gap']].append(v)
            for k in ['difference','connected','other']:
                groups=defaultdict(list)
                for kind,i,tags,g in sorted(pairs):
                    if kind!=k or g!=125:continue
                    p=[pairs.get((k,i,tags,l),[])for l in (125,250,500)]
                    if min(map(len,p))<4:continue
                    z=[measure(np.array(a))for a in p]
                    assert not any(v[1]for v in z)
                    groups[i].append([v[0]for v in z])
                for name,lo,hi in [('all',1,100),('earlier',1,32),('later',33,100)]:
                    subset=[v for i,v in groups.items()if lo<=i<=hi]
                    hd=[rule,k,delta,name,len(subset)]
                    coverage.append([*hd,sum(map(len,subset))])
                    if not subset:continue
                    obs=np.stack([np.mean(v,0)for v in subset])
                    for j,ep in enumerate(('mean_local','mean_first','late','local','first')):
                        a,b,c=obs[:,:,j].T
                        smaller=(a<b)&(a<c);larger=(a>b)&(a>c)
                        rank.append([*hd,ep,sum(smaller),sum(larger),sum(~(smaller|larger))])
                        for tag,x in [('real',a),('empty250',b),('empty500',c),('net250',a-b),('net500',a-c),('empty250-500',b-c),('net_average',a-(b+c)/2)]:
                            summary.append([*hd,ep,tag,*stats(x)])
    hdr='rule kind delta block experiments '
    save(out/'triple.tsv',hdr+'endpoint comparison positive q25 median q75 mean omit_low omit_high',summary)
    save(out/'triple_rank.tsv',hdr+'endpoint below_both above_both between_or_tie',rank)
    save(out/'triple_flow.tsv',hdr+'sets',coverage)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
