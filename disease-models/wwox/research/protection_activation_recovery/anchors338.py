"""Public aggregate RNA only. Run anchors338.py OUT."""
import csv,sys
from pathlib import Path
src=Path(__file__).with_name('matched305.tsv')
def run(out):
    x={}
    for r in csv.DictReader(open(src),delimiter='\t'):
        key=tuple(int(r[t])for t in ('threshold','bins','state'))
        assert (r['group'],r['gene'])not in x.setdefault(key,{})
        x[key][r['group'],r['gene']]=r
    shared={k for k in x if ('inh','KCNC1') in x[k]}
    assert shared=={(i,j,0)for i in [2,3]for j in [3,5,10]}
    checks={}
    with open(out/'anchors338.tsv','w')as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('gate bins estimator support KCNC1 KCNC2 SLC12A5 NPTN GABRG2 GABRA1 GABRA2'.split())
        for k in sorted(shared):
            m=x[k]
            for est in ('ratio','pooled_ratio'):
                b={g:float(m[s,g][est])for s,g in [('inh','KCNC1'),('inh','KCNC2')]+[('exc',z)for z in ('SLC12A5','NPTN','GABRG2','GABRA1','GABRA2')]}
                w.writerow([k[0],k[1],est,m['inh','KCNC1']['support'],*b.values()])
                checks[k,est]=b
    with open(out/'conjunction338.tsv','w')as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('threshold presynaptic postsynaptic conditions mean_only pooled_only both neither'.split())
        for g in ('KCNC1','KCNC2'):
            for t in (2,3):
                for geo in ('SLC12A5','NPTN','GABRG2','GABRA1','GABRA2'):
                    z=[k for k in shared if k[0]==t]
                    def flag(k,est):
                        b=checks[k,est]
                        return all(b[n]<1 for n in (g,'SLC12A5',geo))
                    pairs=[(flag(k,'ratio'),flag(k,'pooled_ratio')) for k in z]
                    w.writerow([t,g,geo,len(pairs),*[pairs.count(v)for v in [(True,False),(False,True),(True,True),(False,False)]]])
    ref={r['gene']:int(r['below'])for r in csv.DictReader(open(src.with_name('linked337.tsv')),delimiter='\t') if r['group']=='joint'}
    assert len(ref)==2
    for g in ('KCNC1','KCNC2'):
        assert sum(checks[k,'ratio'][g]<1 and checks[k,'ratio']['SLC12A5']<1 for k in shared)==ref[g+'_and_SLC12A5']
if __name__=='__main__':run(Path(sys.argv[1]))
