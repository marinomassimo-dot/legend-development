"""Audit whether a site uniquely supports one cassette route across the same Ensembl transcript models."""
from pathlib import Path
import csv,sys,gzip,re
from collections import defaultdict, Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'evoked_recovery_20261229'))
import targets
def main(d,out):
    targets.genes={'NPTN','ATP2B3','GABRG2','SLC12A5','SLC12A2','KCNC1','ATP2B2'}
    tx,cds=targets.readgtf(d)
    m=defaultdict(list)
    for (g,t,c,strand,bio),ee in tx.items():
        exons=sorted(ee)
        for k,((_,u),(v,_)) in enumerate(zip(exons,exons[1:])):
            m[g,u,v].append((t,bio,exons[k][0],exons[k+1][1],k,len(exons)-k-2))
    w=csv.writer((out/'paths.tsv').open('w'),delimiter='\t',lineterminator='\n').writerow
    w('site tags models coding first_in_coding last_in_coding preceding_starts following_ends coding_labels'.split())
    for site,nt in sorted(Counter(a.split()[0] for a in open(d/'accepted.tsv')).items()):
        g,c,l,r,strand,_,_=site.split(':')
        if g not in targets.genes:continue
        L=m[g,int(l),int(r)]
        C=[z for z in L if z[1]=='protein_coding']
        count=lambda idx:sum(z[idx]==0 for z in C)
        group=lambda idx:','.join(map(str,sorted(set(z[idx] for z in C)))) or '-'
        w([site,nt,len(L),len(C),count(4 if strand=='+' else 5),count(5 if strand=='+' else 4),group(2),group(3),group(0)])
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
