"""Recount six public compressed files in a scratch directory with the compiled counter."""
from common import *
import subprocess,sys
def read(p):return list(csv.DictReader(open(p),delimiter='\t'))
def validate(r,cache):
    k=r['run_accession']
    n,b=map(int,[r['read_count'],r['base_count']]);assert n*86==b and r['library_layout']=='SINGLE'
    fields=(cache/(k+'.summary')).read_text().split()
    assert fields[:5]==['reads',str(n),'bases',str(b),'ambiguous']
    return int(fields[5])
def replay(cache):
    for r in read('runs.tsv'):
        k=r['run_accession'];fn=cache/(k+'.fastq.gz')
        assert fn.stat().st_size==int(r['fastq_bytes'])
        with fn.open('rb') as f:assert hashlib.file_digest(f,'md5').hexdigest()==r['fastq_md5']
        with (cache/(k+'.partial')).open('wb') as out,(cache/(k+'.summary')).open('wb') as log:
            subprocess.run([cache/'count',cache/'keys.txt','reads',fn],stdout=out,stderr=log,check=True)
        validate(r,cache)
        (cache/(k+'.partial')).replace(cache/(k+'.counts'))
if __name__=='__main__':replay(Path(sys.argv[1]))
