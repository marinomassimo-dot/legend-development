"""Trim to overlap for preparation/layer, work and membrane condition.
Run after access277.py. python3 support277.py CACHE OUTPUT. SciPy and NumPy.
"""
from access277 import get,common,dump,read,Path,sys,np,mice,med
from scipy.optimize import linear_sum_assignment
# Clock is the time between the last confirmed spike and the pulse offset.
cfg={
'strict':{'n':0,'last':10,'amp':20,'v':4,'rawR':40},
'work':{'n':0,'last':10,'amp':20},
'close':{'n':1,'last':20,'amp':40,'v':5,'rawR':60},
'voltage':{'v':4,'rawR':40},
'count':{'n':0,'last':10}}
def select(a,b,window,same=False):
    if not a or not b:return [],[]
    ok=np.equal.outer([r['layer']for r in a],[r['layer']for r in b])
    if same:ok &=np.equal.outer([r['mouse']for r in a],[r['mouse']for r in b])
    cost=np.zeros_like(ok,dtype=float)
    for k,tol in window.items():
        delta=abs(np.subtract.outer([r[k]for r in a],[r[k]for r in b]))
        ok &= delta<=tol
        cost+=(delta/max(1,tol))**2
    # Infeasibility must outweigh all valid costs combined.
    cost[~ok]=(len(window)+1)*(len(a)+len(b)+1)
    i,j=linear_sum_assignment(cost)
    valid=ok[i,j]
    return [a[u]for u in i[valid]],[b[u]for u in j[valid]]
def summaries(a,b,key):
    diff=np.array([i[key]-j[key]for i,j in zip(a,b)],float)
    diff=diff[np.isfinite(diff)]
    if not len(diff):return [float('nan')]*3
    return [np.median(diff),np.mean(diff),np.mean(abs(diff))]
def compute(rows):
    for prep in ['room','warm']:
        for gap in (0,20,100):
            for quality in ('clean','stable','quiet'):
                sub=[r for r in rows if r['prep']==prep and r['gap']==gap and common(r)and r[quality]]
                for comparator in ('IT','Sst'):
                    a,b=([r for r in sub if r['group']==g]for g in ('Pvalb',comparator))
                    for method,window in cfg.items():
                        aa,bb=select(a,b,window)
                        # Report zero support too. Aggregate across pairs is not an animal-level replication.
                        yield [prep,gap,quality,comparator,method,len(a),len(b),len(aa),mice(aa),mice(bb),sum(x['mouse']==y['mouse']for x,y in zip(aa,bb)),
                               *[v for k in keys for v in summaries(aa,bb,k)]]
keys=['n','last','amp','v','rawR','age','dearly','dlate','dend','neg']
def main(q,out):
    base,_=read(q,'exon')
    head='detector prep gap qc other method available_pv available_other matched mice_pv mice_other same_mouse '+' '.join(key+'_'+suffix for key in keys for suffix in ('med','mean','abs'))
    result=[]
    for detector in ('base','low','high'):
        rows=[z for r in base for z in get(r,q,detector)]
        result.extend([[detector]+r for r in compute(rows)])
    dump(out/'support277.tsv',head,result)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
