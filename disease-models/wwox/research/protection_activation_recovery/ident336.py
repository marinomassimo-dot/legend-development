"""Sensitivity examples. Python standard library. Run ident336.py OUT."""
from pathlib import Path
from math import exp,log
from itertools import product
import sys,csv
def run(out):
    fast,slow=2.17,4.89
    k=1/fast-1/slow
    rows=[]
    for gap,d in product([.5,1,2,log(slow/fast)/k,5,8],[.05,.1,.2,.3,.4,.6,.8]):
        u=d*exp(gap*k)
        if u>1:
            rows.append([gap,d,u,False,'NA','NA'])
            continue
        lost=d*exp(-gap/slow)
        assert abs(lost-u*exp(-gap/fast))<1e-14
        w=lost+(1-lost)*u;v=lost+(1-lost)*d
        root=log(w/v)/k
        assert 0<root<gap
        def obs(dt):return (1-w*exp(-dt/fast))-(1-v*exp(-dt/slow))
        assert obs(root*.99)<0<obs(root*1.01)and abs(obs(root))<1e-12
        rows.append([gap,d,u,True,1-lost,root])
    def dump(name,t,r):
        with open(out/name,'w')as f:
            w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(t.split())
            for row in r:w.writerow([format(v,'.9g')if isinstance(v,float)else v for v in row])
    dump('ident336.tsv','first_gap slow_depletion fast_depletion possible second third_crossover',rows)
    x=[]
    for a,g,e in product([.75,1,1.25],[.75,1,1.25],[.5,.75,1,1.25]):
        i=g*e
        x.append([a,g,e,i,a/g,a/i,a/g<1 and a/i>1])
        assert abs(a/g/(i/g)-a/i)<1e-10
    dump('cost336.tsv','A G effect_per_G I cost_per_G cost_per_I reversal',x)
    print(sum(r[3]for r in rows),sum(r[-1]for r in x))
if __name__=='__main__':run(Path(sys.argv[1]))
