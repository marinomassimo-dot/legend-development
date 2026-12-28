"""Aggregate-only sensitivity. Published text denominators differ from legend."""
from math import comb
from pathlib import Path
import sys,csv

def fisher(a,n,b,m):
    hits=a+b
    weights={k:comb(n,k)*comb(m,hits-k) for k in range(max(0,hits-m),min(n,hits)+1)}
    return sum(v for v in weights.values() if v<=weights[a])/sum(weights.values())

def run(out):
    def row(mode,a,n,b,m):
        return [mode,a,n,b,m,round(a/n-b/m,6),round(fisher(a,n,b,m),6)]
    rows=[row('text',7,10,1,11)]
    for extra in range(3):
        for other in range(2):
            rows.append(row('conditional',7+extra,12,1+other,12))
    with (out/'threshold153.tsv').open('w',newline='') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow('source NAC_up NAC_total placebo_up placebo_total difference fisher_two_sided'.split())
        writer.writerows(rows)

if __name__=='__main__':
    run(Path(sys.argv[1]))
