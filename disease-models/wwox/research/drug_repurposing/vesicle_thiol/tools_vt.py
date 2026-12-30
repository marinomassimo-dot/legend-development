"""Small table helpers. Keep NA distinct from observed zero."""
from pathlib import Path
import hashlib,csv,sys
def sha(f):
 with Path(f).open('rb') as b:return hashlib.file_digest(b,'sha256').hexdigest()
def tsv(f):
 with open(f,encoding='utf-8-sig')as b:yield from csv.DictReader(b,delimiter='\t')
def load(f,keys):
 keys=keys.split(); d={}
 for r in tsv(f):
    k=tuple(r[t] for t in keys)
    if k in d:raise ValueError((f,k))
    d[k]=r
 return d
def write(f,head,rows):
 def fmt(x):
    if x is None or x=='':return 'NA'
    if isinstance(x,float):return format(x,'.10g')
    return str(x)
 head=head.split()
 with open(f+'.tsv','w') as b:
    w=csv.writer(b,delimiter='\t',lineterminator='\n')
    w.writerow(head)
    for r in rows:
        assert len(r)==len(head),(head,r)
        w.writerow([fmt(x)for x in r])
