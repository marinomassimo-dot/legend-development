"""Flagged accession check. Entire processed mouse count matrix, deposited labels only.
python3 -B prior.py GSE215425_processed_data.csv.gz .
"""
from collections import defaultdict
from statistics import mean,geometric_mean as gm
import sys,gzip,csv,hashlib
from pathlib import Path
from links import save
def main(p,o):
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='d654f6bdd2a4ac5b3e24741f16962503a711575c72aa92a2c729a7a0cf04c18c'
 with gzip.open(p,'rt')as f:
    it=csv.reader(f,delimiter='\t')
    labels=next(it)[2:]
    assert len(labels)==len(set(labels))==37
    n=len(labels)
    x=defaultdict(lambda:[0]*n)
    for i,g,*v in it:
        assert len(v)==n
        for j,y in enumerate(map(int,v)):
            x[g][j]+=y;x['lib'][j]+=y
 genes='Wwox Nptn Gabrg2 Snap25 Atp6v0a1 Atp2b2 Syt1 Syt2 Lhfpl4 Kcnc1 Pvalb Gad1 Gad2 Slc32a1 Camk2a Slc17a7 Slc12a5 Slc12a2 Slc6a1 Gfap Aqp4 Aldh1l1'.split()
 stats=[]
 for area in ('HPC','CTX','PFC','CB'):
    a=[i for i,l in enumerate(labels) if l.startswith(area+'_WT/WT_')]
    b=[i for i,l in enumerate(labels) if l.startswith(area+'_P47T/P47T_')]
    c=[i for i in a if not labels[i].endswith('_F4')]
    assert (len(a),len(b))==((4,3)if area=='CB'else(5,5)) and len(c)==len(a)-1
    vals={g:[1e6*e/t for e,t in zip(x[g],x['lib'])]for g in genes}
    assert min(min(v) for v in vals.values())>0
    for lhs,rhs in [('Syt1','Syt2'),('Slc12a2','Slc12a5'),('Gad1+Gad2+Slc32a1','Camk2a+Slc17a7'),('Pvalb+Syt2+Kcnc1','Camk2a+Slc17a7')]:
        vals[lhs+'/'+rhs]=[gm(x[g][i]for g in lhs.split('+'))/gm(x[g][i]for g in rhs.split('+'))for i in range(n)]
    for gene,y in vals.items():
        for op in (mean,gm):
            def m(z):return op(y[i]for i in z)
            def omit(u,k):return [i for i in u if i!=k]
            first=m(b)/m(a); second=m(b)/m(c)
            loo=[m(omit(b,j))/m(omit(c,j))for j in b+c]
            def balanced(z):
                return op(m([i for i in z if labels[i].split('_')[-1][0]==s])for s in ('M','F'))
            stats.append([area,gene,op.__name__,len(a),len(b),m(a),m(b),first,m(c),second,balanced(b)/balanced(c),min(loo),max(loo)])
 save(o/'prior.tsv','region endpoint estimator wt_n p47t_n wt p47t fold wt_excl fold_excl sex_equal_excl low_excl high_excl',stats)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
