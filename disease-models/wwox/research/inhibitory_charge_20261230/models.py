"""Audit support for long coding models; one-based inclusive coordinates. python3 models.py CACHE OUT."""
import sys, csv, gzip, re
from collections import defaultdict
from pathlib import Path
src=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(src/'evoked_recovery_20261229'))
import targets
from isoforms import emit
def main(d,out):
    targets.genes={'NPTN','ATP2B3','GABRG2','SLC12A5','SLC12A2','KCNC1','ATP2B2'}
    tx,cds=targets.readgtf(d)
    m=defaultdict(list);modes=[]
    for K,ee in tx.items():
        g,t,c,strand,bio=K
        ex=sorted(ee)
        length=sum(y-x+1 for x,y in cds[K])
        aa=length//3
        if bio=='protein_coding':
            modes.append([g,t,c,strand,len(ee),length,aa,min(x for x,y in ee),max(y for x,y in ee),','.join(f'{x}-{y}' for x,y in sorted(cds[K]))])
        for k,((_,u),(v,_)) in enumerate(zip(ex,ex[1:])):
            code=int(bio=='protein_coding' and any(a<=u<=b for a,b in cds[K]) and any(a<=v<=b for a,b in cds[K]))
            m[g,u,v].append((aa if code else 0,t,bio))
    lookup=[]
    for s in sorted(set(i.split()[0] for i in open(d/'accepted.tsv'))):
        g,c,l,r,strand,_,_=s.split(':')
        if g not in targets.genes:continue
        L=m[g,int(l),int(r)]
        lookup.append([s,len(L),min(v[0] for v in L),max(v[0] for v in L),','.join(str(z) for z in sorted(set(v[0] for v in L)))])
    emit(out/'coding.tsv','gene tx chr strand exons nt aa first last cds',sorted(modes))
    emit(out/'link.tsv','site models min_aa max_aa aa_options',lookup)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
