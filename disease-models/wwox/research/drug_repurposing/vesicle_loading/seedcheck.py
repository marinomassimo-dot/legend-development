"""Audit seed regeneration separately from valid aggregation using prior blocks."""
from common import *
import sys
def verify(reference,folder):
    with Path(reference).open() as source:
        rows=list(csv.DictReader(source,delimiter='\t'))
    keys=[f"{r['id']}_{r['sat']}" for r in rows]
    if len(set(keys))!=len(keys):raise ValueError('duplicate audit key')
    found=[];absent=[]
    for k,r in zip(keys,rows):
        f=folder/(k+'.tsv')
        if not f.exists():
            absent.append(k)
            continue
        if digest(f)!=r['sha256']:raise ValueError('block differs: '+k)
        found.append(k)
    return found,absent
if __name__=='__main__':
    a,b=verify('alignment_audit.tsv',Path(sys.argv[1])/'alignment_128')
    print(f'{len(a)} of {len(a)+len(b)} aligned settings regenerated with matching hashes.')
    print('Outstanding settings: '+(', '.join(b) or 'none'))
    if b:sys.exit(2)
