"""Re-use the paired technical blocks for public P47T. Run robust303.py READ_CACHE OUT."""
import sys,itertools,hashlib,gzip
from pathlib import Path
import numpy as np
from region298 import vectors,combine,fetch,labels,dump
from reads292 import panel,fasta

def region(out):
    x=combine(fetch(out,'298'),fetch(out,'302'))
    b=combine(fetch(out,'294'),fetch(out,'295'))
    allkeys=sorted(x)
    keys=sorted(b)
    def cells(keys):
        return [(int('P47T' in t),int('_M' in t))for t in keys]
    support=[list(g)for g in itertools.combinations(allkeys,len(keys)) if sorted(cells(g))==sorted(cells(keys))]
    assert keys in support
    def weight(keys):
        _,_,w,q=labels(keys)
        return w[q]
    w=np.stack([[weight(k)[k.index(a)] if a in k else 0 for a in allkeys]for k in support])
    v=weight(allkeys);j=support.index(keys)
    results=[];clocks=[]
    for field,t in vectors(x,allkeys):
        if field[0]not in ['Nptn','Gabrg2','Fgf14','Syt2','Wwox','Scn8a']:continue
        obs=w@t
        results.append([*field,len(obs),v@t,obs[j],np.min(obs),np.median(obs),np.max(obs),sum(obs<0),sum(obs>=obs[j]-1e-10),sum(abs(obs)<=abs(obs[j])+1e-10)])
        if field[2]=='fraction'and field[1]=='mean' and field[0]in ['Nptn','Gabrg2']:
            clocks.append(obs)
    dump(out/'subset303.tsv','gene side metric n all shared min median max negative at_least_shared abs_le_shared',results)
    assert len(clocks)==2
    dump(out/'paired303.tsv','shared Nptn Gabrg2',[[int(i==j),a,b]for i,(a,b)in enumerate(zip(*clocks))])

def marker(cache,out):
    words,ref=panel(cache)
    path=cache/'gtf.gz'
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='2d60a8dd1ce98c88dbd4419f40044ecd55f0faa644d2da233683f827641d4b6b'
    key='ENSMUST00000004756'
    seq=next(x for k,x in fasta(ref)if k==key)
    exons=[];coding=[];strand=set()
    with gzip.open(path,'rt')as f:
        for ln in f:
            if key not in ln:continue
            t=ln.split('\t')
            if t[2]in ['exon','CDS']:
                rec=(int(t[3]),int(t[4]))
                strand.add(t[6])
                (exons if t[2]=='exon'else coding).append(rec)
    assert len(strand)==1
    rev=strand=={'-'}
    def indexes(p):
        return [i for a,b in sorted(p,reverse=rev)for i in (range(b,a-1,-1)if rev else range(a,b+1))]
    a=indexes(exons);c=indexes(coding)
    assert len(a)==len(seq)
    pos=[a.index(nt)for nt in c[46*3:47*3]]
    codon=''.join(seq[i]for i in pos)
    assert codon.startswith('CC')
    starts=[seq.find(k.decode())for k,v in words.items()if v=='Wwox'and k.decode()in seq]
    assert len(starts)==1
    start=starts[0];hit=any(start<=i<start+30 for i in pos)
    dump(out/'codon303.tsv','transcript codon first last tag_first tag_last overlaps',[[key,codon,min(pos)+1,max(pos)+1,start+1,start+30,int(hit)]])
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    region(out);marker(cache,out)
