"""Audit Gabrd assignment within annotated GABA-A family cDNAs. No raw alignments.
Run from this directory after delta.py, using the same two arguments.
"""
import csv,gzip,sys,re,hashlib
import numpy as np
from pathlib import Path
from preservation import effect,HERE

cache,out=map(Path,sys.argv[1:3])
files={}
for line in (HERE/'preservation.sha256').read_text().splitlines():
    d,p=line.split()
    if p.startswith(('GSE158681','GSE158682','Mus')):
        assert hashlib.sha256((cache/p).read_bytes()).hexdigest()==d
        files[p.split('_')[0]]=cache/p
seq={}
names={}
with gzip.open(files['Mus'],'rt') as f:
    for s in f:
        if s.startswith('>'):
            h=re.search(r'gene_symbol:(Gabr[abgdepqtr][0-9]?)\s',s)
            key=s.split()[0][1:] if h else None
            if key:
                names[key]=(h[1],re.search('transcript_biotype:([^ ]+)',s)[1])
                seq[key]=''
        elif key:seq[key]+=s.strip()
target='ENSMUST00000030925.2'
assert names[target]==('Gabrd','protein_coding')
rev=lambda z:z.translate(str.maketrans('ACGT','TGCA'))[::-1]
with (out/'dmap_windows.tsv').open('w') as f:
    wr=csv.writer(f,delimiter='\t',lineterminator='\n')
    wr.writerow('coding_transcript width tested_positions distinct shared_Gabrd shared_other unshared_positions family_cdnas'.split())
    for k in [31,75,100]:
        def windows(s):return [s[i:i+k] for i in range(len(s)-k+1)]
        q=windows(seq[target])
        own,other=set(),set()
        for key,z in seq.items():
            if key==target:continue
            into=own if names[key][0]=='Gabrd' else other
            into.update(windows(z))
            into.update(windows(rev(z)))
        wr.writerow([target,k,len(q),len(set(q)),sum(t in own for t in q),sum(t in other for t in q),sum(t not in own and t not in other for t in q),len(seq)])
with (out/'dmap_scope.tsv').open('w') as f:
    wr=csv.writer(f,delimiter='\t',lineterminator='\n')
    wr.writerow('study scope basis fold min max'.split())
    for key in ['GSE158681','GSE158682']:
        with gzip.open(files[key],'rt') as t:
            rows=csv.reader(t,delimiter='\t')
            ids=next(rows)
            take=[j for j,t in enumerate(ids) if t.startswith(('S_Ctrl_','S_KO_','CRTX_S_Ctrl_','CRTX_S_KO_'))]
            ko=np.array(['KO_' in ids[j] for j in take])
            tab={r[0]:(float(r[2]),np.array([float(r[j]) for j in take])) for r in rows if r[0] in names}
        for coding in [True,False]:
            for length in [False,True]:
                def total(g):
                    keys=[i for i,(gene,typ) in names.items() if gene==g and (not coding or typ=='protein_coding')]
                    assert set(keys)<=tab.keys()
                    return sum(tab[t][1]*(tab[t][0] if length else 1.) for t in keys)
                v=np.log2(total('Gabrd')/total('Gabrg2'))
                wr.writerow([key,'coding' if coding else 'all','effective_length_proxy' if length else 'TPM',*[round(float(x),6) for x in effect(v,ko,np.zeros(len(v)))[:3]]])
