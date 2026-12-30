"""Descriptive stress tests on reported group summaries. Python standard library."""
from math import comb
from pathlib import Path
import csv,sys


def two_sided(x,n,y,m):
    t=x+y
    mass=lambda a:comb(n,a)*comb(m,t-a)
    support=range(max(0,t-m),min(n,t)+1)
    return sum(mass(j) for j in support if mass(j)<=mass(x))/comb(n+m,t)


def cluster_range(x,n,donors):
    # Every included donor contributed at least one slice.
    return (0 if x==0 else max(1,donors-(n-x)),min(x,donors))


def run(out):
    rows=[]
    def add(source,key,x):
        rows.append([source,key,round(x,8)])
    for arm,a,b in [('high_vs_low',(11,11),(1,7)),('high_vs_add',(11,11),(7,13)),
                    ('add_vs_low',(7,13),(1,7)),('add_vs_block',(7,13),(0,11))]:
        add('41048117',arm+'_absolute_pp',100*(a[0]/a[1]-b[0]/b[1]))
        add('41048117',arm+'_slice_only_fisher',two_sided(*a,*b))
    lo,hi=cluster_range(7,13,5)
    for k in range(lo,hi+1):
        add('41048117','any_per_donor_assume_disjoint_'+str(k),two_sided(k,5,0,2))
    n=5
    for label,v,r,i in [('pre',-59.3,97.3,78.6),('post',-62.9,77.5,93.6)]:
        add('30926749',label+'_distance_nearest_50pA_mean',abs(i-round(i*n/50)*50/n))
        add('30926749',label+'_product_mV',r*i/1000)
        add('30926749',label+'_linear_threshold_mV',v+r*i/1000)
    add('30926749','constant_excursion_pA',78.6*97.3/77.5)
    add('30926749','constant_absolute_threshold_pA',(78.6*97.3+3600)/77.5)
    # Synthetic example, tests algebra only.
    for arm,first,second in [('control',100,70),('partner',75,60)]:
        for k,x in [('first',first),('second',second),('percent',100*second/first)]:
            add('scenario',arm+'_'+k,x)
    with (out/'access270.tsv').open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(['source','metric','value'])
        w.writerows(rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
