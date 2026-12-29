"""Descriptive fixed-margins reference for three signs. Uniform permutations
under unrestricted exchangeability, not a population test or a model of chips.
"""
from rel211 import *
from math import comb
from collections import Counter
def null(n,f,m,h):
    r=Counter()
    for x in range(min(f,m)+1):
        a,b,c=x,n-f-m+x,f+m-2*x
        if b<0:continue
        ways=comb(f,x)*comb(n-f,m-x)
        for t in range(a+1):
            for u in range(b+1):
                if 0<=h-t-u<=c:
                    r[t+b-u]+=ways*comb(a,t)*comb(b,u)*comb(c,h-t-u)
    assert sum(r.values())==comb(n,m)*comb(n,h)
    return r
def run(out):
    stats=[]
    for f,field in [('metrics','signed'),('thin','median_signed')]:
        with open(out/(f+'211.tsv'))as g:
            x=[r for r in csv.DictReader(g,delimiter='\t') if r['hz']=='0.1'and r['common']=='0']
        for w in sorted(set(int(r['ms'])for r in x)):
            y=np.sign(np.array([float(r[field])for r in x if int(r['ms'])==w]).reshape(-1,3))
            if np.any(y==0):continue
            n=len(y);p=[int(i)for i in np.sum(y>0,axis=0)]
            k=sum(np.ptp(y,axis=1)==0)
            a=null(n,*p)
            stats.append([f,w,n,*p,k,sum(i*b for i,b in a.items())/sum(a.values()),sum(b for i,b in a.items()if i>=k)/sum(a.values())])
    write_table(out/'exchange211.tsv','arm ms n pos1 pos2 pos3 stable expected tail_under_exchangeability',stats)
if __name__=='__main__':run(Path(sys.argv[1]))
