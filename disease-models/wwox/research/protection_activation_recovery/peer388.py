"""Public P17 deletion, P47T hippocampus. Variable units across cohorts, ratios only. OUT."""
from immune388 import *
from processing385 import prepare
from collections import defaultdict
def series(a,ctrl,sex):
    pos=(a>0).all(1)
    y=np.zeros_like(a);y[pos]=np.log(a[pos])
    groups=[sex,~sex] if sex is not None else [np.ones(len(ctrl),bool)]
    def test(use):
        if not all(any(use&g&ctrl)and any(use&g&~ctrl)for g in groups):return
        return np.mean([y[:,use&g&~ctrl].mean(1)-y[:,use&g&ctrl].mean(1)for g in groups],0)
    full=test(np.ones(len(ctrl),bool))
    low=np.minimum.reduce([h for h in [test(np.arange(len(ctrl))!=i)for i in range(len(ctrl))]if h is not None])
    return np.stack([pos, np.mean([np.mean(y[:,ctrl&g],axis=1)for g in groups],axis=0), full, low],axis=1)
def main(out):
    paths,genes=prepare();idx={k:i for i,k in enumerate(genes)}
    res=[]
    for study,c,data in design(paths,set(genes)):
        x=np.zeros((len(idx),len(c)))
        for g,kind,l,y in data.values():
            if kind=='protein_coding':x[idx[g]]+=y
        res.append(series(x,c,None))
    names,z=counts()
    keep=np.array([s.startswith('HPC_')for s in names]);m,sex,w,o=labels(np.array(names)[keep])
    x=np.stack([z[k][keep]if k in z else np.zeros(sum(keep))for k in genes])
    res.append(series(x,~m,sex))
    ref=idx['C3AR1']
    rows=[]
    for tag,scope in [('hip',[0,1,2]),('syn_hip_p47t',[0,4]),('hip_p47t',[0,1,2,4]),('including_cortex',[0,1,2,3,4])]:
        p,ctrl,full,low=np.stack([res[k]for k in scope]).transpose(2,1,0)
        valid=p.astype(bool).all(1)
        assert valid[ref]
        for rule,h in [('all',valid),('matched',valid&(abs(ctrl-ctrl[ref])<=np.log(2)).all(1)),('average',valid&(abs(np.mean(ctrl-ctrl[ref],axis=1))<=np.log(2)))]:
            for term,v in [('minimum',full),('including_omissions',np.minimum(full,low))]:
                test=np.min(v,axis=1)
                rows.append([tag,rule,term,int(sum(h)),np.exp(test[ref]),sum(test[h]>=test[ref])-1,sum(test[h]>0),sum(test[h]>np.log(1.5))])
    dump(out/'peer388.tsv','panel reference statistic genes threshold other_ge all_up all_gt1p5',rows)
if __name__=='__main__':main(Path(sys.argv[1]))
