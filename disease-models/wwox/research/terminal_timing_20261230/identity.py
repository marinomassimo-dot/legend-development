"""Cross-check naming of the mouse coding exon in the two Ensembl 92 references."""
from links import read,save
from pathlib import Path
from reference import prefix
import sys,re,gzip
def run(d,o):
 ex={r['transcript']:r['exons'].split(',')for r in read(d/'inventory.tsv')if r['gene']=='Snap25'and r['type']=='protein_coding'}
 assert len(ex)==2
 s={k:''for k in ex}
 with gzip.open(d/(prefix+'cdna.all.fa.gz'),'rt')as f:
    for l in f:
        if l.startswith('>'):k=l[1:].split()[0]
        elif k in ex:s[k]+=l.strip()
 z=[]
 for k in sorted(ex):
    v=[int(b)-int(a)+1 for a,b in (t.split('-')for t in ex[k])]
    assert len(s[k])==sum(v)
    y=s[k][sum(v[:4]):sum(v[:5])]
    z.append([k,ex[k][4],len(y),len(re.findall('CGATCG',y)),len(re.findall('CC[AT][AT]GG',y))])
 save(o/'identity.tsv','tx exon5 span PvuI_sites StyI_sites',z)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
