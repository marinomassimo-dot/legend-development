"""Append one exact RNA fingerprint per published mouse allele. QC only, not a second gene endpoint."""
import sys,gzip,hashlib
from pathlib import Path
from itertools import groupby
def run(d):
 with gzip.open(d/'Mus_musculus.GRCm38.cdna.all.fa.gz','rt') as f:
    for head,grp in groupby(f,key=lambda l:l.startswith('>')):
        if head:k=next(grp).split()[0][1:]
        elif k=='ENSMUST00000004756.13':
            s=''.join(a.strip().upper() for a in grp)
            break
 # Start codon at GRCm38 114439772, transcript start 114439655, plus.
 i=114439772-114439655
 assert s[i:i+3]=='ATG' and s[i+138:i+141]=='CCG'
 data=(d/'accepted.tsv').read_bytes()
 for name,c in [('WT','CCG'),('P47T','ACC')]:
    marker=s[i+124:i+138]+c+s[i+141:i+155]
    assert len(marker)==31 and marker.encode() not in data
    data+=f'QC47:{name}\t{marker}\n'.encode()
 (d/'combined.tsv').write_bytes(data)
 print(hashlib.sha256(data).hexdigest(),' combined.tsv')
if __name__=='__main__':run(Path(sys.argv[1]))
