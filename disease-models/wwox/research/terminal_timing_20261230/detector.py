"""Audit exact marker competition and co-detection in ideal 101-base reads.
ATPx joins cannot be attributed to whole transcripts. No raw read-level data retained.
"""
import sys,gzip
from pathlib import Path
from links import read,save
from reference import prefix
from collections import Counter
def run(d,r,o):
 ids=['ENSMUST00000004756.13','ENSMUST00000152831.7']
 s={}
 with gzip.open(d/(prefix+'cdna.all.fa.gz'),'rt')as f:
    for l in f:
        if l.startswith('>'):
            k=l[1:].split()[0]
            if k in ids:s[k]=''
        elif k in ids:s[k]+=l.strip()
 orig=s[ids[0]]
 assert orig[255:258]=='CCG'
 ex=next(x['exons']for x in read(d/'inventory.tsv')if x['transcript']==ids[1])
 n=sum(int(v)-int(u)+1 for u,v in [t.split('-')for t in ex.split(',')[:-2]])
 a=s[ids[1]]
 seq={'WT':orig,'P47T':orig[:255]+'ACC'+orig[258:]}
 for i in [0,55,58,127]:seq['tail'+str(i)]=a[:n+i]+a[n+127:]
 out=[]
 for p,label in [(d,'primary'),(r,'repeat')]:
    tags={}
    for l in (p/'combined.tsv').read_text().splitlines():
        name,tag=l.split()
        if name.split(':')[0] not in ('Atp2b2','Wwox','QC47'):continue
        for t in (tag,tag.translate(str.maketrans('ACGT','TGCA'))[::-1]):
            assert tags.get(t,name)==name
            tags[t]=name
    for code,z in seq.items():
        seen=Counter()
        for i in range(len(z)-100):
            hits={tags[z[j:j+31]] for j in range(i,i+71)if z[j:j+31]in tags}
            mixed=len(set(h.split(':')[0]for h in hits))>1
            q=[k for k in hits if 'QC47:'in k]
            if q:
                assert len(q)==1 and q[0].endswith(':'+code)
                seen['candidates']+=1
                seen['excluded'if mixed else 'assigned']+=1
            inner='Atp2b2:6:113751690:113755217:-' in hits
            end=any(t.startswith('Atp2b2:6:113748848:')for t in hits)
            seen['inner']+=inner
            seen['exit']+=end
            seen['together']+=inner and end
        out.append([label,code,*[seen[t]for t in ('candidates','excluded','assigned','inner','exit','together')]])
 save(o/'detector.tsv','panel model marker_starts conflicted assigned inner exit joint',out)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
