import gzip,sys,re
from pathlib import Path
src=Path(sys.argv[1])
genes=set(Path('panel.txt').read_text().split())
found=set()
with gzip.open(src/'h99.cdna.gz','rt') as f,open(src/'targets.fa','w') as w:
    for s in f:
        if s.startswith('>'):
            m=re.search(r'gene_symbol:(\S+)',s)
            keep=m and m[1] in genes
            if keep: found.add(m[1])
        if keep:w.write(s)
print('Panel absent from cDNA',genes-found)
