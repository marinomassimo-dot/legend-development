"""One comparison per experiment of mouse PV to PV and PV controls."""
from contrast import contrast,stats,valid,defaultdict,save,np,sys,Path,match
from voltage import readfile
from relay import holdouts
import json
def test(folder,out):
    info=[];rows=[]
    selected=[r for r in holdouts(folder)if r['n']]
    assert len(selected)==41
    for i,r in enumerate(selected,1):
        ep=r['ext_id']
        rec=json.loads((folder/'relay'/(ep+'.json')).read_text())
        key=[i,ep,r['pair_id'],r['slice_id'],r['n']]
        if 'audit'not in rec:
            info.append(key+[rec.get('error',rec.get('skip')),'-',0,0,0,0])
            continue
        assert rec['multipart8'] and rec['index']==i
        file=folder/'relay'/(ep+'.npz')
        v=[x for x,a,b in readfile(file,i)]
        if v:
            with np.load(file)as f:
                for x,(own,other,on),lag in zip(v,f['history'],f['recency'],strict=True):
                    x.update(own=own,other=other,on=on,lag=lag,adjust=x['late']-x['shift'])
        a=[x for x in v if x['arm']==1];b=[x for x in v if x['arm']==0]
        rows.extend(a+b)
        info.append(key+['pass',rec['sha256'],len(a),len(b),sum(valid(x)for x in a),sum(valid(x)for x in b)])
    summary=[]
    for rule in ['main','stable','prior','gap250','own500','own1000','last500','tight','combined','three']:
        eligible=rows
        if rule.startswith('own'):eligible=[v for v in rows if v['own']>=int(rule[3:])]
        if rule=='last500':eligible=[v for v in rows if v['lag']>=500]
        if rule=='combined':eligible=[v for v in rows if v['own']>=500 and valid(v,'stable')]
        if rule=='tight':eligible=[v for v in rows if abs(v['shift'])<=.15]
        for k in ['shift','first','last','late','adjust','offset','absolute','relative']:
            by=contrast(eligible,rule,k)
            if not by:continue
            x=np.array([v.mean(0) for v in by.values()])
            for j,name in enumerate(['connected','other','difference']):
                summary.append([rule,k,name,len(x),sum(len(y) for y in by.values()),*stats(x[:,j])])
    save(out/'relay_files.tsv','draw experiment pair slice controls status sha256 a b eligible_a eligible_b',info)
    save(out/'relay_test.tsv','rule endpoint contrast experiments sweeps positive q25 median q75 mean omit_low omit_high',summary)
if __name__=='__main__':test(Path(sys.argv[1]),Path(sys.argv[2]))
