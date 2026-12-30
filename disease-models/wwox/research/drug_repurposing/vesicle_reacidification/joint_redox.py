"""Common-support stress test. Double acquisition of same five pools per arm, no flux inference."""
from ion_effects import *
def main(d):
    samples=sample(d)
    terms=table(Path('peak_areas.tsv'))
    names=sorted(k for k in mapping(d,'neg') if 'Exp'in k)
    labs=[samples[k] for k in names]
    data=[];coverage=[];support=[];bounds=[]
    for mode in ('area','mass2','mass10','width6','width15','TIC'):
        v={}
        for pol in ['neg','pos']:
            u={k:{i['assay']:i for i in terms if i['mode']==pol and i['peak']=='1' and i['ion']==k+'_1'} for k in ('GSH','ATP','ADP')}
            x={k:np.array([float(w[n]['area' if mode=='TIC' else mode])/(float(w[n]['TIC']) if mode=='TIC' else 1)for n in names]) for k,w in u.items()}
            x['ratio']=x['ATP']/x['ADP']
            v[pol]=x
        for bg in ['LacZ','AB42']:
            a,b=groups(labs,'KD',bg)
            assert len(a)==len(b)==5
            if mode=='area':
                for p,x in v.items():
                    for group in [a,b]:
                        for j in group:data.append([p,bg,names[j],*[(x[k][j]/np.exp(np.mean(np.log(x[k][a]))))for k in x]])
            for feature in ['ratio','ATP','both']:
                ref=['ratio','ATP'] if feature=='both' else [feature]
                dist=np.max([np.abs(np.log(x[k][a,None]/x[k][None,b]))for x in v.values()for k in ref],axis=0)
                for m in range(1,6):
                    dmin=min(dist[c,e].max() for c in itertools.combinations(range(5),m) for e in itertools.permutations(range(5),m))
                    bounds.append([bg,mode,feature,m,np.exp(dmin)])
                for caliper in [1.05,1.10,1.20]:
                    pairs=np.argwhere(dist<=np.log(caliper))
                    if not len(pairs):
                        coverage.append([bg,mode,feature,caliper,0,0,0,*([np.nan]*4)])
                        continue
                    rows=[]
                    for m in range(5,0,-1):
                        for c in itertools.combinations(range(5),m):
                            for e in itertools.permutations(range(5),m):
                                if (dist[c,e]>np.log(caliper)).any():continue
                                vals=[factor(x['GSH'],a[list(c)],b[list(e)])for x in v.values()]
                                rows.append([2**q for q in vals])
                        if rows:break
                    assert rows
                    z=np.array(rows)
                    coverage.append([bg,mode,feature,caliper,len(pairs),m,len(rows),*z.min(0),*z.max(0)])
                    if mode=='area' and bg=='LacZ':
                        for j,k in pairs:
                            support.append([feature,caliper,names[a[j]],names[b[k]],np.exp(dist[j,k]),*[v[p]['GSH'][b[k]]/v[p]['GSH'][a[j]]for p in v]])
    save('joint_caliper.tsv','background mode proxy target_pairs smallest_required_ratio',bounds)
    save('joint_pools.tsv','polarity background assay GSH ATP ADP ratio',data)
    save('joint_bounds.tsv','background mode proxy max_ratio edges max_pairs matchings neg_min pos_min neg_max pos_max',coverage)
    save('joint_edges.tsv','proxy max_ratio ctrl loss discrepancy neg_GSH pos_GSH',support)
if __name__=='__main__':main(Path(sys.argv[1]))
