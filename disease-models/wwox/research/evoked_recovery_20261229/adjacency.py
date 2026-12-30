"""Direct, strand-independent 31-mer competition. Does not bound indirect reassignment."""
from pathlib import Path
import sys,hashlib
from region import tab
def fasta(p):
    seq=''
    with p.open() as f:
        for l in f:
            if l.startswith('>'):
                if seq:yield h,seq
                h=l.rstrip()
                seq=''
            else:seq+=l.strip().upper()
    if seq:yield h,seq
def kmer(s):
    k=31
    for z in [s,s.translate(str.maketrans('ACGT','TGCA'))[::-1]]:
        for i in range(len(s)-k+1):
            t=z[i:i+k]
            if not set(t)-set('ACGT'):yield t
def main(parent,out):
    base=parent/'ext_short'/'panel.fa'
    alt=parent/'ext_compete'/'panel.fa'
    orig={h.split()[0]:hashlib.sha256(s.encode()).digest() for h,s in fasta(base)}
    keep={x:[] for x in ('SLC4A10','SLC4A8','LocalCompetitor')}
    added=[]
    for h,s in fasta(alt):
        key=h.split()[0]
        if key in orig:assert orig.pop(key)==hashlib.sha256(s.encode()).digest()
        else:added.append((key,s))
        for g in keep:
            if (' gene_symbol:'+g+' ') in h:keep[g].append(s)
    assert not orig and len(keep['LocalCompetitor'])==1
    rows=[]
    for g,x in keep.items():
        words={w for s in x for w in kmer(s)}
        assert words
        shared=[len(set(kmer(s))&words) for h,s in added]
        overlap=len(set(kmer(keep['LocalCompetitor'][0]))&words)
        rows.append([g,len(x),len(words)//2,len(added),sum(v>0 for v in shared),overlap//2])
    tab(out/'adjacency.tsv','gene transcripts unique31 added_transcripts added_touching_gene genomic_shared31',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
