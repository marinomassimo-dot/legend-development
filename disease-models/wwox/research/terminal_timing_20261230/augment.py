"""Exploratory second-acquisition detector. Same boundaries, two extra downstream joins.
Avoid a QC tag competing with the corresponding gene at exon 2. Run only on a fresh cache.
"""
from pathlib import Path
import sys,gzip,hashlib,subprocess
from reference import prefix
from links import read
def build(d,r):
 target='ENSMUST00000152831.7'
 ex=next(x['exons']for x in read(d/'inventory.tsv')if x['transcript']==target)
 n=sum(int(v)-int(u)+1 for u,v in [t.split('-')for t in ex.split(',')[:-2]])
 with gzip.open(d/(prefix+'cdna.all.fa.gz'),'rt')as f:
    s='';on=False
    for l in f:
        if l.startswith('>'):
            if on:break
            on=l[1:].split()[0]==target
        elif on:s+=l.strip()
 assert s
 r.mkdir(exist_ok=True)
 assert not (r/'combined.tsv').exists() and r.resolve()!=d.resolve()
 (r/'scan').symlink_to((d/'scan').resolve()) if not (r/'scan').exists() else None
 with gzip.open(r/'extra.fa.gz','wt')as f,(r/'extra.tsv').open('w')as v:
    for size in (55,58):
        for i in range(10,22):
            tag=s[n+size-i:n+size]+s[n+127:n+127+31-i]
            print(f'>plus{size}_{i} gene_symbol:Atp2b2 candidate',tag,sep='\n',file=f)
            print(f'Atp2b2:6:113748848:{113751691-size}:-',tag,sep='\t',file=v)
 with (r/'plus.gz').open('wb')as f:
    for p in (d/'cdna_plus.gz',r/'extra.fa.gz'):
        with p.open('rb') as z:
            while b:=z.read(2**20):f.write(b)
 with (r/'filtered.tsv').open('w')as f:
    subprocess.run([d/'scan','filter',r/'extra.tsv',r/'plus.gz',d/(prefix+'ncrna.fa.gz'),d/(prefix+'dna.primary_assembly.fa.gz')],stdout=f,check=True)
 a=(d/'combined.tsv').read_text().replace('QC47:','Wwox:QC47:')
 b=(r/'filtered.tsv').read_text()
 def canonical(tag):return min(tag,tag.translate(str.maketrans('ACGT','TGCA'))[::-1])
 def codes(x):return {canonical(i.split()[1])for i in x.splitlines()}
 assert len(codes(b))==24 and not codes(a)&codes(b)
 (r/'combined.tsv').write_text(a+b)
 print(hashlib.sha256((a+b).encode()).hexdigest(),' combined.tsv')
if __name__=='__main__':build(*map(Path,sys.argv[1:]))
